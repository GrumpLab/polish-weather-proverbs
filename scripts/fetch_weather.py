#!/usr/bin/env python3
"""
Pobiera dzienne historyczne dane meteorologiczne (1960-2025) z Open-Meteo Archive API
dla 6 reprezentatywnych miast Polski i zapisuje je w data/weather_cache/.
"""

import argparse
import sys
import time
from pathlib import Path

import pandas as pd
import requests

API_URL = "https://archive-api.open-meteo.com/v1/archive"
START_DATE = "1960-01-01"
END_DATE = "2025-12-31"
TIMEZONE = "Europe/Warsaw"

CITIES = {
    "suwalki": {"name": "Suwałki", "region": "północny wschód", "lat": 54.1115, "lon": 22.9308},
    "warszawa": {"name": "Warszawa", "region": "centrum", "lat": 52.2297, "lon": 21.0122},
    "gdansk": {"name": "Gdańsk", "region": "wybrzeże", "lat": 54.3520, "lon": 18.6466},
    "wroclaw": {"name": "Wrocław", "region": "południowy zachód", "lat": 51.1079, "lon": 17.0385},
    "krakow": {"name": "Kraków", "region": "południe", "lat": 50.0647, "lon": 19.9450},
    "lublin": {"name": "Lublin", "region": "wschód", "lat": 51.2465, "lon": 22.5684},
}

# Zoptymalizowany zestaw 14 zmiennych dziennych (zawiera shortwave_radiation_sum i wind_direction_10m_dominant)
DAILY_VARS = [
    "temperature_2m_max",
    "temperature_2m_min",
    "temperature_2m_mean",
    "precipitation_sum",
    "rain_sum",
    "snowfall_sum",
    "wind_speed_10m_max",
    "wind_gusts_10m_max",
    "wind_direction_10m_dominant",
    "shortwave_radiation_sum",
    "sunshine_duration",
    "cloud_cover_mean",
    "relative_humidity_2m_mean",
    "snow_depth_max",
]

CACHE_DIR = Path(__file__).resolve().parent.parent / "data" / "weather_cache"


def is_cache_complete(path: Path) -> bool:
    if not path.exists():
        return False
    try:
        df = pd.read_csv(path, nrows=5)
        required = {"date"} | set(DAILY_VARS)
        if not required.issubset(df.columns):
            return False
        with path.open("r", encoding="utf-8") as f:
            line_count = sum(1 for _ in f) - 1
        return line_count >= 24000
    except Exception:
        return False


def fetch_city(slug: str, meta: dict, force: bool = False) -> bool:
    """Zwraca True jeśli wykonano żądanie do API, False jeśli użyto cache."""
    out_path = CACHE_DIR / f"{slug}.csv"
    if not force and is_cache_complete(out_path):
        print(f"[CACHE] {meta['name']}: {out_path.name}", flush=True)
        return False

    params = {
        "latitude": meta["lat"],
        "longitude": meta["lon"],
        "start_date": START_DATE,
        "end_date": END_DATE,
        "daily": ",".join(DAILY_VARS),
        "timezone": TIMEZONE,
    }

    last_err = None
    for attempt in range(1, 10):
        try:
            resp = requests.get(API_URL, params=params, timeout=120)
            if resp.status_code == 429:
                retry_after = resp.headers.get("Retry-After")
                wait = int(retry_after) + 5 if (retry_after and retry_after.isdigit()) else 65
                print(f"[429 {attempt}] {meta['name']}: limit API, czekam {wait}s...", flush=True)
                time.sleep(wait)
                continue
            if resp.status_code >= 500:
                wait = min(60, 5 * attempt)
                print(f"[{resp.status_code} {attempt}] {meta['name']}: błąd serwera, czekam {wait}s...", flush=True)
                time.sleep(wait)
                continue
            resp.raise_for_status()
            payload = resp.json()
            if "daily" not in payload:
                raise ValueError(f"Brak sekcji 'daily' w odpowiedzi API: {payload}")
            df = pd.DataFrame(payload["daily"]).rename(columns={"time": "date"})
            df.to_csv(out_path, index=False)
            nulls = int(df.isna().sum().sum())
            print(
                f"[OK] {meta['name']} ({meta['region']}): {len(df)} dni "
                f"({df['date'].iloc[0]} .. {df['date'].iloc[-1]}), NaN={nulls} -> {out_path.name}",
                flush=True,
            )
            return True
        except Exception as exc:
            last_err = exc
            wait = min(60, 5 * attempt)
            print(f"[ERR {attempt}] {meta['name']}: {exc}, czekam {wait}s...", flush=True)
            time.sleep(wait)

    raise RuntimeError(f"Nie udało się pobrać danych dla {meta['name']}: {last_err}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Pobierz dane historyczne Open-Meteo (1960-2025).")
    parser.add_argument("--force", action="store_true", help="Wymuś ponowne pobranie mimo cache.")
    args = parser.parse_args()

    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    city_items = list(CITIES.items())
    for idx, (slug, meta) in enumerate(city_items):
        fetched = fetch_city(slug, meta, force=args.force)
        if fetched and idx < len(city_items) - 1:
            time.sleep(3)
    print("Gotowe. Wszystkie miasta zapisane w", CACHE_DIR, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
