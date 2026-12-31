#!/usr/bin/env python3
"""
Etap 1: Normalizacja danych dziennych (1960–2025) dla 6 miast Polski,
konstrukcja 8-sektorowej róży wiatrów, wskaźników kroczących oraz lokalnych norm
klimatycznych WMO (1961–1990) i percentyli (P10, P25, P50, P75, P90) dla każdego
miasta i dnia roku (DOY).

Wyjście:
  - meteo_6_miast_1960_2025.parquet
  - data/normy_wmo_1961_1990.parquet
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
CACHE_DIR = ROOT / "data" / "weather_cache"
OUT_PARQUET = ROOT / "meteo_6_miast_1960_2025.parquet"
OUT_NORMS = ROOT / "data" / "normy_wmo_1961_1990.parquet"

CITIES = {
    "suwalki": {"name": "Suwałki", "region": "północny wschód", "lat": 54.1115, "lon": 22.9308},
    "warszawa": {"name": "Warszawa", "region": "centrum", "lat": 52.2297, "lon": 21.0122},
    "gdansk": {"name": "Gdańsk", "region": "wybrzeże", "lat": 54.3520, "lon": 18.6466},
    "wroclaw": {"name": "Wrocław", "region": "południowy zachód", "lat": 51.1079, "lon": 17.0385},
    "krakow": {"name": "Kraków", "region": "południe", "lat": 50.0647, "lon": 19.9450},
    "lublin": {"name": "Lublin", "region": "wschód", "lat": 51.2465, "lon": 22.5684},
}

WMO_START = 1961
WMO_END = 1990
PERCENTILES = [10, 25, 50, 75, 90]
NORM_VARS = [
    "temperature_2m_mean",
    "temperature_2m_min",
    "temperature_2m_max",
    "precipitation_sum",
    "wind_speed_10m_max",
    "shortwave_radiation_sum",
    "cloud_cover_mean",
    "sunshine_duration",
    "diurnal_range",
    "rolling_7d_tmean_std",
]


def deg_to_wind_sector(deg: pd.Series) -> pd.Series:
    """
    Przelicza azymut wiatru (0–360°) na 8 sektorów róży wiatrów:
      N : [337.5, 360) lub [0, 22.5)
      NE: [22.5, 67.5)
      E : [67.5, 112.5)
      SE: [112.5, 157.5)
      S : [157.5, 202.5)
      SW: [202.5, 247.5)
      W : [247.5, 292.5)
      NW: [292.5, 337.5)
    """
    d = pd.to_numeric(deg, errors="coerce") % 360.0
    sectors = np.array(["N", "NE", "E", "SE", "S", "SW", "W", "NW"], dtype=object)
    idx = np.floor(((d + 22.5) % 360.0) / 45.0).astype("Int64")
    out = pd.Series(pd.NA, index=deg.index, dtype="object")
    valid = idx.notna()
    out.loc[valid] = sectors[idx.loc[valid].to_numpy(dtype=int)]
    return out


def compute_wmo_norms(df: pd.DataFrame) -> pd.DataFrame:
    """
    Oblicza lokalne normy klimatyczne (średnia, odch. std., P10, P25, P50, P75, P90)
    dla każdego (city_slug, doy) w oknie referencyjnym WMO 1961–1990.
    Dla stabilności statystycznej DOY stosuje kołowe okno +/- 3 dni (210 obserwacji/DOY).
    """
    ref = df[(df["year"] >= WMO_START) & (df["year"] <= WMO_END)].copy()
    records = []

    for slug, g in ref.groupby("city_slug", sort=False):
        doy_vals = g["doy"].to_numpy()
        p95_wind_all = float(np.nanpercentile(g["wind_speed_10m_max"].to_numpy(dtype=float), 95))
        for doy in range(1, 367):
            dist = np.abs(doy_vals - doy)
            dist = np.minimum(dist, 366 - dist)
            sub = g.loc[dist <= 3]
            row = {"city_slug": slug, "doy": doy, "wind_speed_10m_max_p95_all": p95_wind_all}
            for col in NORM_VARS:
                vals = sub[col].dropna().to_numpy(dtype=float)
                if len(vals) == 0:
                    row[f"{col}_mean_wmo"] = np.nan
                    row[f"{col}_std_wmo"] = np.nan
                    for p in PERCENTILES:
                        row[f"{col}_p{p}_wmo"] = np.nan
                else:
                    row[f"{col}_mean_wmo"] = float(np.mean(vals))
                    row[f"{col}_std_wmo"] = float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0
                    qs = np.percentile(vals, PERCENTILES)
                    for p, qv in zip(PERCENTILES, qs):
                        row[f"{col}_p{p}_wmo"] = float(qv)
            records.append(row)

    return pd.DataFrame(records)


def build_dataset() -> pd.DataFrame:
    frames = []
    missing = []
    for slug, meta in CITIES.items():
        path = CACHE_DIR / f"{slug}.csv"
        if not path.exists():
            missing.append(slug)
            continue
        df = pd.read_csv(path, parse_dates=["date"])
        df = df.sort_values("date").drop_duplicates(subset=["date"]).reset_index(drop=True)
        if "shortwave_radiation_sum" not in df.columns:
            raise ValueError(f"Brak kolumny shortwave_radiation_sum w {path}. Uruchom fetch_weather.py.")

        df["city_slug"] = slug
        df["city_name"] = meta["name"]
        df["region"] = meta["region"]
        df["lat"] = meta["lat"]
        df["lon"] = meta["lon"]
        df["year"] = df["date"].dt.year.astype("int16")
        df["month"] = df["date"].dt.month.astype("int8")
        df["day"] = df["date"].dt.day.astype("int8")
        df["doy"] = df["date"].dt.dayofyear.astype("int16")

        # Wskaźniki dobowe i kroczące wymagane przez METEO_ONTOLOGY
        df["diurnal_range"] = df["temperature_2m_max"] - df["temperature_2m_min"]
        df["rolling_7d_tmean_std"] = df["temperature_2m_mean"].rolling(7, min_periods=4).std()
        df["rolling_3d_rain_gt1_all"] = (
            (df["rain_sum"] > 1.0).astype("int8").rolling(3, min_periods=3).min() == 1
        )
        df["rolling_14d_precip_sum"] = df["precipitation_sum"].rolling(14, min_periods=10).sum()

        df["wind_sector"] = deg_to_wind_sector(df["wind_direction_10m_dominant"])
        df["is_storm"] = (
            ((df["precipitation_sum"] >= 8.0) & (df["wind_gusts_10m_max"] >= 40.0))
            | ((df["precipitation_sum"] >= 15.0) & (df["temperature_2m_mean"] >= 10.0))
        )
        df["is_fog"] = (df["relative_humidity_2m_mean"] >= 90.0) & (df["wind_speed_10m_max"] <= 18.0)
        df["is_dew"] = (
            (df["relative_humidity_2m_mean"] >= 82.0)
            & (df["temperature_2m_min"] > 0.0)
            & (df["precipitation_sum"] < 0.5)
            & (df["cloud_cover_mean"] <= 65.0)
        )
        df["is_hoarfrost"] = (
            (df["temperature_2m_min"] <= 0.0)
            & (df["relative_humidity_2m_mean"] >= 82.0)
            & (df["precipitation_sum"] < 0.5)
        )
        frames.append(df)

    if missing:
        raise FileNotFoundError(
            f"Brak plików cache dla miast: {missing}. Poczekaj na zakończenie scripts/fetch_weather.py."
        )

    full = pd.concat(frames, ignore_index=True)
    print(f"Połączono {len(frames)} miast: {len(full):,} wierszy ({full['date'].min().date()} .. {full['date'].max().date()})")

    norms = compute_wmo_norms(full)
    norms.to_parquet(OUT_NORMS, index=False)
    print(f"Zapisano normy WMO (1961–1990): {OUT_NORMS} ({len(norms)} wierszy)")

    full = full.merge(norms, on=["city_slug", "doy"], how="left")
    full["tmean_anom_wmo"] = full["temperature_2m_mean"] - full["temperature_2m_mean_mean_wmo"]
    full["precip_anom_wmo"] = full["precipitation_sum"] - full["precipitation_sum_mean_wmo"]

    # Flagi ontologiczne METEO_ONTOLOGY (wektorowo, gotowe dla silnika backtestu)
    full["flag_pogoda_w_kratke"] = (
        (full["rolling_7d_tmean_std"] > full["rolling_7d_tmean_std_p75_wmo"])
        | (full["diurnal_range"] > full["diurnal_range_p75_wmo"])
    )
    full["flag_szadz"] = (
        (full["temperature_2m_mean"] < 0.0)
        & (full["temperature_2m_mean"] > -10.0)
        & (full["relative_humidity_2m_mean"] > 85.0)
        & (full["wind_speed_10m_max"] < 15.0)
    )
    full["flag_plucha_szaruga"] = (
        full["rolling_3d_rain_gt1_all"]
        & (full["shortwave_radiation_sum"] < full["shortwave_radiation_sum_p25_wmo"])
    )
    full["flag_wichura"] = (
        (full["wind_gusts_10m_max"] >= 60.0)
        | (full["wind_speed_10m_max"] > full["wind_speed_10m_max_p95_all"])
    )
    full["flag_zawierucha"] = (full["wind_gusts_10m_max"] >= 50.0) & (full["snowfall_sum"] > 0.0)
    full["flag_przymrozek"] = (full["temperature_2m_min"] <= 0.0) & (full["temperature_2m_max"] > 0.0)
    full["flag_tegi_mroz"] = full["temperature_2m_min"] < -10.0
    full["flag_posucha"] = (
        (full["rolling_14d_precip_sum"] < 2.0)
        & (full["month"].between(4, 9))
    )
    full["flag_pogodnie"] = full["shortwave_radiation_sum"] > full["shortwave_radiation_sum_p75_wmo"]
    full["flag_pochmurno"] = full["shortwave_radiation_sum"] < full["shortwave_radiation_sum_p25_wmo"]

    for cat_col in ["city_slug", "city_name", "region", "wind_sector"]:
        full[cat_col] = full[cat_col].astype("category")

    full.to_parquet(OUT_PARQUET, index=False)
    size_mb = OUT_PARQUET.stat().st_size / (1024 * 1024)
    print(f"Zapisano zbiór główny: {OUT_PARQUET} ({size_mb:.2f} MB)")

    n_check = full.loc[
        (full["wind_direction_10m_dominant"] >= 337.5) | (full["wind_direction_10m_dominant"] < 22.5),
        "wind_sector",
    ].unique().tolist()
    assert n_check == ["N"], f"Błąd sektora N: {n_check}"
    print("Rozkład sektorów róży wiatrów (%):", (full["wind_sector"].value_counts(normalize=True) * 100).round(1).to_dict())
    return full


if __name__ == "__main__":
    build_dataset()
    sys.exit(0)
