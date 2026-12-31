#!/usr/bin/env python3
"""
Etap 2: Parser bazy ~700 przysłów (data/przyslowia.json) do ustrukturyzowanego,
operacyjnego schematu JSON (reguly_skalibrowane.json) oraz słownik operacjonalizacji
archaizmów meteorologicznych (METEO_ONTOLOGY) eksportowany do tabela_operacjonalizacji.md.

Obsługuje 4 typy operatorów w warunkach i skutkach:
  a) absolute     – progi fizyczne (np. T_min < 0, T_mean <= 0, precipitation_sum > 1.0)
  b) quantile_wmo – progi relatywne względem okresu referencyjnego WMO 1961–1990 (P10/P25/P50/P75/P90)
  c) directional  – kierunki róży wiatrów (N, NE, E, SE, S, SW, W, NW) z tolerancją sąsiednich sektorów
  d) variability  – zmienność pogody (odch. std. temp. dobowej / amplituda > P75 WMO)

Dodatkowo integruje słownik METEO_ONTOLOGY (flagi logiczne True/False) oraz elastyczne okno
czasowe +/- 3 dni dla dat imieninowych.
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
PROVERBS_PATH = ROOT / "data" / "przyslowia.json"
OUT_JSON = ROOT / "reguly_skalibrowane.json"
OUT_ONTOLOGY_MD = ROOT / "tabela_operacjonalizacji.md"

SECTOR_ORDER = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]

# =============================================================================
# SŁOWNIK OPERACJONALIZACJI ARCHAIZMÓW METEOROLOGICZNYCH (METEO_ONTOLOGY)
# Mapuje pojęcia języka naturalnego na funkcje zwracające serię boolowską (True/False)
# na podstawie dziennych zmiennych Open-Meteo (ERA5) oraz norm WMO 1961–1990.
# =============================================================================
METEO_ONTOLOGY: Dict[str, Dict[str, Any]] = {
    "pogoda_w_kratke": {
        "nazwa_pl": "Pogoda w kratkę / marcowa zmienność",
        "archaizmy": "w garncu, w kratkę, na przemian, przeplatana, zmienna aura",
        "zmienne": "temperature_2m_mean, temperature_2m_max, temperature_2m_min, normy WMO DOY (P75)",
        "formula_latex": r"$\sigma_{7d}(T_{\text{mean}}) > P_{75,\text{DOY}} \;\lor\; (T_{\max} - T_{\min}) > P_{75,\text{DOY}}$",
        "formula_code": "rolling_7d_std(temperature_2m_mean) > P75_doy OR (temperature_2m_max - temperature_2m_min) > P75_doy",
        "operator_type": "variability",
        "flag_col": "flag_pogoda_w_kratke",
        "fn": lambda df: (
            (df["rolling_7d_tmean_std"] > df["rolling_7d_tmean_std_p75_wmo"])
            | ((df["temperature_2m_max"] - df["temperature_2m_min"]) > df["diurnal_range_p75_wmo"])
        ),
    },
    "szadz": {
        "nazwa_pl": "Szadź / okiść / szron mroźny",
        "archaizmy": "szadź, okiść, sadź, oszronione drzewa",
        "zmienne": "temperature_2m_mean, relative_humidity_2m_mean, wind_speed_10m_max",
        "formula_latex": r"$(-10^\circ\text{C} < T_{\text{mean}} < 0^\circ\text{C}) \;\land\; (\text{RH} > 85\%) \;\land\; (V_{\max} < 15\;\text{km/h})$",
        "formula_code": "(temperature_2m_mean < 0) AND (temperature_2m_mean > -10) AND (relative_humidity_2m_mean > 85) AND (wind_speed_10m_max < 15)",
        "operator_type": "absolute",
        "flag_col": "flag_szadz",
        "fn": lambda df: (
            (df["temperature_2m_mean"] < 0.0)
            & (df["temperature_2m_mean"] > -10.0)
            & (df["relative_humidity_2m_mean"] > 85.0)
            & (df["wind_speed_10m_max"] < 15.0)
        ),
    },
    "plucha_szaruga": {
        "nazwa_pl": "Plucha / szaruga / słota",
        "archaizmy": "plucha, szaruga, słota, chlapa, niepogoda wielodniowa",
        "zmienne": "rain_sum, shortwave_radiation_sum, normy WMO DOY (P25)",
        "formula_latex": r"$\min_{3d}(\text{rain\_sum} > 1{,}0\;\text{mm}) = \text{True} \;\land\; (R_{\text{sw}} < P_{25,\text{DOY}})$",
        "formula_code": "rolling_3d_min(rain_sum > 1.0) == True AND (shortwave_radiation_sum < P25_doy)",
        "operator_type": "absolute",
        "flag_col": "flag_plucha_szaruga",
        "fn": lambda df: (
            ((df["rain_sum"] > 1.0).astype("int8").rolling(3, min_periods=3).min() == 1)
            & (df["shortwave_radiation_sum"] < df["shortwave_radiation_sum_p25_wmo"])
        ),
    },
    "wichura": {
        "nazwa_pl": "Wichura / nawałnica wiatrowa",
        "archaizmy": "wichura, wicher, zawierucha wietrzna, huragan",
        "zmienne": "wind_gusts_10m_max, wind_speed_10m_max, P95_all (1961–1990)",
        "formula_latex": r"$(V_{\text{gust}} \ge 60\;\text{km/h}) \;\lor\; (V_{\max} > P_{95,\text{all}})$",
        "formula_code": "(wind_gusts_10m_max >= 60) OR (wind_speed_10m_max > P95_all)",
        "operator_type": "absolute",
        "flag_col": "flag_wichura",
        "fn": lambda df: (
            (df["wind_gusts_10m_max"] >= 60.0)
            | (df["wind_speed_10m_max"] > df["wind_speed_10m_max_p95_all"])
        ),
    },
    "zawierucha": {
        "nazwa_pl": "Zawierucha / zamieć śnieżna",
        "archaizmy": "zawierucha, zamieć, zawieja, zadymka",
        "zmienne": "wind_gusts_10m_max, snowfall_sum",
        "formula_latex": r"$(V_{\text{gust}} \ge 50\;\text{km/h}) \;\land\; (\text{snowfall\_sum} > 0\;\text{cm})$",
        "formula_code": "(wind_gusts_10m_max >= 50) AND (snowfall_sum > 0)",
        "operator_type": "absolute",
        "flag_col": "flag_zawierucha",
        "fn": lambda df: (df["wind_gusts_10m_max"] >= 50.0) & (df["snowfall_sum"] > 0.0),
    },
    "przymrozek": {
        "nazwa_pl": "Przymrozek (radiacyjny / wiosenny / jesienny)",
        "archaizmy": "przymrozek, zimni ogrodnicy, zimna Zośka, nocny chłód",
        "zmienne": "temperature_2m_min, temperature_2m_max",
        "formula_latex": r"$(T_{\min} \le 0^\circ\text{C}) \;\land\; (T_{\max} > 0^\circ\text{C})$",
        "formula_code": "(temperature_2m_min <= 0) AND (temperature_2m_max > 0)",
        "operator_type": "absolute",
        "flag_col": "flag_przymrozek",
        "fn": lambda df: (df["temperature_2m_min"] <= 0.0) & (df["temperature_2m_max"] > 0.0),
    },
    "tegi_mroz": {
        "nazwa_pl": "Tęgi mróz / trzaskający mróz",
        "archaizmy": "tęgi mróz, ostry mróz, silny mróz, siarczysty mróz, kożuch/sanie",
        "zmienne": "temperature_2m_min",
        "formula_latex": r"$T_{\min} < -10^\circ\text{C}$",
        "formula_code": "(temperature_2m_min < -10)",
        "operator_type": "absolute",
        "flag_col": "flag_tegi_mroz",
        "fn": lambda df: df["temperature_2m_min"] < -10.0,
    },
    "posucha": {
        "nazwa_pl": "Posucha / susza wegetacyjna",
        "archaizmy": "posucha, susza, spieka, brak deszczu w polu (sezon IV–IX)",
        "zmienne": "precipitation_sum (suma krocząca 14-dniowa), miesiąc (IV–IX)",
        "formula_latex": r"$\sum_{14d} P < 2{,}0\;\text{mm} \;\land\; m \in \{4,\dots,9\}$",
        "formula_code": "rolling_14d_sum(precipitation_sum) < 2.0 (w sezonie IV-IX)",
        "operator_type": "absolute",
        "flag_col": "flag_posucha",
        "fn": lambda df: (
            (df["precipitation_sum"].rolling(14, min_periods=10).sum() < 2.0)
            & (df["month"].between(4, 9))
        ),
    },
    "pogodnie": {
        "nazwa_pl": "Pogodnie / słonecznie / jasno",
        "archaizmy": "pogodnie, słonecznie, jasny dzień, słońce świeci",
        "zmienne": "shortwave_radiation_sum, normy WMO DOY (P75)",
        "formula_latex": r"$R_{\text{sw}} > P_{75,\text{DOY}}$",
        "formula_code": "(shortwave_radiation_sum > P75_doy)",
        "operator_type": "quantile_wmo",
        "flag_col": "flag_pogodnie",
        "fn": lambda df: df["shortwave_radiation_sum"] > df["shortwave_radiation_sum_p75_wmo"],
    },
    "pochmurno": {
        "nazwa_pl": "Pochmurno / mglisto / bezsłonecznie",
        "archaizmy": "pochmurno, chmurno, bez słońca, zasnute niebo",
        "zmienne": "shortwave_radiation_sum, normy WMO DOY (P25)",
        "formula_latex": r"$R_{\text{sw}} < P_{25,\text{DOY}}$",
        "formula_code": "(shortwave_radiation_sum < P25_doy)",
        "operator_type": "quantile_wmo",
        "flag_col": "flag_pochmurno",
        "fn": lambda df: df["shortwave_radiation_sum"] < df["shortwave_radiation_sum_p25_wmo"],
    },
}


def compute_ontology_flags(df: pd.DataFrame) -> pd.DataFrame:
    """Oblicza wszystkie 10 flag logicznych METEO_ONTOLOGY na przekazanym DataFrame."""
    out = pd.DataFrame(index=df.index)
    for key, spec in METEO_ONTOLOGY.items():
        out[spec["flag_col"]] = spec["fn"](df).fillna(False).astype(bool)
    return out


def export_ontology_table(out_path: Path = OUT_ONTOLOGY_MD) -> None:
    """Zapisuje tabelę operacjonalizacji archaizmów meteorologicznych gotową do publikacji."""
    lines = [
        "# Załącznik metodologiczny: Tabela operacjonalizacji archaizmów meteorologicznych (`METEO_ONTOLOGY`)",
        "",
        "Poniższa tabela dokumentuje formalne przełożenie tradycyjnych pojęć i archaizmów z polskich przysłów "
        "pogodowych na jednoznaczne, odtwarzalne flagi logiczne (`True`/`False`) obliczane na dziennych "
        "szeregach meteorologicznych Open-Meteo Archive API (reanaliza ERA5, 1960–2025) oraz lokalnych "
        "percentylach okresu referencyjnego WMO **1961–1990** (wyznaczonych per miasto i dzień roku DOY "
        "w kołowym oknie ±3 dni).",
        "",
        "| Klucz ontologii | Pojęcie meteorologiczne | Przykładowe archaizmy / frazy w przysłowiach | Typ operatora | Definicja formalna (Open-Meteo / WMO 1961–1990) | Zmienne wejściowe |",
        "|---|---|---|---|---|---|",
    ]
    for key, spec in METEO_ONTOLOGY.items():
        lines.append(
            f"| `{key}` | {spec['nazwa_pl']} | {spec['archaizmy']} | `{spec['operator_type']}` | "
            f"`{spec['formula_code']}` | {spec['zmienne']} |"
        )
    lines.extend([
        "",
        "## Dodatkowe reguły operacjonalizacji w silniku",
        "",
        "1. **Róża wiatrów (8 sektorów):** azymut `wind_direction_10m_dominant` (0–360°) mapowany jest na sektory `N, NE, E, SE, S, SW, W, NW` o szerokości 45° każdy (sektor `N`: `≥ 337.5°` lub `< 22.5°`). Dla operatorów kierunkowych domyślnie dopuszczana jest tolerancja ±1 sąsiedniego sektora (np. wiatr ze wschodu `E` obejmuje `NE, E, SE`).",
        "2. **Progi relatywne (kwantylowe WMO 1961–1990):** określenia relatywne (*ciepły miesiąc*, *chłodny marzec*, *mokre lato*, *sucha jesień*) oceniane są względem lokalnych percentyli okresu referencyjnego WMO 1961–1990 (`P10, P25, P50, P75, P90`), co zapewnia pełną porównywalność między regionami Polski (np. Suwałki vs Wrocław).",
        "3. **Elastyczne okno kalendarzowe (±3 dni):** dla przysłów przypisanych do pojedynczej daty imieninowej (np. św. Macieja 24.02, św. Gertrudy/Patryka 17.03, św. Jana 24.06) silnik wspiera elastyczne okno ±3 dni wokół daty referencyjnej (oraz wariant kalibracyjny dla dokładnej daty i przesunięcia juliańskiego +10 dni).",
        "4. **Korekta wielokrotnego testowania:** istotność statystyczna każdej pary (przysłowie × miasto) oceniana jest jednostronnym dokładnym testem Fishera (lub testem dwumianowym dla reguł zgodności/bezwarunkowych), a następnie korygowana procedurą **Benjamini-Hochberga (FDR)**.",
        "",
    ])
    out_path.write_text("\n".join(lines), encoding="utf-8")


JULIAN_RE = re.compile(r"julia|\+10|10.?13\s*dni|ok\.\s*10\s*dni", re.I)
UNCONDITIONAL_RE = re.compile(
    r"^(dzień św\.|miesiąc |okres |połowa |półmetek |początek |koniec |nadejście |okolice |przełomowy dzień)",
    re.I,
)
SIMILARITY_RE = re.compile(
    r"taka sama|podobn|analogiczn|charakter pogody|proporcjonaln|taki sam|zbliżon|odzwierciedlen|zbieżność",
    re.I,
)
REVERSAL_RE = re.compile(
    r"odwróc|zmiana reżimu|albo ją bogaci|lody łamie.*sam zrobi|odwilż po mrozach lub mróz po odwilży",
    re.I,
)
TWOSIDED_RE = re.compile(r"mroz_vs_cieplo|przedluzona_zima_przy_mrozie", re.I)


def sector_with_neighbors(sector: str) -> List[str]:
    idx = SECTOR_ORDER.index(sector)
    return [SECTOR_ORDER[(idx - 1) % 8], sector, SECTOR_ORDER[(idx + 1) % 8]]


def _has(text: str, *keywords: str) -> bool:
    t = text.lower()
    return any(k in t for k in keywords)


def parse_clause(
    param: str,
    wartosc: str,
    tekst: str,
    is_short: bool,
    is_condition: bool,
    allow_adjacent_wind: bool = True,
) -> Dict[str, Any]:
    """Mapuje (parametr, opis tekstowy) na ustrukturyzowany operator (z uwzględnieniem METEO_ONTOLOGY)."""
    v = (wartosc or "").lower().replace("_", " ")
    t = (tekst or "").lower()

    # 1. OPERATOR KIERUNKOWY (WIATR)
    if param == "wiatr":
        sectors = []
        if _has(v, "północ", "polnoc"):
            sectors.append("N")
        if _has(v, "wschód", "wschod"):
            sectors.append("E")
        if _has(v, "połudn", "poludn"):
            sectors.append("S")
        if _has(v, "zachód", "zachod"):
            sectors.append("W")
        if sectors:
            expanded = []
            for s in sectors:
                expanded.extend(sector_with_neighbors(s) if allow_adjacent_wind else [s])
            expanded = list(dict.fromkeys(expanded))
            return {
                "operator_type": "directional",
                "variable": "wind_sector",
                "primary_sectors": sectors,
                "allowed_sectors": expanded,
                "tolerance_adjacent": allow_adjacent_wind,
            }
        if _has(v, "zmienn"):
            return {
                "operator_type": "variability",
                "variable": "wind_direction_10m_dominant",
                "metric": "sector_change",
                "threshold": 90.0,
                "cmp": ">=",
            }
        if _has(v, "słab", "slab", "spokoj", "cisza", "spadek"):
            return {
                "operator_type": "quantile_wmo",
                "variable": "wind_speed_10m_max",
                "agg": "mean",
                "quantile": "p25",
                "cmp": "<=",
            }
        if _has(v, "wichur", "nawałnic", "wicher") or _has(t, "wichur"):
            return {
                "operator_type": "absolute",
                "ontology_key": "wichura",
                "variable": "flag_wichura",
                "agg": "any",
                "threshold": 1,
                "cmp": ">=",
            }
        if is_short:
            return {
                "operator_type": "absolute",
                "variable": "wind_gusts_10m_max",
                "agg": "max",
                "threshold": 45.0,
                "cmp": ">=",
            }
        return {
            "operator_type": "quantile_wmo",
            "variable": "wind_speed_10m_max",
            "agg": "mean",
            "quantile": "p75",
            "cmp": ">=",
        }

    # 2. OPERATOR ZMIENNOŚCI (METEO_ONTOLOGY: pogoda_w_kratke)
    if _has(v, "zmienn", "w garncu", "na przemian", "przeplat") or _has(t, "w garncu", "przeplata", "w kratk"):
        return {
            "operator_type": "variability",
            "ontology_key": "pogoda_w_kratke",
            "variable": "flag_pogoda_w_kratke",
            "agg": "frac",
            "threshold": 0.35,
            "cmp": ">=",
        }

    # 3. SZADŹ / SZRON
    if param == "szron" or _has(v, "szadź", "szadz", "okiść") or _has(t, "szadź", "szadzi", "okiść"):
        return {
            "operator_type": "absolute",
            "ontology_key": "szadz",
            "variable": "flag_szadz",
            "agg": "any",
            "threshold": 1,
            "cmp": ">=",
        }

    # 4. ZAWIERUCHA / ZAMIEĆ
    if _has(v, "zawiej", "zawieruch", "zamie") or _has(t, "zawieruch", "zamieć", "zawieja"):
        return {
            "operator_type": "absolute",
            "ontology_key": "zawierucha",
            "variable": "flag_zawierucha",
            "agg": "any",
            "threshold": 1,
            "cmp": ">=",
        }

    # 5. PLUCHA / SZARUGA / SŁOTA
    if _has(v, "pluch", "szarug", "słot", "slot", "błot") and not _has(v, "bez", "brak"):
        return {
            "operator_type": "absolute",
            "ontology_key": "plucha_szaruga",
            "variable": "flag_plucha_szaruga",
            "agg": "any",
            "threshold": 1,
            "cmp": ">=",
        }

    # 6. MRÓZ (absolutny + tegi_mroz z ontologii)
    if param == "mroz":
        if _has(v, "brak", "ustąp", "słabn", "bez mroz", "odwilż", "odwilz", "łagodn", "lagodn"):
            return {
                "operator_type": "absolute",
                "variable": "temperature_2m_mean",
                "agg": "mean",
                "threshold": 0.0,
                "cmp": ">",
            }
        if _has(v, "siln", "ostr", "tęg", "wielk", "najostrzejsz", "surow", "siarczyst"):
            if is_short:
                return {
                    "operator_type": "absolute",
                    "ontology_key": "tegi_mroz",
                    "variable": "flag_tegi_mroz",
                    "agg": "any",
                    "threshold": 1,
                    "cmp": ">=",
                }
            return {
                "operator_type": "quantile_wmo",
                "variable": "temperature_2m_mean",
                "agg": "mean",
                "quantile": "p25",
                "cmp": "<=",
            }
        return {
            "operator_type": "absolute",
            "variable": "temperature_2m_mean",
            "agg": "mean",
            "threshold": 0.0,
            "cmp": "<=" if is_short else "<",
        }

    # 7. PRZYMROZEK (METEO_ONTOLOGY: przymrozek)
    if param == "przymrozek":
        if _has(v, "brak", "ustąp", "ustap", "bez przymrozk"):
            return {
                "operator_type": "absolute",
                "ontology_key": "przymrozek",
                "variable": "temperature_2m_min",
                "agg": "min",
                "threshold": 0.0,
                "cmp": ">",
            }
        return {
            "operator_type": "absolute",
            "ontology_key": "przymrozek",
            "variable": "flag_przymrozek",
            "agg": "any",
            "threshold": 1,
            "cmp": ">=",
        }

    # 8. ODWILŻ
    if param == "odwilz":
        if _has(v, "brak") and not _has(v, "brak mroz"):
            return {
                "operator_type": "absolute",
                "variable": "temperature_2m_mean",
                "agg": "mean",
                "threshold": 0.0,
                "cmp": "<=",
            }
        return {
            "operator_type": "absolute",
            "variable": "temperature_2m_mean",
            "agg": "mean",
            "threshold": 0.0,
            "cmp": ">",
        }

    # 9. TEMPERATURA (relatywna/kwantylowa WMO 1961–1990)
    if param == "temperatura":
        if _has(v, "dodatni", "rozmarz", "ustępow", "ustąp", "ustap"):
            return {
                "operator_type": "absolute",
                "variable": "temperature_2m_mean",
                "agg": "mean",
                "threshold": 0.0,
                "cmp": ">",
            }
        if _has(v, "wzrost", "ociepl"):
            return {
                "operator_type": "absolute",
                "variable": "temperature_2m_mean",
                "agg": "delta_gt_0",
                "threshold": 0.0,
                "cmp": ">",
            }
        if _has(v, "spadek"):
            return {
                "operator_type": "absolute",
                "variable": "temperature_2m_mean",
                "agg": "delta_lt_0",
                "threshold": 0.0,
                "cmp": "<",
            }
        if _has(v, "chłod", "chlod", "zimn", "mroź", "mroz", "ostr", "poniżej", "ponizej", "późn", "pozn", "długa zima"):
            return {
                "operator_type": "quantile_wmo",
                "variable": "temperature_2m_mean",
                "agg": "mean",
                "quantile": "p25",
                "cmp": "<",
            }
        if _has(v, "ciepł", "ciepl", "gorąc", "gorac", "upal", "łagodn", "lagodn", "wczesn", "powyżej", "powyzej"):
            q = "p75" if _has(v, "wyjątkow", "upal", "gorąc", "gorac", "bardzo", "ciepł", "ciepl") else "p50"
            return {
                "operator_type": "quantile_wmo",
                "variable": "temperature_2m_mean",
                "agg": "mean",
                "quantile": q,
                "cmp": ">",
            }
        return {
            "operator_type": "quantile_wmo",
            "variable": "temperature_2m_mean",
            "agg": "mean",
            "quantile": "p50",
            "cmp": ">",
        }

    # 10. OPADY DESZCZU / OPADY OGÓLNE (z posucha w METEO_ONTOLOGY)
    if param in ("opady_deszcz", "opady_ogolne"):
        var = "rain_sum" if param == "opady_deszcz" else "precipitation_sum"
        if _has(v, "susz", "posuch", "niedobór", "niedobor") and not is_short:
            return {
                "operator_type": "absolute",
                "ontology_key": "posucha",
                "variable": "flag_posucha",
                "agg": "any",
                "threshold": 1,
                "cmp": ">=",
            }
        if _has(v, "brak", "such", "bez deszcz", "bezdeszcz", "bez opad", "nisk", "poniżej", "ponizej", "ustan", "pogodn", "rozpogodz"):
            if is_short:
                return {
                    "operator_type": "absolute",
                    "variable": "precipitation_sum",
                    "agg": "sum",
                    "threshold": 1.0,
                    "cmp": "<=",
                }
            return {
                "operator_type": "quantile_wmo",
                "variable": "precipitation_sum",
                "agg": "sum",
                "quantile": "p25",
                "cmp": "<",
            }
        if is_short:
            thr = 5.0 if _has(v, "ulew", "obfit", "intensyw", "siln") else 1.0
            return {
                "operator_type": "absolute",
                "variable": var,
                "agg": "sum",
                "threshold": thr,
                "cmp": ">",
            }
        return {
            "operator_type": "quantile_wmo",
            "variable": "precipitation_sum",
            "agg": "sum",
            "quantile": "p75",
            "cmp": ">",
        }

    # 11. OPADY ŚNIEGU / POKRYWA ŚNIEŻNA
    if param == "opady_snieg":
        if _has(v, "brak", "bez śnieg", "bez snieg", "mało"):
            return {"operator_type": "absolute", "variable": "snowfall_sum", "agg": "sum", "threshold": 0.5, "cmp": "<"}
        if is_short or _has(v, "możliw", "mozliw", "późn", "pozn", "incydental", "wystąp"):
            return {"operator_type": "absolute", "variable": "snowfall_sum", "agg": "sum", "threshold": 0.5, "cmp": ">="}
        return {"operator_type": "absolute", "variable": "snowfall_sum", "agg": "sum", "threshold": 10.0, "cmp": ">="}

    if param == "pokrywa_sniezna":
        if _has(v, "brak", "zanik", "topnien", "odsłan", "bez śnieg"):
            return {"operator_type": "absolute", "variable": "snow_depth_max", "agg": "last", "threshold": 0.01, "cmp": "<"}
        return {"operator_type": "absolute", "variable": "snow_depth_max", "agg": "max", "threshold": 0.02, "cmp": ">="}

    # 12. NASŁONECZNIENIE / ZACHMURZENIE (METEO_ONTOLOGY: pogodnie / pochmurno)
    if param == "naslonecznienie":
        if _has(v, "brak", "pochmur", "bez słoń"):
            return {
                "operator_type": "quantile_wmo",
                "ontology_key": "pochmurno",
                "variable": "flag_pochmurno",
                "agg": "frac",
                "threshold": 0.35 if not is_short else 0.25,
                "cmp": ">=",
            }
        return {
            "operator_type": "quantile_wmo",
            "ontology_key": "pogodnie",
            "variable": "flag_pogodnie",
            "agg": "frac",
            "threshold": 0.35 if not is_short else 0.25,
            "cmp": ">=",
        }

    if param == "zachmurzenie":
        if _has(v, "bezchmur", "jasn", "słonecz", "slonecz", "rozpogodz", "pogodn", "małe"):
            return {
                "operator_type": "quantile_wmo",
                "ontology_key": "pogodnie",
                "variable": "flag_pogodnie",
                "agg": "frac",
                "threshold": 0.35 if not is_short else 0.25,
                "cmp": ">=",
            }
        return {
            "operator_type": "quantile_wmo",
            "ontology_key": "pochmurno",
            "variable": "flag_pochmurno",
            "agg": "frac",
            "threshold": 0.35 if not is_short else 0.25,
            "cmp": ">=",
        }

    # 13. BURZA / MGŁA / ROSA / WILGOTNOŚĆ
    if param == "burza":
        return {"operator_type": "absolute", "variable": "is_storm", "agg": "sum", "threshold": 0 if _has(v, "brak", "bez burz") else 1, "cmp": "==" if _has(v, "brak", "bez burz") else ">="}
    if param == "mgla":
        var = "is_dew" if _has(v, "rosa") else "is_fog"
        return {"operator_type": "absolute", "variable": var, "agg": "sum", "threshold": 0 if _has(v, "brak") else 1, "cmp": "==" if _has(v, "brak") else ">="}
    if param == "rosa":
        return {"operator_type": "absolute", "variable": "is_dew", "agg": "sum", "threshold": 0 if _has(v, "brak") else 1, "cmp": "==" if _has(v, "brak") else ">="}
    if param == "wilgotnosc":
        return {"operator_type": "absolute", "variable": "relative_humidity_2m_mean", "agg": "mean", "threshold": 80.0, "cmp": ">="}

    # 14. POGODA OGÓLNA
    if _has(v, "deszcz", "mokr", "niepogod"):
        if is_short:
            return {"operator_type": "absolute", "variable": "precipitation_sum", "agg": "sum", "threshold": 1.0, "cmp": ">"}
        return {"operator_type": "quantile_wmo", "variable": "precipitation_sum", "agg": "sum", "quantile": "p75", "cmp": ">"}
    if _has(v, "mróz", "mroz", "zimn", "chłod", "chlod", "ostr"):
        if is_short:
            return {"operator_type": "absolute", "variable": "temperature_2m_mean", "agg": "mean", "threshold": 0.0, "cmp": "<="}
        return {"operator_type": "quantile_wmo", "variable": "temperature_2m_mean", "agg": "mean", "quantile": "p25", "cmp": "<"}
    if _has(v, "pogodn", "słonecz", "slonecz", "such", "bezdeszcz", "ładn", "ciepł", "piękn"):
        return {
            "operator_type": "quantile_wmo",
            "ontology_key": "pogodnie",
            "variable": "flag_pogodnie",
            "agg": "frac",
            "threshold": 0.30,
            "cmp": ">=",
        }

    return {"operator_type": "quantile_wmo", "variable": "temperature_2m_mean", "agg": "mean", "quantile": "p50", "cmp": ">"}


def is_single_day_window(w_start: Optional[str], w_end: Optional[str]) -> bool:
    return bool(w_start and w_end and w_start == w_end)


def build_rules() -> dict:
    with PROVERBS_PATH.open("r", encoding="utf-8") as f:
        raw = json.load(f)

    operational = []
    rejected = []

    for item in raw:
        pid = item["id"]
        if not item.get("weryfikowalne_statystycznie", False):
            rejected.append({
                "id": pid,
                "tekst": item["tekst"],
                "typ": item.get("typ"),
                "powod": "nieoperacyjne_w_bazie (weryfikowalne_statystycznie=false)",
            })
            continue

        w = item["warunek"]
        p = item["prognoza"]
        w_start = w.get("data_start")
        w_end = w.get("data_koniec")
        w_param = w["parametr"]
        w_val = w.get("wartosc") or ""
        p_param = p["parametr"]
        p_val = p.get("wartosc") or ""
        okres_dni = p.get("okres_dni")

        single_day = is_single_day_window(w_start, w_end)
        is_short_w = single_day or (w_start is None) or (
            w_start and w_end and w_start[:2] == w_end[:2] and abs(int(w_end[3:]) - int(w_start[3:])) <= 5
        )
        is_short_p = isinstance(okres_dni, int) and okres_dni <= 5

        combined = f"{w_val} {p_val} {item['tekst']}"
        if w_start is None or w_end is None:
            rule_mode = "krotkoterminowa"
        elif TWOSIDED_RE.search(f"{w_val} {p_val}"):
            rule_mode = "dwustronna"
        elif REVERSAL_RE.search(combined) and not _has(w_val, "odwilż w", "mróz w dniu"):
            rule_mode = "korelacja_odwrotna"
        elif SIMILARITY_RE.search(f"{w_val} {p_val}") and w_param in ("pogoda_ogolna", "temperatura", "opady_deszcz", "mgla", "naslonecznienie"):
            rule_mode = "korelacja_zgodnosci"
        elif UNCONDITIONAL_RE.search(w_val):
            rule_mode = "kalendarzowa_bezwarunkowa"
        else:
            rule_mode = "warunkowa"

        cond_spec = parse_clause(w_param, w_val, item["tekst"], is_short=is_short_w, is_condition=True, allow_adjacent_wind=True)
        prog_spec = parse_clause(p_param, p_val, item["tekst"], is_short=is_short_p, is_condition=False, allow_adjacent_wind=True)

        flex_window_days = 3 if (single_day and rule_mode in ("warunkowa", "korelacja_zgodnosci", "dwustronna", "korelacja_odwrotna")) else 0
        is_julian = bool(JULIAN_RE.search(item.get("uwagi") or "")) and (w_start is not None)

        operational.append({
            "id": pid,
            "tekst": item["tekst"],
            "typ": item["typ"],
            "rule_mode": rule_mode,
            "data_start": w_start,
            "data_koniec": w_end,
            "flex_window_days": flex_window_days,
            "okres_dni": okres_dni,
            "kalendarz_julianski": is_julian,
            "warunek_param": w_param,
            "warunek_opis": w_val,
            "warunek_op": cond_spec,
            "prognoza_param": p_param,
            "prognoza_opis": p_val,
            "prognoza_op": prog_spec,
            "uwagi": item.get("uwagi", ""),
        })

    op_w = Counter(r["warunek_op"]["operator_type"] for r in operational)
    op_p = Counter(r["prognoza_op"]["operator_type"] for r in operational)
    ont_w = Counter(r["warunek_op"].get("ontology_key") for r in operational if r["warunek_op"].get("ontology_key"))
    ont_p = Counter(r["prognoza_op"].get("ontology_key") for r in operational if r["prognoza_op"].get("ontology_key"))
    modes = Counter(r["rule_mode"] for r in operational)

    payload = {
        "meta": {
            "total_raw": len(raw),
            "operational_count": len(operational),
            "rejected_count": len(rejected),
            "rule_modes": dict(modes),
            "warunek_operators": dict(op_w),
            "prognoza_operators": dict(op_p),
            "ontology_usage_warunek": dict(ont_w),
            "ontology_usage_prognoza": dict(ont_p),
            "flex_window_days_default": 3,
            "wmo_reference_period": "1961-1990",
        },
        "operational_rules": operational,
        "rejected_rules": rejected,
    }

    with OUT_JSON.open("w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    export_ontology_table(OUT_ONTOLOGY_MD)

    print(f"Sparsowano {len(raw)} przysłów -> operacyjnych: {len(operational)}, odrzuconych: {len(rejected)}")
    print("  Tryby reguł:", dict(modes))
    print("  Operatory warunku:", dict(op_w))
    print("  Operatory prognozy:", dict(op_p))
    print("  Użycie METEO_ONTOLOGY (warunek):", dict(ont_w))
    print("  Użycie METEO_ONTOLOGY (prognoza):", dict(ont_p))
    print(f"Zapisano: {OUT_JSON} oraz {OUT_ONTOLOGY_MD}")
    return payload


if __name__ == "__main__":
    build_rules()
    sys.exit(0)
