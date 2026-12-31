#!/usr/bin/env python3
"""
Etap 3: Wektorowy silnik weryfikacji (backtest) i statystyki.

Wejście:
  - meteo_6_miast_1960_2025.parquet
  - reguly_skalibrowane.json

Oblicza dla każdej pary (przysłowie x miasto):
  - N_warunek, N_sukces, Skutecznosc (%), Baseline (%), Lift (pp)
  - Okres I (1960–1992) vs Okres II (1993–2025) oraz wskaźnik dewaluacji Delta_% (Okres II - Okres I)
  - 20-letnie okna kroczące (1960–1979, 1961–1980, ..., 2006–2025) + trend nachylenia (pp/dekadę)
  - Test istotności statystycznej (jednostronny dokładny test Fishera / dwumianowy)
  - Korekta p-value metodą Benjamini-Hochberga (FDR) dla wielokrotnego testowania
  - Wariant przesunięcia kalendarza juliańskiego (+10 dni) dla przysłów oznaczonych w 'uwagi'
  - Kalibrację na benchmarku prof. P. Matczaka (św. Maciej 24.02 ~83%, Zbigniew i Patryk / 17.03 ~66%)

Wyjście:
  - data/backtest_results.parquet
  - data/rolling_20y_results.parquet
  - data/calibration_summary.json
"""

import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
METEO_PARQUET = ROOT / "meteo_6_miast_1960_2025.parquet"
RULES_JSON = ROOT / "reguly_skalibrowane.json"
OUT_RESULTS = ROOT / "data" / "backtest_results.parquet"
OUT_ROLLING = ROOT / "data" / "rolling_20y_results.parquet"
OUT_CALIBRATION = ROOT / "data" / "calibration_summary.json"

YEARS = list(range(1960, 2026))
PERIOD1_END = 1992  # Okres I: 1960-1992 (33 lata), Okres II: 1993-2025 (33 lata)
ROLLING_WIN = 20    # 20-letnie okna kroczące: 1960-1979 .. 2006-2025


def benjamini_hochberg(pvalues: np.ndarray) -> np.ndarray:
    """Korekta Benjamini-Hochberga (FDR) dla wektora p-values (obsługuje NaN)."""
    p = np.asarray(pvalues, dtype=float)
    q = np.full_like(p, np.nan)
    valid = ~np.isnan(p)
    pv = p[valid]
    m = len(pv)
    if m == 0:
        return q
    order = np.argsort(pv)
    ranked = pv[order]
    ranks = np.arange(1, m + 1, dtype=float)
    adj = ranked * (m / ranks)
    adj = np.minimum.accumulate(adj[::-1])[::-1]
    adj = np.clip(adj, 0.0, 1.0)
    out = np.empty(m, dtype=float)
    out[order] = adj
    q[valid] = out
    return q


def parse_mmdd(mmdd: str) -> Tuple[int, int]:
    m, d = mmdd.split("-")
    return int(m), int(d)


def safe_ts(year: int, month: int, day: int) -> pd.Timestamp:
    if month == 2 and day == 29:
        try:
            return pd.Timestamp(year=year, month=2, day=29)
        except ValueError:
            return pd.Timestamp(year=year, month=2, day=28)
    return pd.Timestamp(year=year, month=month, day=day)


def get_bounds(
    year: int,
    w_start: str,
    w_end: str,
    okres_dni,
    flex_days: int = 0,
    shift_days: int = 0,
) -> Tuple[pd.Timestamp, pd.Timestamp, pd.Timestamp, pd.Timestamp]:
    sm, sd = parse_mmdd(w_start)
    em, ed = parse_mmdd(w_end)
    ws_base = safe_ts(year, sm, sd) + pd.Timedelta(days=shift_days)
    we_year = year + 1 if (em, ed) < (sm, sd) else year
    we_base = safe_ts(we_year, em, ed) + pd.Timedelta(days=shift_days)

    ws = ws_base - pd.Timedelta(days=flex_days)
    we = we_base + pd.Timedelta(days=flex_days)

    if isinstance(okres_dni, int):
        ps = we_base + pd.Timedelta(days=1)
        pe = we_base + pd.Timedelta(days=max(1, okres_dni))
    elif isinstance(okres_dni, str) and ":" in okres_dni:
        p1, p2 = okres_dni.split(":", 1)
        pm1, pd1 = parse_mmdd(p1)
        pm2, pd2 = parse_mmdd(p2)
        p_start_year = year + 1 if (pm1, pd1) < (sm, sd) else year
        ps = safe_ts(p_start_year, pm1, pd1) + pd.Timedelta(days=shift_days)
        p_end_year = p_start_year + 1 if (pm2, pd2) < (pm1, pd1) else p_start_year
        pe = safe_ts(p_end_year, pm2, pd2) + pd.Timedelta(days=shift_days)
    else:
        days = int(okres_dni) if str(okres_dni).isdigit() else 14
        ps = we_base + pd.Timedelta(days=1)
        pe = we_base + pd.Timedelta(days=max(1, days))
    return ws, we, ps, pe


def compare_val(val: float, thr: float, cmp_op: str) -> bool:
    if np.isnan(val) or np.isnan(thr):
        return False
    if cmp_op == ">":
        return val > thr
    if cmp_op == ">=":
        return val >= thr
    if cmp_op == "<":
        return val < thr
    if cmp_op == "<=":
        return val <= thr
    if cmp_op == "==":
        return val == thr
    return val > thr


def eval_operator_on_window(
    sub: pd.DataFrame,
    op: Dict[str, Any],
    other_sub: Optional[pd.DataFrame] = None,
) -> bool:
    """Ocenia pojedynczy operator (absolute / quantile_wmo / directional / variability) na oknie czasowym."""
    op_type = op["operator_type"]
    var = op["variable"]

    if op_type == "directional":
        allowed = set(op["allowed_sectors"])
        sectors = sub["wind_sector"].astype(str)
        # Dominujący sektor w oknie lub >= 40% dni w dozwolonych sektorach
        return bool(sectors.isin(allowed).mean() >= 0.40)

    if op_type == "variability":
        if var == "flag_pogoda_w_kratke":
            return bool(sub[var].mean() >= op.get("threshold", 0.35))
        # Zmienność kierunku wiatru
        wd = sub["wind_direction_10m_dominant"].to_numpy(dtype=float)
        if len(wd) < 2:
            return False
        diff = np.abs(np.diff(wd))
        diff = np.minimum(diff, 360.0 - diff)
        return bool(np.max(diff) >= op.get("threshold", 90.0))

    if op_type == "quantile_wmo":
        if var.startswith("flag_"):
            return bool(sub[var].mean() >= op.get("threshold", 0.35))
        q = op["quantile"]
        agg = op.get("agg", "mean")
        wmo_col = f"{var}_{q}_wmo"
        if agg == "sum":
            # Dla sumy opadów w oknie wielodniowym: porównujemy średnią dzienną z percentylem WMO lub
            # sumę z sumą normy WMO
            if wmo_col in sub.columns:
                val = float(sub[var].mean())
                thr = float(sub[wmo_col].mean())
                return compare_val(val, thr, op["cmp"])
        val = float(sub[var].mean())
        thr = float(sub[wmo_col].mean()) if wmo_col in sub.columns else float(sub[var].median())
        return compare_val(val, thr, op["cmp"])

    # Operator absolutny
    agg = op.get("agg", "mean")
    thr = float(op.get("threshold", 0.0))
    if agg == "any":
        return bool(sub[var].astype(bool).any())
    if agg == "frac":
        return compare_val(float(sub[var].astype(float).mean()), thr, op["cmp"])
    if agg == "sum":
        return compare_val(float(sub[var].sum()), thr, op["cmp"])
    if agg == "min":
        return compare_val(float(sub[var].min()), thr, op["cmp"])
    if agg == "max":
        return compare_val(float(sub[var].max()), thr, op["cmp"])
    if agg == "last":
        return compare_val(float(sub[var].iloc[-1]), thr, op["cmp"])
    if agg == "delta_gt_0" and other_sub is not None:
        return float(sub[var].mean()) > float(other_sub[var].mean())
    if agg == "delta_lt_0" and other_sub is not None:
        return float(sub[var].mean()) < float(other_sub[var].mean())
    return compare_val(float(sub[var].mean()), thr, op["cmp"])


def fisher_p_greater(n_cond: int, n_succ: int, n_total: int, n_prog_total: int) -> float:
    a = n_succ
    b = n_cond - n_succ
    c = n_prog_total - n_succ
    d = (n_total - n_cond) - c
    if min(a, b, c, d) < 0:
        return 1.0
    _, p = stats.fisher_exact([[a, b], [c, d]], alternative="greater")
    return float(p)


def compute_rolling_20y(years: np.ndarray, cond_mask: np.ndarray, succ_mask: np.ndarray) -> Tuple[List[dict], float]:
    """Oblicza skuteczność w 20-letnich oknach kroczących (1960-1979 .. 2006-2025) oraz trend (pp/dekadę)."""
    pts = []
    xs, ys = [], []
    for start_y in range(1960, 2026 - ROLLING_WIN + 1):
        end_y = start_y + ROLLING_WIN - 1
        m = (years >= start_y) & (years <= end_y)
        nc = int(cond_mask[m].sum())
        ns = int(succ_mask[m].sum())
        acc = (ns / nc * 100.0) if nc >= 3 else np.nan
        pts.append({"win_start": start_y, "win_end": end_y, "N_warunek": nc, "Skutecznosc": acc})
        if not np.isnan(acc):
            xs.append(start_y + ROLLING_WIN / 2.0)
            ys.append(acc)
    slope_decade = np.nan
    if len(xs) >= 10:
        slope, _, _, _, _ = stats.linregress(xs, ys)
        slope_decade = float(slope * 10.0)  # pp na dekadę
    return pts, slope_decade


def evaluate_short_term(rule: dict, df_city: pd.DataFrame) -> Tuple[dict, List[dict]]:
    """Wektorowy backtest dla reguł krótkoterminowych (cały szereg 1960–2025)."""
    w_op = rule["warunek_op"]
    p_op = rule["prognoza_op"]
    k = int(rule["okres_dni"]) if isinstance(rule.get("okres_dni"), int) else 1
    k = max(1, min(14, k))

    # Warunek w dniu t
    if w_op["operator_type"] == "directional":
        cond = df_city["wind_sector"].astype(str).isin(w_op["allowed_sectors"])
    elif w_op["operator_type"] == "variability":
        if w_op["variable"] == "wind_direction_10m_dominant":
            diff = (df_city["wind_direction_10m_dominant"] - df_city["wind_direction_10m_dominant"].shift(1)).abs()
            diff = np.minimum(diff, 360.0 - diff)
            cond = diff >= w_op.get("threshold", 90.0)
        else:
            cond = df_city[w_op["variable"]].astype(bool)
    elif w_op["variable"].startswith("flag_"):
        cond = df_city[w_op["variable"]].astype(bool)
    elif w_op["operator_type"] == "quantile_wmo":
        col = w_op["variable"]
        wmo = f"{col}_{w_op['quantile']}_wmo"
        cond = df_city[col] > df_city[wmo] if ">" in w_op["cmp"] else df_city[col] < df_city[wmo]
    else:
        col = w_op["variable"]
        thr = float(w_op.get("threshold", 0.0))
        if w_op["cmp"] == ">":
            cond = df_city[col] > thr
        elif w_op["cmp"] == ">=":
            cond = df_city[col] >= thr
        elif w_op["cmp"] == "<":
            cond = df_city[col] < thr
        elif w_op["cmp"] == "<=":
            cond = df_city[col] <= thr
        else:
            cond = df_city[col] == thr

    # Prognoza w oknie t+1..t+k
    def f_sum(s: pd.Series) -> pd.Series:
        return s.shift(-1).rolling(k, min_periods=k).sum().shift(-(k - 1))

    def f_mean(s: pd.Series) -> pd.Series:
        return s.shift(-1).rolling(k, min_periods=k).mean().shift(-(k - 1))

    p_var = p_op["variable"]
    if p_var.startswith("flag_"):
        prog = f_mean(df_city[p_var].astype(float)) >= p_op.get("threshold", 0.25)
    elif p_op.get("agg") == "delta_gt_0":
        prog = f_mean(df_city["temperature_2m_mean"]) > df_city["temperature_2m_mean"]
    elif p_op.get("agg") == "delta_lt_0":
        prog = f_mean(df_city["temperature_2m_mean"]) < df_city["temperature_2m_mean"]
    elif p_op.get("agg") == "sum":
        s_fut = f_sum(df_city[p_var].astype(float))
        thr = float(p_op.get("threshold", 1.0))
        prog = (s_fut > thr) if p_op["cmp"] == ">" else (s_fut >= thr if p_op["cmp"] == ">=" else (s_fut <= thr if p_op["cmp"] == "<=" else s_fut < thr))
    elif p_op.get("agg") == "max":
        s_fut = df_city[p_var].shift(-1).rolling(k, min_periods=k).max().shift(-(k - 1))
        prog = s_fut >= float(p_op.get("threshold", 45.0))
    else:
        s_fut = f_mean(df_city[p_var].astype(float))
        thr = float(p_op.get("threshold", 0.0))
        prog = (s_fut > thr) if ">" in p_op["cmp"] else (s_fut < thr)

    valid = (~cond.isna()) & (~prog.isna())
    cond_v = cond[valid].to_numpy(dtype=bool)
    prog_v = prog[valid].to_numpy(dtype=bool)
    years_v = df_city["year"].loc[valid].to_numpy(dtype=int)
    succ_v = cond_v & prog_v

    n_total = len(cond_v)
    n_cond = int(cond_v.sum())
    n_succ = int(succ_v.sum())
    n_prog = int(prog_v.sum())

    acc = (n_succ / n_cond * 100.0) if n_cond > 0 else np.nan
    base = (n_prog / n_total * 100.0) if n_total > 0 else np.nan
    lift = (acc - base) if (not np.isnan(acc) and not np.isnan(base)) else np.nan
    pval = fisher_p_greater(n_cond, n_succ, n_total, n_prog) if n_cond > 0 else 1.0

    m1 = years_v <= PERIOD1_END
    m2 = years_v > PERIOD1_END
    nc1, ns1 = int(cond_v[m1].sum()), int(succ_v[m1].sum())
    nc2, ns2 = int(cond_v[m2].sum()), int(succ_v[m2].sum())
    acc1 = (ns1 / nc1 * 100.0) if nc1 > 0 else np.nan
    acc2 = (ns2 / nc2 * 100.0) if nc2 > 0 else np.nan
    delta = (acc2 - acc1) if (not np.isnan(acc1) and not np.isnan(acc2)) else np.nan

    roll_pts, slope_dec = compute_rolling_20y(years_v, cond_v, succ_v)

    res = {
        "jednostka_N": "dni",
        "N_total": n_total,
        "N_warunek": n_cond,
        "N_sukces": n_succ,
        "Skutecznosc": round(acc, 2) if not np.isnan(acc) else np.nan,
        "Baseline": round(base, 2) if not np.isnan(base) else np.nan,
        "Lift_pp": round(lift, 2) if not np.isnan(lift) else np.nan,
        "p_value": pval,
        "N_warunek_1960_1992": nc1,
        "Skutecznosc_1960_1992": round(acc1, 2) if not np.isnan(acc1) else np.nan,
        "N_warunek_1993_2025": nc2,
        "Skutecznosc_1993_2025": round(acc2, 2) if not np.isnan(acc2) else np.nan,
        "Dewaluacja_Delta_pp": round(delta, 2) if not np.isnan(delta) else np.nan,
        "Trend_20y_pp_dekada": round(slope_dec, 2) if not np.isnan(slope_dec) else np.nan,
    }
    return res, roll_pts


def evaluate_calendar_rule(
    rule: dict,
    df_city: pd.DataFrame,
    shift_days: int = 0,
    use_flex: bool = True,
) -> Tuple[dict, List[dict]]:
    """Backtest reguły kalendarzowej na latach 1960–2025 dla jednego miasta."""
    mode = rule["rule_mode"]
    flex = rule["flex_window_days"] if use_flex else 0
    w_start = rule["data_start"]
    w_end = rule["data_koniec"]
    okres_dni = rule["okres_dni"]
    w_op = rule["warunek_op"]
    p_op = rule["prognoza_op"]

    years_valid = []
    cond_list = []
    prog_list = []
    ctrl_list = []
    w_tmean_list = []
    p_tmean_list = []
    w_precip_list = []
    p_precip_list = []

    for y in YEARS:
        ws, we, ps, pe = get_bounds(y, w_start, w_end, okres_dni, flex_days=flex, shift_days=shift_days)
        w_sub = df_city.loc[ws:we]
        p_sub = df_city.loc[ps:pe]
        exp_w = (we - ws).days + 1
        exp_p = (pe - ps).days + 1
        if len(w_sub) < max(1, int(0.75 * exp_w)) or len(p_sub) < max(1, int(0.75 * exp_p)):
            continue
        years_valid.append(y)
        w_tmean_list.append(float(w_sub["temperature_2m_mean"].mean()))
        p_tmean_list.append(float(p_sub["temperature_2m_mean"].mean()))
        w_precip_list.append(float(w_sub["precipitation_sum"].sum()))
        p_precip_list.append(float(p_sub["precipitation_sum"].sum()))

        if mode == "warunkowa":
            cond_list.append(eval_operator_on_window(w_sub, w_op))
            prog_list.append(eval_operator_on_window(p_sub, p_op, other_sub=w_sub))
        elif mode == "kalendarzowa_bezwarunkowa":
            cond_list.append(True)
            prog_list.append(eval_operator_on_window(p_sub, p_op, other_sub=w_sub))
            ctrl_len = min(30, max(1, exp_p))
            c_sub = df_city.loc[ws - pd.Timedelta(days=ctrl_len) : ws - pd.Timedelta(days=1)]
            if len(c_sub) >= max(1, int(0.75 * ctrl_len)):
                ctrl_list.append(eval_operator_on_window(c_sub, p_op))

    n_total = len(years_valid)
    if n_total < 10:
        return empty_res(), []

    years_arr = np.array(years_valid, dtype=int)

    if mode == "dwustronna":
        w_cold = np.array(w_tmean_list) <= 0.0
        p_cold = np.array(p_tmean_list) < 0.0
        cond_arr = np.ones(n_total, dtype=bool)
        succ_arr = (w_cold == p_cold)
        pw, pp = float(w_cold.mean()), float(p_cold.mean())
        base = (pw * pp + (1.0 - pw) * (1.0 - pp)) * 100.0
        n_cond, n_succ = n_total, int(succ_arr.sum())
        pval = float(stats.binomtest(n_succ, n_cond, min(0.999, max(0.001, base / 100.0)), alternative="greater").pvalue)

    elif mode == "korelacja_odwrotna":
        w_cold = np.array(w_tmean_list) <= 0.0
        p_cold = np.array(p_tmean_list) < 0.0
        cond_arr = np.ones(n_total, dtype=bool)
        succ_arr = (w_cold != p_cold)
        pw, pp = float(w_cold.mean()), float(p_cold.mean())
        base = (pw * (1.0 - pp) + (1.0 - pw) * pp) * 100.0
        n_cond, n_succ = n_total, int(succ_arr.sum())
        pval = float(stats.binomtest(n_succ, n_cond, min(0.999, max(0.001, base / 100.0)), alternative="greater").pvalue)

    elif mode == "korelacja_zgodnosci":
        w_arr = np.array(w_precip_list if "opad" in rule["warunek_param"] else w_tmean_list)
        p_arr = np.array(p_precip_list if "opad" in rule["prognoza_param"] else p_tmean_list)
        w_bin = w_arr >= np.median(w_arr)
        p_bin = p_arr >= np.median(p_arr)
        cond_arr = np.ones(n_total, dtype=bool)
        succ_arr = (w_bin == p_bin)
        pw, pp = float(w_bin.mean()), float(p_bin.mean())
        base = (pw * pp + (1.0 - pw) * (1.0 - pp)) * 100.0
        n_cond, n_succ = n_total, int(succ_arr.sum())
        pval = float(stats.binomtest(n_succ, n_cond, min(0.999, max(0.001, base / 100.0)), alternative="greater").pvalue)

    elif mode == "kalendarzowa_bezwarunkowa":
        cond_arr = np.ones(n_total, dtype=bool)
        succ_arr = np.array(prog_list, dtype=bool)
        base = float(np.mean(ctrl_list) * 100.0) if len(ctrl_list) >= 10 else 50.0
        n_cond, n_succ = n_total, int(succ_arr.sum())
        pval = float(stats.binomtest(n_succ, n_cond, min(0.999, max(0.001, base / 100.0)), alternative="greater").pvalue)

    else:
        cond_arr = np.array(cond_list, dtype=bool)
        prog_arr = np.array(prog_list, dtype=bool)
        succ_arr = cond_arr & prog_arr
        n_cond = int(cond_arr.sum())
        n_succ = int(succ_arr.sum())
        n_prog = int(prog_arr.sum())
        base = float(prog_arr.mean() * 100.0)
        pval = fisher_p_greater(n_cond, n_succ, n_total, n_prog) if n_cond > 0 else 1.0

    acc = (n_succ / n_cond * 100.0) if n_cond > 0 else np.nan
    lift = (acc - base) if not np.isnan(acc) else np.nan

    m1 = years_arr <= PERIOD1_END
    m2 = years_arr > PERIOD1_END
    nc1, ns1 = int(cond_arr[m1].sum()), int(succ_arr[m1].sum())
    nc2, ns2 = int(cond_arr[m2].sum()), int(succ_arr[m2].sum())
    acc1 = (ns1 / nc1 * 100.0) if nc1 > 0 else np.nan
    acc2 = (ns2 / nc2 * 100.0) if nc2 > 0 else np.nan
    delta = (acc2 - acc1) if (not np.isnan(acc1) and not np.isnan(acc2)) else np.nan

    roll_pts, slope_dec = compute_rolling_20y(years_arr, cond_arr, succ_arr)

    res = {
        "jednostka_N": "lata",
        "N_total": n_total,
        "N_warunek": n_cond,
        "N_sukces": n_succ,
        "Skutecznosc": round(acc, 2) if not np.isnan(acc) else np.nan,
        "Baseline": round(base, 2),
        "Lift_pp": round(lift, 2) if not np.isnan(lift) else np.nan,
        "p_value": pval,
        "N_warunek_1960_1992": nc1,
        "Skutecznosc_1960_1992": round(acc1, 2) if not np.isnan(acc1) else np.nan,
        "N_warunek_1993_2025": nc2,
        "Skutecznosc_1993_2025": round(acc2, 2) if not np.isnan(acc2) else np.nan,
        "Dewaluacja_Delta_pp": round(delta, 2) if not np.isnan(delta) else np.nan,
        "Trend_20y_pp_dekada": round(slope_dec, 2) if not np.isnan(slope_dec) else np.nan,
    }
    return res, roll_pts


def empty_res() -> dict:
    return {
        "jednostka_N": "lata",
        "N_total": 0,
        "N_warunek": 0,
        "N_sukces": 0,
        "Skutecznosc": np.nan,
        "Baseline": np.nan,
        "Lift_pp": np.nan,
        "p_value": np.nan,
        "N_warunek_1960_1992": 0,
        "Skutecznosc_1960_1992": np.nan,
        "N_warunek_1993_2025": 0,
        "Skutecznosc_1993_2025": np.nan,
        "Dewaluacja_Delta_pp": np.nan,
        "Trend_20y_pp_dekada": np.nan,
    }


def run_benchmark_calibration(city_dfs: Dict[str, pd.DataFrame]) -> dict:
    """Kalibracja na benchmarku prof. P. Matczaka (św. Maciej 24.02 ~83%, Zbigniew i Patryk 17.03 ~66%)."""
    maciej, patryk = [], []
    for slug, df in city_dfs.items():
        city_name = str(df["city_name"].iloc[0])
        region = str(df["region"].iloc[0])

        # 1. Św. Maciej (24.02): Tmean <= 0 -> +21d mean(Tmean) < 0
        nw = ns = nb = nt = nw1 = ns1 = nw2 = ns2 = 0
        for y in YEARS:
            d0 = pd.Timestamp(year=y, month=2, day=24)
            if d0 not in df.index:
                continue
            win = df.loc[d0 + pd.Timedelta(days=1) : d0 + pd.Timedelta(days=21)]
            if len(win) < 18:
                continue
            nt += 1
            cond = bool(df.loc[d0, "temperature_2m_mean"] <= 0.0)
            prog = bool(win["temperature_2m_mean"].mean() < 0.0)
            nb += int(prog)
            if cond:
                nw += 1
                ns += int(prog)
                if y <= PERIOD1_END:
                    nw1 += 1
                    ns1 += int(prog)
                else:
                    nw2 += 1
                    ns2 += int(prog)
        acc = ns / nw * 100.0 if nw else np.nan
        base = nb / nt * 100.0 if nt else np.nan
        a1 = ns1 / nw1 * 100.0 if nw1 else np.nan
        a2 = ns2 / nw2 * 100.0 if nw2 else np.nan
        maciej.append({
            "miasto": city_name,
            "region": region,
            "N_warunek": nw,
            "N_sukces": ns,
            "Skutecznosc": round(acc, 1),
            "Baseline": round(base, 1),
            "Lift_pp": round(acc - base, 1),
            "Acc_1960_1992": round(a1, 1),
            "Acc_1993_2025": round(a2, 1),
            "Delta_pp": round(a2 - a1, 1),
        })

        # 2. 17.03 (Zbigniew i Patryk / Gertruda): +7d i +14d mean(Tmean) > 0
        ns7 = nt7 = ns14 = nt14 = nctrl = ns7_1 = nt7_1 = ns7_2 = nt7_2 = 0
        for y in YEARS:
            d0 = pd.Timestamp(year=y, month=3, day=17)
            w7 = df.loc[d0 + pd.Timedelta(days=1) : d0 + pd.Timedelta(days=7)]
            w14 = df.loc[d0 + pd.Timedelta(days=1) : d0 + pd.Timedelta(days=14)]
            ctrl = df.loc[d0 - pd.Timedelta(days=7) : d0 - pd.Timedelta(days=1)]
            if len(w7) >= 6:
                nt7 += 1
                ok7 = bool(w7["temperature_2m_mean"].mean() > 0.0)
                ns7 += int(ok7)
                if y <= PERIOD1_END:
                    nt7_1 += 1
                    ns7_1 += int(ok7)
                else:
                    nt7_2 += 1
                    ns7_2 += int(ok7)
            if len(w14) >= 12:
                nt14 += 1
                ns14 += int(w14["temperature_2m_mean"].mean() > 0.0)
            if len(ctrl) >= 6:
                nctrl += int(ctrl["temperature_2m_mean"].mean() > 0.0)
        patryk.append({
            "miasto": city_name,
            "region": region,
            "Acc_7d": round(ns7 / nt7 * 100.0, 1),
            "Acc_14d": round(ns14 / nt14 * 100.0, 1),
            "Baseline_przed_17_03": round(nctrl / nt7 * 100.0, 1),
            "Acc_7d_1960_1992": round(ns7_1 / nt7_1 * 100.0, 1),
            "Acc_7d_1993_2025": round(ns7_2 / nt7_2 * 100.0, 1),
        })

    return {"maciej_benchmark": maciej, "patryk_benchmark": patryk}


def main() -> int:
    if not METEO_PARQUET.exists():
        raise FileNotFoundError(f"Brak {METEO_PARQUET}. Uruchom najpierw engine/1_preprocess.py.")
    if not RULES_JSON.exists():
        raise FileNotFoundError(f"Brak {RULES_JSON}. Uruchom najpierw engine/2_parse_proverbs.py.")

    full = pd.read_parquet(METEO_PARQUET)
    with RULES_JSON.open("r", encoding="utf-8") as f:
        rules_payload = json.load(f)
    rules = rules_payload["operational_rules"]

    city_dfs: Dict[str, pd.DataFrame] = {}
    for slug, g in full.groupby("city_slug", observed=True):
        city_dfs[str(slug)] = g.sort_values("date").set_index("date")

    print(f"Załadowano {len(city_dfs)} miast i {len(rules)} reguł operacyjnych.")

    # Kalibracja Matczaka
    cal = run_benchmark_calibration(city_dfs)
    with OUT_CALIBRATION.open("w", encoding="utf-8") as f:
        json.dump(cal, f, ensure_ascii=False, indent=2)
    print("Kalibracja św. Macieja (24.02, Suwałki):", [r for r in cal["maciej_benchmark"] if r["miasto"] == "Suwałki"][0])
    print("Kalibracja 17.03 (Suwałki):", [r for r in cal["patryk_benchmark"] if r["miasto"] == "Suwałki"][0])

    rows = []
    rolling_rows = []
    for idx, rule in enumerate(rules, 1):
        if idx % 100 == 0:
            print(f"  Przetworzono {idx}/{len(rules)} reguł...", flush=True)
        for slug, df_city in city_dfs.items():
            city_name = str(df_city["city_name"].iloc[0])
            region = str(df_city["region"].iloc[0])
            if rule["rule_mode"] == "krotkoterminowa":
                res, roll_pts = evaluate_short_term(rule, df_city)
            else:
                res, roll_pts = evaluate_calendar_rule(rule, df_city, shift_days=0, use_flex=True)

            row = {
                "id": rule["id"],
                "tekst": rule["tekst"],
                "typ": rule["typ"],
                "rule_mode": rule["rule_mode"],
                "warunek_param": rule["warunek_param"],
                "prognoza_param": rule["prognoza_param"],
                "warunek_operator": rule["warunek_op"]["operator_type"],
                "prognoza_operator": rule["prognoza_op"]["operator_type"],
                "ontology_warunek": rule["warunek_op"].get("ontology_key") or "",
                "ontology_prognoza": rule["prognoza_op"].get("ontology_key") or "",
                "flex_window_days": rule["flex_window_days"],
                "kalendarz_julianski": rule["kalendarz_julianski"],
                "city_slug": slug,
                "miasto": city_name,
                "region": region,
                **res,
                "Skutecznosc_julianski": np.nan,
                "Skutecznosc_julianski_1960_1992": np.nan,
                "Skutecznosc_julianski_1993_2025": np.nan,
                "Lift_julianski": np.nan,
                "Roznica_julianski_pp": np.nan,
            }

            if rule["kalendarz_julianski"] and rule["rule_mode"] != "krotkoterminowa":
                res_j, _ = evaluate_calendar_rule(rule, df_city, shift_days=10, use_flex=True)
                row["Skutecznosc_julianski"] = res_j["Skutecznosc"]
                row["Skutecznosc_julianski_1960_1992"] = res_j["Skutecznosc_1960_1992"]
                row["Skutecznosc_julianski_1993_2025"] = res_j["Skutecznosc_1993_2025"]
                row["Lift_julianski"] = res_j["Lift_pp"]
                if pd.notna(res_j["Skutecznosc"]) and pd.notna(res["Skutecznosc"]):
                    row["Roznica_julianski_pp"] = round(res_j["Skutecznosc"] - res["Skutecznosc"], 2)

            rows.append(row)

            # Zapisz 20-letnie okna kroczące (zagregowane później w eksporcie)
            for pt in roll_pts:
                rolling_rows.append({
                    "id": rule["id"],
                    "city_slug": slug,
                    "miasto": city_name,
                    "region": region,
                    "warunek_operator": rule["warunek_op"]["operator_type"],
                    "warunek_param": rule["warunek_param"],
                    **pt,
                })

    df_res = pd.DataFrame(rows)
    # Korekta Benjamini-Hochberga (FDR) na wszystkich testowanych parach (przysłowie x miasto)
    df_res["p_value_fdr"] = benjamini_hochberg(df_res["p_value"].to_numpy(dtype=float))
    df_res["istotne_p05"] = df_res["p_value"] < 0.05
    df_res["istotne_fdr05"] = df_res["p_value_fdr"] < 0.05
    df_res["p_value"] = df_res["p_value"].round(5)
    df_res["p_value_fdr"] = df_res["p_value_fdr"].round(5)

    df_roll = pd.DataFrame(rolling_rows)

    OUT_RESULTS.parent.mkdir(parents=True, exist_ok=True)
    df_res.to_parquet(OUT_RESULTS, index=False)
    df_roll.to_parquet(OUT_ROLLING, index=False)

    n_sig_raw = int(df_res["istotne_p05"].sum())
    n_sig_fdr = int(df_res["istotne_fdr05"].sum())
    print(f"Zakończono backtest: {len(df_res)} par (przysłowie x miasto).")
    print(f"  Istotne (p < 0.05): {n_sig_raw} | Po korekcie Benjamini-Hochberga (FDR < 0.05): {n_sig_fdr}")
    print(f"  Zapisano: {OUT_RESULTS} oraz {OUT_ROLLING}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
