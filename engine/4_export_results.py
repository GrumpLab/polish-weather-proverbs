#!/usr/bin/env python3
"""
Etap 4: Walidacja przestrzenna i eksport wyników oraz raportu diagnostycznego.

Generuje:
  - wyniki_przyslowia_6_miast.csv (oraz results/wyniki.csv)
  - kalibracja_i_wyniki.md (oraz results/raport_statystyczny.md)

Raport zawiera:
  1. Kalibrację na benchmarku prof. P. Matczaka (św. Maciej 24.02 ~83%, Zbigniew i Patryk 17.03 ~66%).
  2. Statystykę odrzuconych / nieoperacyjnych przysłów oraz pokrycie METEO_ONTOLOGY.
  3. Top 15 najbardziej sprawdzalnych przysłów w Polsce (z korektą FDR Benjamini-Hochberga).
  4. Top 10 najpopularniejszych mitów (skuteczność poniżej Baseline).
  5. Porównanie regionalne 6 miast (gdzie przysłowia zdezaktualizowały się najsilniej, a gdzie przetrwały najdłużej)
     wraz z dynamiką 20-letnich okien kroczących.
  6. Osobne podsumowanie dla reguł opartych na kierunku wiatru (czy cyrkulacja wiatrowa jest bardziej
     odporna na zmiany klimatu niż reguły termiczne).
  7. Wpływ zmian klimatu (1960–1992 vs 1993–2025) oraz wariant kalendarza juliańskiego (+10 dni).
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RESULTS_PARQUET = ROOT / "data" / "backtest_results.parquet"
ROLLING_PARQUET = ROOT / "data" / "rolling_20y_results.parquet"
CALIBRATION_JSON = ROOT / "data" / "calibration_summary.json"
RULES_JSON = ROOT / "reguly_skalibrowane.json"

OUT_CSV_MAIN = ROOT / "wyniki_przyslowia_6_miast.csv"
OUT_MD_MAIN = ROOT / "kalibracja_i_wyniki.md"
RESULTS_DIR = ROOT / "results"
OUT_CSV_RES = RESULTS_DIR / "wyniki.csv"
OUT_MD_RES = RESULTS_DIR / "raport_statystyczny.md"


def main() -> int:
    df = pd.read_parquet(RESULTS_PARQUET)
    df_roll = pd.read_parquet(ROLLING_PARQUET)
    with CALIBRATION_JSON.open("r", encoding="utf-8") as f:
        cal = json.load(f)
    with RULES_JSON.open("r", encoding="utf-8") as f:
        rules_meta = json.load(f)["meta"]

    # Eksport pełnej macierzy CSV
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_CSV_MAIN, index=False)
    df.to_csv(OUT_CSV_RES, index=False)

    # Agregacja ogólnopolska (na przysłowie)
    df_pl = (
        df.groupby(
            ["id", "tekst", "typ", "rule_mode", "jednostka_N", "warunek_param", "prognoza_param", "warunek_operator", "kalendarz_julianski"],
            as_index=False,
        )
        .agg(
            N_warunek_sr=("N_warunek", "mean"),
            N_sukces_sr=("N_sukces", "mean"),
            Skutecznosc=("Skutecznosc", "mean"),
            Baseline=("Baseline", "mean"),
            Lift_pp=("Lift_pp", "mean"),
            p_value_med=("p_value", "median"),
            p_value_fdr_min=("p_value_fdr", "min"),
            miasta_fdr05=("istotne_fdr05", "sum"),
            N_1960_1992_sr=("N_warunek_1960_1992", "mean"),
            Acc_1960_1992=("Skutecznosc_1960_1992", "mean"),
            N_1993_2025_sr=("N_warunek_1993_2025", "mean"),
            Acc_1993_2025=("Skutecznosc_1993_2025", "mean"),
            Dewaluacja_Delta_pp=("Dewaluacja_Delta_pp", "mean"),
            Trend_20y_pp_dekada=("Trend_20y_pp_dekada", "mean"),
            Skutecznosc_julianski=("Skutecznosc_julianski", "mean"),
            Skutecznosc_julianski_1960_1992=("Skutecznosc_julianski_1960_1992", "mean"),
            Skutecznosc_julianski_1993_2025=("Skutecznosc_julianski_1993_2025", "mean"),
            Lift_julianski=("Lift_julianski", "mean"),
        )
    )
    df_pl.to_csv(RESULTS_DIR / "wyniki_polska.csv", index=False)

    # Podzbiory do tabel
    df_cal = df_pl[(df_pl["jednostka_N"] == "lata") & (df_pl["N_warunek_sr"] >= 10)].copy()
    top15 = df_cal[df_cal["Lift_pp"] > 0].sort_values(["Lift_pp", "Skutecznosc"], ascending=[False, False]).head(15)
    myths10 = (
        df_cal[df_cal["rule_mode"].isin(["warunkowa", "korelacja_zgodnosci", "korelacja_odwrotna", "dwustronna"])]
        .sort_values(["Lift_pp", "Skutecznosc"], ascending=[True, True])
        .head(10)
    )

    # Porównanie regionalne
    df_valid_city = df[(df["jednostka_N"] == "lata") & (df["N_warunek"] >= 10)].copy()
    reg = (
        df_valid_city.groupby(["miasto", "region"], as_index=False)
        .agg(
            n_przyslow=("id", "nunique"),
            sr_acc=("Skutecznosc", "mean"),
            sr_base=("Baseline", "mean"),
            sr_lift=("Lift_pp", "mean"),
            pct_p05=("istotne_p05", lambda s: s.mean() * 100.0),
            pct_fdr05=("istotne_fdr05", lambda s: s.mean() * 100.0),
            acc_p1=("Skutecznosc_1960_1992", "mean"),
            acc_p2=("Skutecznosc_1993_2025", "mean"),
            delta_pp=("Dewaluacja_Delta_pp", "mean"),
            trend_20y=("Trend_20y_pp_dekada", "mean"),
        )
        .sort_values("delta_pp", ascending=True)  # od najsilniejszej dewaluacji
    )

    # Analiza podgrup: wiatrowe (kierunkowe), termiczne, opadowe, radiacyjne
    wind_dir_df = df[(df["warunek_operator"] == "directional") & (df["N_warunek"] >= 10)].copy()
    therm_df = df[(df["warunek_param"].isin(["temperatura", "mroz", "przymrozek", "odwilz"])) & (df["jednostka_N"] == "lata") & (df["N_warunek"] >= 10)].copy()
    precip_df = df[(df["warunek_param"].isin(["opady_deszcz", "opady_ogolne", "opady_snieg", "pokrywa_sniezna"])) & (df["jednostka_N"] == "lata") & (df["N_warunek"] >= 10)].copy()
    rad_df = df[(df["warunek_param"].isin(["naslonecznienie", "zachmurzenie"]) | df["ontology_warunek"].isin(["pogodnie", "pochmurno"])) & (df["jednostka_N"] == "lata") & (df["N_warunek"] >= 10)].copy()

    # Reguły istotne ogólnopolsko (FDR < 0.05 w >= 4 z 6 miast)
    fdr_dist = df_pl["miasta_fdr05"].value_counts().sort_index()
    national_fdr = df_pl[df_pl["miasta_fdr05"] >= 4].sort_values(["miasta_fdr05", "Lift_pp"], ascending=[False, False])

    wind_pl = df_pl[df_pl["warunek_operator"] == "directional"].sort_values("Lift_pp", ascending=False)

    # Największy spadek (dewaluacja) i największy wzrost (1960-1992 vs 1993-2025)
    clim_sub = df_pl[(df_pl["jednostka_N"] == "lata") & (df_pl["N_1960_1992_sr"] >= 5) & (df_pl["N_1993_2025_sr"] >= 5)].dropna(subset=["Dewaluacja_Delta_pp"])
    clim_loss = clim_sub.sort_values("Dewaluacja_Delta_pp", ascending=True).head(15)
    clim_gain = clim_sub.sort_values("Dewaluacja_Delta_pp", ascending=False).head(10)

    # 20-letnie okna kroczące (średnia po Polsce w wybranych dekadach)
    roll_summary = (
        df_roll.dropna(subset=["Skutecznosc"])
        .groupby("win_start", as_index=False)
        .agg(sr_skutecznosc=("Skutecznosc", "mean"))
    )
    roll_wind = (
        df_roll[(df_roll["warunek_operator"] == "directional")].dropna(subset=["Skutecznosc"])
        .groupby("win_start", as_index=False)
        .agg(sr_wiatr=("Skutecznosc", "mean"))
    )
    roll_therm = (
        df_roll[df_roll["warunek_param"].isin(["temperatura", "mroz", "przymrozek", "odwilz"])].dropna(subset=["Skutecznosc"])
        .groupby("win_start", as_index=False)
        .agg(sr_term=("Skutecznosc", "mean"))
    )
    roll_m = roll_summary.merge(roll_wind, on="win_start", how="left").merge(roll_therm, on="win_start", how="left")

    # Kalendarz juliański
    jul_df = df_pl[df_pl["kalendarz_julianski"]].dropna(subset=["Skutecznosc_julianski"]).copy()
    jul_df["Roznica_jul_pp"] = jul_df["Skutecznosc_julianski"] - jul_df["Skutecznosc"]
    jul_df = jul_df.sort_values("Roznica_jul_pp", ascending=False)

    # Zbuduj raport Markdown
    lines = []
    lines.append("# Kalibracja i wyniki analizy statystycznej polskich przysłów pogodowych (1960–2025)")
    lines.append("")
    lines.append("## 1. Podsumowanie eksperymentu i statystyka bazy")
    lines.append("")
    lines.append(
        f"- **Baza źródłowa (`data/przyslowia.json`):** `{rules_meta['total_raw']}` przysłów ogółem."
    )
    lines.append(
        f"- **Zakwalifikowane (operacyjne):** **`{rules_meta['operational_count']}`** (`{rules_meta['operational_count']/rules_meta['total_raw']*100:.1f}%`)."
    )
    lines.append(
        f"- **Odrzucone / nieoperacyjne:** **`{rules_meta['rejected_count']}`** (`{rules_meta['rejected_count']/rules_meta['total_raw']*100:.1f}%`) — przysłowia o charakterze wyłącznie rolniczo-plonowym, fenologicznym lub metaforycznym bez mierzalnego wskaźnika meteorologicznego (`weryfikowalne_statystycznie = false`)."
    )
    lines.append(
        f"- **Liczba testowanych par (przysłowie × miasto):** `{len(df):,}` (`{rules_meta['operational_count']}` reguł × 6 miast: Suwałki, Warszawa, Gdańsk, Wrocław, Kraków, Lublin)."
    )
    lines.append(
        f"- **Istotność statystyczna:** `{int(df['istotne_p05'].sum())}` par z `p < 0,05` (`{df['istotne_p05'].mean()*100:.1f}%`), z czego **`{int(df['istotne_fdr05'].sum())}`** par przetrwało rygorystyczną korektę wielokrotnego testowania **Benjamini-Hochberga (FDR < 0,05)** (`{df['istotne_fdr05'].mean()*100:.1f}%`)."
    )
    lines.append(
        f"- **Rozkład operatorów warunku:** {rules_meta['warunek_operators']} | **prognozy:** {rules_meta['prognoza_operators']}."
    )
    lines.append(
        f"- **Załącznik metodologiczny:** definicje 10 archaizmów meteorologicznych (`METEO_ONTOLOGY`) zapisano w `tabela_operacjonalizacji.md`."
    )
    lines.append("")

    # 2. Kalibracja Matczaka
    lines.append("## 2. Kalibracja na benchmarku prof. P. Matczaka (UAM/PAN, 2020)")
    lines.append("")
    lines.append("### 2.1. Św. Maciej (24.02) — benchmark ~83% (północny wschód / Suwałki)")
    lines.append("")
    lines.append("Warunek: `T_mean(24.02) ≤ 0°C` („lodu nie stopi”) → Prognoza: `mean(T_mean)` w kolejnych 21 dniach `< 0°C` („chuchali w zimne ręce”).")
    lines.append("")
    lines.append("| Miasto | Region | N_warunek | N_sukces | Skuteczność | Baseline | Lift | 1960–1992 | 1993–2025 | Δ (Dewaluacja) |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for r in cal["maciej_benchmark"]:
        lines.append(
            f"| **{r['miasto']}** | {r['region']} | {r['N_warunek']} | {r['N_sukces']} | "
            f"**{r['Skutecznosc']:.1f}%** | {r['Baseline']:.1f}% | {r['Lift_pp']:+.1f} pp | "
            f"{r['Acc_1960_1992']:.1f}% | {r['Acc_1993_2025']:.1f}% | {r['Delta_pp']:+.1f} pp |"
        )
    lines.append("")
    lines.append("### 2.2. Św. Zbigniew i Patryk / św. Gertruda (17.03) — benchmark ~66%")
    lines.append("")
    lines.append("| Miasto | Region | Skuteczność (+7 dni) | Skuteczność (+14 dni) | Baseline (7 dni przed 17.03) | 1960–1992 (+7d) | 1993–2025 (+7d) |")
    lines.append("|---|---|---:|---:|---:|---:|---:|")
    for r in cal["patryk_benchmark"]:
        lines.append(
            f"| **{r['miasto']}** | {r['region']} | **{r['Acc_7d']:.1f}%** | {r['Acc_14d']:.1f}% | "
            f"{r['Baseline_przed_17_03']:.1f}% | {r['Acc_7d_1960_1992']:.1f}% | {r['Acc_7d_1993_2025']:.1f}% |"
        )
    lines.append("")

    # 3. Porównanie regionalne
    lines.append("## 3. Walidacja przestrzenna: porównanie 6 regionów Polski")
    lines.append("")
    lines.append(
        "Tabela uszeregowana od miasta o **najsilniejszej dewaluacji** (największy spadek skuteczności Δ% między Okresem I `1960–1992` a Okresem II `1993–2025`) "
        "do miasta, w którym stare przysłowia przetrwały najlepiej (dla reguł kalendarzowych `N ≥ 10` lat):"
    )
    lines.append("")
    lines.append("| Miasto | Region | N przysłów | Śr. skuteczność | Śr. Baseline | Śr. Lift | Istotne (p<0,05) | Istotne (FDR<0,05) | 1960–1992 | 1993–2025 | Δ Dewaluacja | Trend 20-letni |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for _, r in reg.iterrows():
        lines.append(
            f"| **{r['miasto']}** | {r['region']} | {int(r['n_przyslow'])} | {r['sr_acc']:.2f}% | {r['sr_base']:.2f}% | "
            f"**{r['sr_lift']:+.2f} pp** | {r['pct_p05']:.1f}% | {r['pct_fdr05']:.1f}% | {r['acc_p1']:.2f}% | "
            f"{r['acc_p2']:.2f}% | **{r['delta_pp']:+.2f} pp** | {r['trend_20y']:+.2f} pp/dek. |"
        )
    lines.append("")
    most_deval = reg.iloc[0]
    best_surv = reg.sort_values("sr_lift", ascending=False).iloc[0]
    lines.append(
        f"> **Wniosek przestrzenny:** Najsilniejszą dewaluację sprawdzalności odnotowano w mieście **{most_deval['miasto']}** ({most_deval['region']}, Δ = `{most_deval['delta_pp']:+.2f}` pp), "
        f"natomiast najwyższy średni zysk informacyjny ponad losowość (Lift) zachował się w mieście **{best_surv['miasto']}** ({best_surv['region']}, Lift = `{best_surv['sr_lift']:+.2f}` pp)."
    )
    lines.append("")

    # 4. Kierunek wiatru vs Temperatura (odporność na zmiany klimatu)
    lines.append("## 4. Reguły kierunku wiatru (róża wiatrów) a odporność na zmiany klimatu")
    lines.append("")
    lines.append(
        "Porównanie średniej skuteczności, zysku ponad losowość (Lift) oraz dewaluacji klimatycznej (Δ% między `1960–1992` a `1993–2025` oraz trendu w 20-letnich oknach kroczących) "
        "dla trzech głównych grup fizycznych:"
    )
    lines.append("")
    lines.append("| Grupa reguł | Liczba par (N≥10) | Śr. skuteczność | Śr. Baseline | Śr. Lift | Istotne (FDR<0,05) | 1960–1992 | 1993–2025 | Δ Dewaluacja | Trend 20-letni |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for label, sub in [
        ("Kierunek wiatru (`directional`)", wind_dir_df),
        ("Termiczne (`temperatura/mroz/przymrozek/odwilz`)", therm_df),
        ("Opadowe i śnieżne (`opady/pokrywa`)", precip_df),
        ("Radiacyjne (`shortwave_radiation_sum` / słońce)", rad_df),
    ]:
        if len(sub) == 0:
            continue
        lines.append(
            f"| **{label}** | {len(sub)} | {sub['Skutecznosc'].mean():.2f}% | {sub['Baseline'].mean():.2f}% | "
            f"**{sub['Lift_pp'].mean():+.2f} pp** | {sub['istotne_fdr05'].mean()*100:.1f}% | "
            f"{sub['Skutecznosc_1960_1992'].mean():.2f}% | {sub['Skutecznosc_1993_2025'].mean():.2f}% | "
            f"**{sub['Dewaluacja_Delta_pp'].mean():+.2f} pp** | {sub['Trend_20y_pp_dekada'].mean():+.2f} pp/dek. |"
        )
    lines.append("")

    if len(wind_pl) > 0:
        lines.append("### Szczegółowe wyniki reguł kierunkowych wiatru (średnia dla 6 miast)")
        lines.append("")
        lines.append("| ID | Przysłowie | Jedn. N | Śr. N | Skuteczność | Baseline | Lift | 1960–1992 | 1993–2025 | Δ Dewaluacja | Miasta FDR<0,05 |")
        lines.append("|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
        for _, r in wind_pl.iterrows():
            dlt = f"{r['Dewaluacja_Delta_pp']:+.1f} pp" if pd.notna(r["Dewaluacja_Delta_pp"]) else "—"
            a1 = f"{r['Acc_1960_1992']:.1f}%" if pd.notna(r["Acc_1960_1992"]) else "—"
            a2 = f"{r['Acc_1993_2025']:.1f}%" if pd.notna(r["Acc_1993_2025"]) else "—"
            lines.append(
                f"| `{r['id']}` | {r['tekst']} | {r['jednostka_N']} | {r['N_warunek_sr']:.0f} | "
                f"**{r['Skutecznosc']:.1f}%** | {r['Baseline']:.1f}% | **{r['Lift_pp']:+.1f} pp** | "
                f"{a1} | {a2} | {dlt} | {int(r['miasta_fdr05'])}/6 |"
            )
        lines.append("")

    # 5. Dynamika w 20-letnich oknach kroczących
    lines.append("## 5. Dynamika skuteczności w 20-letnich oknach kroczących (1960–2025)")
    lines.append("")
    lines.append("| Okno 20-letnie | Wszystkie reguły (%) | Reguły termiczne (%) | Reguły kierunku wiatru (%) |")
    lines.append("|---|---:|---:|---:|")
    for w_start in [1960, 1965, 1970, 1975, 1980, 1985, 1990, 1995, 2000, 2006]:
        row_r = roll_m[roll_m["win_start"] == w_start]
        if len(row_r) == 1:
            rr = row_r.iloc[0]
            lines.append(
                f"| {w_start}–{w_start+19} | {rr['sr_skutecznosc']:.2f}% | {rr['sr_term']:.2f}% | {rr['sr_wiatr']:.2f}% |"
            )
    lines.append("")

    # 6. Top 15 najbardziej sprawdzalnych przysłów
    lines.append("## 6. Top 15 najbardziej sprawdzalnych przysłów w Polsce (wg Lift ponad Baseline)")
    lines.append("")
    lines.append("| # | ID | Przysłowie | Tryb | Śr. N | Skuteczność | Baseline | Lift | Miasta FDR<0,05 | Δ Dewaluacja |")
    lines.append("|---:|---|---|---|---:|---:|---:|---:|---:|---:|")
    for i, (_, r) in enumerate(top15.iterrows(), 1):
        dlt = f"{r['Dewaluacja_Delta_pp']:+.1f} pp" if pd.notna(r["Dewaluacja_Delta_pp"]) else "—"
        lines.append(
            f"| {i} | `{r['id']}` | {r['tekst']} | {r['rule_mode']} | {r['N_warunek_sr']:.1f} | "
            f"**{r['Skutecznosc']:.1f}%** | {r['Baseline']:.1f}% | **{r['Lift_pp']:+.1f} pp** | {int(r['miasta_fdr05'])}/6 | {dlt} |"
        )
    lines.append("")

    # 7. Top 10 mitów
    lines.append("## 7. Top 10 najpopularniejszych mitów (skuteczność poniżej losowości / Baseline)")
    lines.append("")
    lines.append("| # | ID | Przysłowie | Tryb | Śr. N | Skuteczność | Baseline | Lift | Δ Dewaluacja |")
    lines.append("|---:|---|---|---|---:|---:|---:|---:|---:|")
    for i, (_, r) in enumerate(myths10.iterrows(), 1):
        dlt = f"{r['Dewaluacja_Delta_pp']:+.1f} pp" if pd.notna(r["Dewaluacja_Delta_pp"]) else "—"
        lines.append(
            f"| {i} | `{r['id']}` | {r['tekst']} | {r['rule_mode']} | {r['N_warunek_sr']:.1f} | "
            f"**{r['Skutecznosc']:.1f}%** | {r['Baseline']:.1f}% | **{r['Lift_pp']:+.1f} pp** | {dlt} |"
        )
    lines.append("")

    # 8. Największa dewaluacja klimatyczna
    lines.append("## 8. Wpływ zmian klimatu: przysłowia z największą dewaluacją (1960–1992 vs 1993–2025)")
    lines.append("")
    lines.append("### 8.1. Największy spadek skuteczności")
    lines.append("")
    lines.append("| # | ID | Przysłowie | 1960–1992 | 1993–2025 | Δ Dewaluacja | Trend 20-letni |")
    lines.append("|---:|---|---|---:|---:|---:|---:|")
    for i, (_, r) in enumerate(clim_loss.iterrows(), 1):
        tr = f"{r['Trend_20y_pp_dekada']:+.1f} pp/dek." if pd.notna(r["Trend_20y_pp_dekada"]) else "—"
        lines.append(
            f"| {i} | `{r['id']}` | {r['tekst']} | {r['Acc_1960_1992']:.1f}% | {r['Acc_1993_2025']:.1f}% | "
            f"**{r['Dewaluacja_Delta_pp']:+.1f} pp** | {tr} |"
        )
    lines.append("")

    lines.append("### 8.2. Największy wzrost skuteczności")
    lines.append("")
    lines.append("| # | ID | Przysłowie | 1960–1992 | 1993–2025 | Δ Zmiana | Trend 20-letni |")
    lines.append("|---:|---|---|---:|---:|---:|---:|")
    for i, (_, r) in enumerate(clim_gain.iterrows(), 1):
        tr = f"{r['Trend_20y_pp_dekada']:+.1f} pp/dek." if pd.notna(r["Trend_20y_pp_dekada"]) else "—"
        lines.append(
            f"| {i} | `{r['id']}` | {r['tekst']} | {r['Acc_1960_1992']:.1f}% | {r['Acc_1993_2025']:.1f}% | "
            f"**{r['Dewaluacja_Delta_pp']:+.1f} pp** | {tr} |"
        )
    lines.append("")

    # 9. Kalendarz juliański
    if len(jul_df) > 0:
        lines.append("## 9. Wariant kalendarza juliańskiego (+10 dni) — Okres I (1960–1992) vs Okres II (1993–2025)")
        lines.append("")
        jul_p1_diff = (jul_df["Skutecznosc_julianski_1960_1992"] - jul_df["Acc_1960_1992"]).mean()
        lines.append(
            f"Przetestowano **{len(jul_df)}** przysłów ze wskazaniem na kalendarz juliański w polu `uwagi`. "
            f"Średnia skuteczność gregoriańska: `{jul_df['Skutecznosc'].mean():.1f}%` vs juliańska (+10 dni): "
            f"**`{jul_df['Skutecznosc_julianski'].mean():.1f}%`** (różnica: `{jul_df['Roznica_jul_pp'].mean():+.2f}` pp; "
            f"w samym Okresie I `1960–1992`: `{jul_p1_diff:+.2f}` pp)."
        )
        lines.append("")
        lines.append("| ID | Przysłowie | Greg. (60–25) | Jul. +10d (60–25) | Δ Ogółem | Greg. (60–92) | Jul. (60–92) | Δ (60–92) |")
        lines.append("|---|---|---:|---:|---:|---:|---:|---:|")
        for _, r in jul_df.iterrows():
            d60 = r["Skutecznosc_julianski_1960_1992"] - r["Acc_1960_1992"] if (pd.notna(r["Skutecznosc_julianski_1960_1992"]) and pd.notna(r["Acc_1960_1992"])) else np.nan
            g60 = f"{r['Acc_1960_1992']:.1f}%" if pd.notna(r["Acc_1960_1992"]) else "—"
            j60 = f"{r['Skutecznosc_julianski_1960_1992']:.1f}%" if pd.notna(r["Skutecznosc_julianski_1960_1992"]) else "—"
            d60s = f"{d60:+.1f} pp" if pd.notna(d60) else "—"
            lines.append(
                f"| `{r['id']}` | {r['tekst']} | {r['Skutecznosc']:.1f}% | **{r['Skutecznosc_julianski']:.1f}%** | "
                f"{r['Roznica_jul_pp']:+.1f} pp | {g60} | {j60} | {d60s} |"
            )
        lines.append("")

    # 10. Spójność przestrzenna po korekcie FDR (Benjamini-Hochberg)
    lines.append("## 10. Rozkład istotności po korekcie Benjamini-Hochberga (FDR < 0,05) — kandydaci do głównej tabeli publikacji")
    lines.append("")
    dist_str = ", ".join(f"**{int(k)}/6 miast**: {int(v)} przysłów" for k, v in fdr_dist.items())
    lines.append(f"Rozkład liczby miast z istotnością `q < 0,05`: {dist_str}.")
    lines.append("")
    lines.append(f"### Reguły istotne statystycznie (FDR < 0,05) w co najmniej 4 z 6 miast jednocześnie (`N = {len(national_fdr)}`)")
    lines.append("")
    lines.append("| ID | Przysłowie | Tryb | Operator warunku | Miasta FDR<0,05 | Śr. Skuteczność | Baseline | Lift | Δ Dewaluacja |")
    lines.append("|---|---|---|---|---:|---:|---:|---:|---:|")
    for _, r in national_fdr.head(25).iterrows():
        dlt = f"{r['Dewaluacja_Delta_pp']:+.1f} pp" if pd.notna(r["Dewaluacja_Delta_pp"]) else "—"
        lines.append(
            f"| `{r['id']}` | {r['tekst']} | {r['rule_mode']} | `{r['warunek_operator']}` | **{int(r['miasta_fdr05'])}/6** | "
            f"**{r['Skutecznosc']:.1f}%** | {r['Baseline']:.1f}% | **{r['Lift_pp']:+.1f} pp** | {dlt} |"
        )
    lines.append("")

    md_text = "\n".join(lines)
    OUT_MD_MAIN.write_text(md_text, encoding="utf-8")
    OUT_MD_RES.write_text(md_text, encoding="utf-8")

    print("Wygenerowano raporty i pliki eksportowe:")
    print(f"  - {OUT_CSV_MAIN} ({len(df)} wierszy)")
    print(f"  - {OUT_MD_MAIN}")
    print(f"  - {OUT_CSV_RES}")
    print(f"  - {OUT_MD_RES}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
