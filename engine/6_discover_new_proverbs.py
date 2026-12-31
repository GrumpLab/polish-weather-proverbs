#!/usr/bin/env python3
"""
Etap 6: Odkrywanie „nowych przysłów pogodowych” (1993–2025 vs 1960–1992).

Systematycznie przeszukuje dane dzienne 6 miast Polski (Open-Meteo / ERA5, 1960–2025)
oraz normy klimatyczne WMO (1961–1990) w trzech rodzinach hipotez:
  A) Reguły krótkoterminowe (kierunek wiatru z 8 sektorów, skoki temperatury ΔT,
     opad, shortwave_radiation_sum, 10 flag METEO_ONTOLOGY -> pogoda w +1..+7 dni,
     stratyfikowane po porach roku i całym roku, z kontrolą sezonowości),
  B) Reguły miesięczne i sezonowe (anomalie Tmean, opadu, promieniowania krótkofalowego
     oraz dominującego sektora wiatru w miesiącu M -> M+1, M+2 lub pora roku;
     plus kontrolna analiza korelacji Spearmana po usunięciu trendu liniowego),
  C) Współczesne „daty przełomowe” (skan wszystkich 365 dni dla reguł typu św. Macieja
     i trwałości reżimu termicznego/opadowego/radiacyjnego + przesunięcia dat progowych
     klimatu: wiosna termiczna, ostatni/pierwszy przymrozek, lato termiczne, majowa
     osobliwość „Zimnych Ogrodników” i jesienne „Babie lato”).

Metodyka statystyczna:
  - Test dokładny Fishera (jednostronny, alternative="greater") obliczany wektorowo
    przez ogon rozkładu hipergeometrycznego (scipy.stats.hypergeom.sf), zweryfikowany
    względem scipy.stats.fisher_exact.
  - Korekta wielokrotnego testowania metodą Benjamini-Hochberga (FDR < 0,05):
    zarówno globalnie (A+B+C), jak i w obrębie każdej rodziny.
  - Porównanie z okresem bazowym 1960–1992 (ta sama definicja reguły) oraz podział
    wewnętrzny 1993–2009 vs 2010–2025 dla weryfikacji stabilności Top 15.

Wyjście:
  - results/nowe_przyslowia_1993_2025.csv
  - results/nowe_przyslowia_1993_2025.md
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
METEO_PARQUET = ROOT / "meteo_6_miast_1960_2025.parquet"
NORMS_PARQUET = ROOT / "data" / "normy_wmo_1961_1990.parquet"
RESULTS_DIR = ROOT / "results"
OUT_CSV = RESULTS_DIR / "nowe_przyslowia_1993_2025.csv"
OUT_MD = RESULTS_DIR / "nowe_przyslowia_1993_2025.md"

P1_START, P1_END = 1960, 1992
P2_START, P2_END = 1993, 2025
P2A_END = 2009  # podokresy stabilności: 1993-2009 vs 2010-2025

WIND_SECTORS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
SECTOR_PL = {
    "N": "północny (N)",
    "NE": "północno-wschodni (NE)",
    "E": "wschodni (E)",
    "SE": "południowo-wschodni (SE)",
    "S": "południowy (S)",
    "SW": "południowo-zachodni (SW)",
    "W": "zachodni (W)",
    "NW": "północno-zachodni (NW)",
}
SEASON_MAP = {
    12: "DJF", 1: "DJF", 2: "DJF",
    3: "MAM", 4: "MAM", 5: "MAM",
    6: "JJA", 7: "JJA", 8: "JJA",
    9: "SON", 10: "SON", 11: "SON",
}
SEASON_PL = {
    "ALL": "cały rok",
    "DJF": "zima (DJF)",
    "MAM": "wiosna (MAM)",
    "JJA": "lato (JJA)",
    "SON": "jesień (SON)",
}
MONTH_PL = {
    1: "styczeń", 2: "luty", 3: "marzec", 4: "kwiecień",
    5: "maj", 6: "czerwiec", 7: "lipiec", 8: "sierpień",
    9: "wrzesień", 10: "październik", 11: "listopad", 12: "grudzień",
}
MONTH_LOC_PL = {
    1: "styczniu", 2: "lutym", 3: "marcu", 4: "kwietniu",
    5: "maju", 6: "czerwcu", 7: "lipcu", 8: "sierpniu",
    9: "wrześniu", 10: "październiku", 11: "listopadzie", 12: "grudniu",
}
ONTOLOGY_FLAGS = [
    "flag_pogoda_w_kratke",
    "flag_szadz",
    "flag_plucha_szaruga",
    "flag_wichura",
    "flag_zawierucha",
    "flag_przymrozek",
    "flag_tegi_mroz",
    "flag_posucha",
    "flag_pogodnie",
    "flag_pochmurno",
]

# Ręcznie dopracowane formuły nowoczesnych przysłów dla najsilniejszych odkrytych reguł.
# Używane w raporcie i CSV (każdy wpis odpowiada faktycznie zweryfikowanej regule z danych).
PROVERB_FORMULAS: Dict[str, Tuple[str, str]] = {
    "A|MAM|flag_zawierucha|przymrozek_3d": (
        "Gdy wiosną zawierucha dmucha, przez trzy dni przymrozek po niej czuwa.",
        "Po wiosennej zamieci śnieżnej z porywami ≥50 km/h spływ arktycznego powietrza i rozpogodzenie w wyżu uruchamiają silną radiację nocną.",
    ),
    "A|MAM|flag_zawierucha|przymrozek_7d": (
        "Kto wiosną zawieruchę zobaczy, tego w tygodniu przymrozek jeszcze zahaczy.",
        "Wiosenna zawierucha sygnalizuje adwekcję zimnej masy arktycznej, której przymrozkowe echo utrzymuje się w ciągu 7 kolejnych dób.",
    ),
    "A|DJF|wind=NE|cold_p2_1d": (
        "Gdy zimą wiatr z północnego wschodu ciągnie, chłodna anomalia wnet Polskę zagarnie.",
        "Napływ kontynentalnego powietrza polarnego lub arktycznego z sektora NE blokuje cyrkulację strefową i utrzymuje ujemną anomalię temperatury.",
    ),
    "A|DJF|wind=NE|cold_p2_3d": (
        "Zimowy wiatr z NE mróz trzyma, przez trzy dni odwilży z niego nie ma.",
        "Cyrkulacja wschodnia/północno-wschodnia w zimie wykazuje wysoką bezwładność baryczną (wyż rosyjsko-skandynawski), chłodząc przez 3 doby.",
    ),
    "A|DJF|wind=E|cold_p2_3d": (
        "Gdy zimą ze wschodu dmie, przez trzy doby chłód nie drgnie.",
        "Klasyczna adwekcja kontynentalna z sektora E w ocieplonym klimacie 1993–2025 wręcz zyskała na kontraście wobec łagodnych mas atlantyckich.",
    ),
    "A|DJF|wind=E|cold_p2_1d": (
        "Zimowy wschodni wiatr — dla ciepłej zimy pewny kat.",
        "Współczesne zimy są zdominowane przez adwekcję zachodnią; każdy dzień z wiatrem E silnie wyróżnia epizody mroźne.",
    ),
    "A|DJF|flag_plucha_szaruga|warm_p2_1d": (
        "Gdy zimą plucha i szaruga rządzi, mróz następnego dnia błądzi.",
        "Trzydniowa deszczowa szaruga z niskim promieniowaniem to podpis aktywnej cyrkulacji zachodniej (NAO+), która tłumi mrozy.",
    ),
    "A|JJA|flag_wichura|cold_p2_1d": (
        "Letnia wichura upał przerywa — nazajutrz w kraju znacznie chłodniej bywa.",
        "Silne letnie porywy (≥60 km/h) towarzyszą przejściu chłodnego frontu atlantyckiego, przynosząc gwałtowny spadek anomalii temperatury.",
    ),
    "A|JJA|wind=SE|warm_p2_1d": (
        "Gdy latem z południowego wschodu powieje, upał się nazajutrz rozleje.",
        "Sektor SE w lecie transportuje nagrzane powietrze zwrotnikowe lub kontynentalne znad Bałkanów i Ukrainy — efekt odwrotny niż zimą.",
    ),
    "A|JJA|wind=E|warm_p2_3d": (
        "Ze wschodu latem wiatr zawiewa — trzy dni ciepła się spodziewaj.",
        "Odwrócenie sezonowe: ten sam sektor E, który zimą przynosi mróz, latem wiąże się z blokadą wyżową i kilkudniowym skwarem.",
    ),
    "A|DJF|dT3<=-6C|cold_p2_1d": (
        "Gdy w trzy zimowe dni sześć stopni ucieknie, chłód nazajutrz jeszcze nie zmięknie.",
        "Silny 3-dobowy spadek temperatury oznacza wtargnięcie świeżej zimnej masy powietrza o wysokiej trwałości w horyzoncie 24–72 h.",
    ),
    "A|DJF|dT3<=-6C|cold_p2_3d": (
        "Trzydniowy zimowy spadek o sześć stopni – na trzy kolejne doby chłód już się przyczepi.",
        "Głęboka ujemna adwekcja w zimie rzadko ustępuje w ciągu doby; po dużym spadku ΔT3d ujemna anomalia utrzymuje się średnio 3 dni.",
    ),
    "A|JJA|dT3>=+6C|warm_p2_1d": (
        "Gdy latem w trzy dni sześć stopni przybędzie, nazajutrz upał jeszcze nie odejdzie.",
        "Szybki trzydniowy skok temperatury latem sygnalizuje rozbudowę grzbietu wyżowego i fale gorąca o silnej inercji.",
    ),
    "A|MAM|dT3<=-6C|cold_p2_1d": (
        "Gdy wiosną w trzy dni sześć stopni spadnie, jutrzejszy chłód jeszcze nie przeminie.",
        "Gwałtowne wiosenne ochłodzenia frontalne utrzymują ujemną anomalię termiczną kolejnego dnia w całej Polsce.",
    ),
    "A|MAM|wind=SE|warm_p2_1d": (
        "Wiosną wiatr z południowego wschodu — szybka droga do ciepłego obchodu.",
        "Napływ mas kontynentalno-zwrotnikowych z SE wiosną napędza ponadnormatywne ocieplenia w całym kraju.",
    ),
    "A|JJA|sw<P10_wmo|cold_p2_1d": (
        "Gdy latem niebo ciemne i słońca brakuje, nazajutrz chłód się w kraju rozgościć próbuje.",
        "Skrajnie niskie promieniowanie krótkofalowe latem (Rsw < P10 WMO) oznacza zwartą pokrywę chmur frontalnych i brak nagrzewania powierzchni, utrzymując chłodną anomalię kolejnego dnia (efekt silniejszy o +3,7 pp niż w latach 1960–1992).",
    ),
    "A|JJA|sw>P90_wmo|warm_p2_1d": (
        "Gdy latem słońce ponad normę praży, nazajutrz też gorący dzień się przydarzy.",
        "Skrajnie wysokie promieniowanie krótkofalowe latem (Rsw > P90 WMO) świadczy o silnej blokadzie wyżowej z bezchmurnym niebem i wysokim dopływem energii, która podtrzymuje dodatnią anomalię termiczną kolejnej doby (6/6 miast FDR < 0,05).",
    ),
    "A|MAM|sw>P90_wmo|dry_le05mm_1d": (
        "Gdy wiosną słońce ponad miarę grzeje, i jutro deszcz z nieba nie poleje.",
        "Wiosenne dni z promieniowaniem krótkofalowym powyżej P90 WMO wskazują na silną blokadę wyżową, która skutecznie tłumi opady w kolejnej dobie (6/6 miast FDR < 0,05).",
    ),
    "A|SON|wind=NW|cold_p2_1d": (
        "Jesienny wiatr z północnego zachodu szybko dodaje jesieni chłodu.",
        "Adwekcja polarno-morska znad północnego Atlantyku jesienią przynosi ochłodzenie, zachmurzenie i przelotne opady.",
    ),
    "A|SON|dT3<=-6C|cold_p2_1d": (
        "Jesienny skok w dół o sześć stopni – jutro jeszcze w kurtce pobędziesz.",
        "Silny trzydniowy spadek temperatury jesienią zapowiada utrzymanie chłodnego reżimu po przejściu frontu.",
    ),
    "A|SON|flag_przymrozek|cold_p2_1d": (
        "Gdy jesienią przymrozek zetnie rano trawę, chłodny dzień zostanie jeszcze na zabawę.",
        "Jesienny przymrozek oznacza adwekcję chłodnej masy i nocne wypromieniowanie, które utrzymują ujemną anomalię temperatury.",
    ),
    "A|DJF|flag_szadz|fog_3d": (
        "Gdy zimą szadź gałęzie bieli, w trzy dni mgła się znów ośmieli.",
        "Szadź powstaje w płytkiej, wilgotnej warstwie inwersyjnej przy słabym wietrze — w zimowym wyżu sprzyja to nawrotom mgieł (nawet w samej DJF).",
    ),
    "A|DJF|flag_szadz|cold_p2_1d": (
        "Gdzie zimą szadź na drzewach siada, nazajutrz chłód się nie poddaje.",
        "Zimowa inwersja radiacyjna z szadzią stabilizuje przyziemną warstwę chłodnego powietrza pod wyżem.",
    ),
    "A|DJF|wind=E|dry_le05mm_3d": (
        "Gdy zimą wiatr ze wschodu wieje, przez trzy dni niebo nie poleje.",
        "Suche powietrze kontynentalne z sektora E ogranicza wilgotność i tłumi opady przez kolejne 3 doby.",
    ),
    "A|ALL|flag_posucha|pogodnie_1d": (
        "Susza dwutygodniowa sama się podsyca — jutro też raczej bezchmurna okolica.",
        "Dodatnie sprzężenie zwrotne gleba–atmosfera: wysuszona powierzchnia ogranicza parowanie i konwekcję chmurową.",
    ),
    "A|JJA|flag_posucha|pogodnie_1d": (
        "Gdy w lecie dwa tygodnie bez deszczu miną, słoneczne dni same się jeszcze rozwiną.",
        "W sezonie letnim blokada antycyklonalna i deficyt wilgoci glebowej utrzymują wysokie promieniowanie krótkofalowe.",
    ),
    "A|ALL|wind=S|warm_p2_1d": (
        "Wiatr z południa w każdej porze ciepłą aurę na jutro niesie.",
        "Uniwersalna całoroczna reguła adwekcyjna: napływ mas z południa podnosi anomalię temperatury względem normy dnia.",
    ),
    "C|02-12|persist_T_hi->21dT_hi": (
        "Nowy Maciej dwunastego: jak w lutym dwunastego ciepło, trzy tygodnie przedwiośnie się wlekło.",
        "Przesunięcie punktu przełomowego z tradycyjnego 24.02 (św. Macieja) o 12 dni wcześniej, na 12.02 (ok. św. Scholastyki / Benedykta): najsilniejsza w roku blokada reżimu termicznego na kolejne 21 dni.",
    ),
    "C|02-12|persist_T_lo->21dT_lo": (
        "Dwunasty lutego zimą straszy — trzy tygodnie chłód jeszcze nie zgaszy.",
        "Lustrzane potwierdzenie nowego punktu zwrotnego z 12.02: chłód poniżej mediany dnia przekłada się na chłodne kolejne 3 tygodnie (6/6 miast FDR < 0,05).",
    ),
    "C|02-07|maciej_T<=0->21dT<0": (
        "Jeśli siódmego lutego mróz trzyma, do końca miesiąca nie odpuści zima.",
        "Wczesnolutowy odpowiednik absolutnego warunku św. Macieja (Tmean ≤ 0°C → średnia +21 dni < 0°C): w latach 1993–2025 daje 78,7% skuteczności (+25,7 pp ponad bazę 53,0%, 5/6 miast FDR < 0,05; +7,3 pp wyższy Lift niż w 1960–1992).",
    ),
    "C|02-22|maciej_T<=0->21dT<0": (
        "Jeśli dwudziestego drugiego lutego mróz trzyma, w marcu jeszcze wróci zima.",
        "Przesunięty o 2 dni wariant absolutnego progu św. Macieja (Tmean ≤ 0°C → 21d Tmean < 0°C), choć w ocieplonym klimacie znacznie słabszy niż dawniej.",
    ),
    "C|09-18|persist_T_hi->21dT_hi": (
        "Jaki osiemnasty września, takie trzy tygodnie złotej jesieni.",
        "Silny jesienny punkt trwałości reżimu termicznego (ok. św. Stanisława Kostki): wysoka temperatura 18.09 wiąże się z ciepłym przełomem września i października.",
    ),
    "C|09-18|persist_T_lo->21dT_lo": (
        "Gdy osiemnastego września chłód zawita, trzy tygodnie jesień będzie chłodna i ukryta.",
        "Odbicie lustrzane punktu zwrotnego z 18.09: wczesny spadek poniżej mediany dnia utrzymuje chłodniejszy początek jesieni.",
    ),
    "C|06-18|persist_T_hi->21dT_hi": (
        "Gdy osiemnastego czerwca ciepło dopisze, trzy tygodnie lata w tym samym rytmie się wpisze.",
        "Wczesnoletni sygnał ustalania się cyrkulacji nad Europą Środkową w okolicach przesilenia letniego.",
    ),
    "C|12-05|persist_T_hi->21dT_hi": (
        "Jaki piąty grudnia, taki aż po święta reżim zimy.",
        "Okolice św. Mikołaja wyznaczają współczesny punkt trwałości wczesnozimowego reżimu cyrkulacyjnego na kolejne 3 tygodnie (do Bożego Narodzenia).",
    ),
    "C|01-07|persist_T_hi->21dT_hi": (
        "Jak siódmego stycznia ciepło powieje, do końca miesiąca zima nie zaszaleje.",
        "Okolice Trzech Króli działają jako wskaźnik zimowego reżimu NAO+ utrzymującego się przez 3 tygodnie stycznia.",
    ),
}


def benjamini_hochberg(pvalues: np.ndarray) -> np.ndarray:
    """Korekta Benjamini-Hochberga (FDR) obsługująca wartości NaN."""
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


def fisher_p_greater(n_succ: int, n_cond: int, n_prog: int, n_total: int) -> float:
    """Jednostronny dokładny test Fishera (alternative='greater') przez hypergeom.sf."""
    if n_cond <= 0 or n_total <= 0 or n_prog <= 0 or n_succ <= 0:
        return 1.0
    if n_succ > n_cond or n_succ > n_prog:
        return 1.0
    return float(stats.hypergeom.sf(n_succ - 1, n_total, n_prog, n_cond))


def calc_odds_ratio(n_succ: int, n_cond: int, n_prog: int, n_total: int) -> float:
    """Iloraz szans (OR) z korektą Haldane'a (+0.5) przy zerowych licznościach."""
    a = n_succ
    b = n_cond - n_succ
    c = n_prog - n_succ
    d = (n_total - n_cond) - c
    if min(a, b, c, d) == 0:
        a, b, c, d = a + 0.5, b + 0.5, c + 0.5, d + 0.5
    if b <= 0 or c <= 0:
        return np.nan
    return float((a * d) / (b * c))


def doy_to_mmdd(doy: int) -> str:
    """Zamienia DOY (1..365) na napis MM-DD (rok nieprzestępny 2025)."""
    dt = pd.Timestamp("2025-01-01") + pd.Timedelta(days=int(doy) - 1)
    return dt.strftime("%m-%d")


def mmdd_to_pl(mmdd: str) -> str:
    m, d = mmdd.split("-")
    return f"{int(d):02d}.{int(m):02d}"


def detrend_linear(arr: np.ndarray) -> np.ndarray:
    """Usuwa trend liniowy z jednowymiarowego szeregu czasowego."""
    y = np.asarray(arr, dtype=float)
    x = np.arange(len(y), dtype=float)
    slope, intercept = np.polyfit(x, y, 1)
    return y - (slope * x + intercept)


def is_trivial_persistence(cond_name: str, target_name: str) -> bool:
    """Oznacza trywialną autokorelację tej samej zmiennej (dla przejrzystego rankingu Top 15)."""
    c = cond_name.lower()
    t = target_name.lower()
    same_pairs = [
        ("flag_przymrozek", "przymrozek"),
        ("flag_wichura", "wichura"),
        ("flag_pogodnie", "pogodnie"),
        ("flag_pochmurno", "pochmurno"),
        ("sw>p90", "pogodnie"),
        ("sw<p10", "pochmurno"),
        ("sw>p90", "pochmurno"),
        ("rain>5mm", "rain>1mm"),
        ("dry==0mm", "dry_le05mm"),
        ("flag_tegi_mroz", "cold_p2"),
        ("flag_szadz", "cold_p2"),
        ("flag_przymrozek", "cold_p2"),
    ]
    for ck, tk in same_pairs:
        if ck in c and tk in t:
            return True
    return False


def short_term_label_pl(season: str, cond: str, target: str) -> str:
    """Czytelny polski opis reguły krótkoterminowej."""
    cond_map = {
        "dT1<=-4C": "spadek Tmean ≥4°C (1d)",
        "dT1>=+4C": "wzrost Tmean ≥4°C (1d)",
        "dT3<=-6C": "spadek Tmean ≥6°C (3d)",
        "dT3>=+6C": "wzrost Tmean ≥6°C (3d)",
        "rain>5mm": "opad >5 mm",
        "dry==0mm": "brak opadu (0 mm)",
        "sw>P90_wmo": "Rsw > P90 WMO",
        "sw<P10_wmo": "Rsw < P10 WMO",
        "flag_pogoda_w_kratke": "flaga pogoda_w_kratke",
        "flag_szadz": "flaga szadz",
        "flag_plucha_szaruga": "flaga plucha_szaruga",
        "flag_wichura": "flaga wichura",
        "flag_zawierucha": "flaga zawierucha",
        "flag_przymrozek": "flaga przymrozek",
        "flag_tegi_mroz": "flaga tegi_mroz",
        "flag_posucha": "flaga posucha",
        "flag_pogodnie": "flaga pogodnie (Rsw > P75 WMO)",
        "flag_pochmurno": "flaga pochmurno (Rsw < P25 WMO)",
    }
    if cond.startswith("wind="):
        c_pl = f"wiatr {SECTOR_PL[cond[5:]]}"
    else:
        c_pl = cond_map.get(cond, cond)

    parts = target.rsplit("_", 1)
    horizon = parts[1] if len(parts) == 2 and parts[1].endswith("d") else ""
    base_t = parts[0] if horizon else target
    t_map = {
        "rain>1mm": "opad >1 mm",
        "dry_le05mm": "sucho (≤0,5 mm)",
        "warm_p2": "anomalia T > mediana",
        "cold_p2": "anomalia T ≤ mediana",
        "pogodnie": "słonecznie (Rsw > P75 WMO)",
        "pochmurno": "pochmurno (Rsw < P25 WMO)",
        "przymrozek": "przymrozek (Tmin ≤ 0 < Tmax)",
        "fog": "mgła",
        "storm": "burza",
        "wichura": "wichura",
    }
    t_pl = t_map.get(base_t, base_t)
    return f"[{SEASON_PL[season]}] {c_pl} → {t_pl} (+{horizon})"


def eval_binary_pair(
    cond: np.ndarray,
    prog: np.ndarray,
    min_cond: int,
    min_total: int,
) -> Optional[dict]:
    nt = len(cond)
    nc = int(cond.sum())
    if nt < min_total or nc < min_cond:
        return None
    np_ = int(prog.sum())
    ns = int((cond & prog).sum())
    acc = (ns / nc) * 100.0
    base = (np_ / nt) * 100.0
    lift = acc - base
    pval = fisher_p_greater(ns, nc, np_, nt)
    odds = calc_odds_ratio(ns, nc, np_, nt)
    return {
        "N_total": nt,
        "N_warunek": nc,
        "N_sukces": ns,
        "Skutecznosc": acc,
        "Baseline": base,
        "Lift_pp": lift,
        "p_value": pval,
        "OR": odds,
    }


def discover_family_a(city_dfs: Dict[str, pd.DataFrame]) -> pd.DataFrame:
    """
    Rodzina A: reguły krótkoterminowe (kierunek wiatru z 8 sektorów, skoki ΔT,
    opad, shortwave_radiation_sum, 10 flag METEO_ONTOLOGY -> t+1, t+1..t+3, t+1..t+7).
    Testuje cały rok oraz 4 pory roku (DJF, MAM, JJA, SON) z bazowymi medianami
    wyznaczonymi osobno dla każdego (miasto, pora, okres).
    """
    print("  [A] Przeszukiwanie reguł krótkoterminowych (1, 3, 7 dni; ALL + 4 pory roku)...", flush=True)
    rows: List[dict] = []

    for slug, g in city_dfs.items():
        city_name = str(g["city_name"].iloc[0])
        yr = g["year"].to_numpy()
        sea = g["season"].to_numpy()
        tmean = g["temperature_2m_mean"].to_numpy(dtype=float)
        ta = g["tmean_anom_wmo"].to_numpy(dtype=float)
        pr = g["precipitation_sum"].to_numpy(dtype=float)
        sw = g["shortwave_radiation_sum"].to_numpy(dtype=float)
        ws = g["wind_sector"].astype(str).to_numpy()

        dt1 = np.r_[np.nan, np.diff(tmean)]
        dt3 = tmean - np.r_[np.full(3, np.nan), tmean[:-3]]

        conds: Dict[str, np.ndarray] = {f"wind={s}": (ws == s) for s in WIND_SECTORS}
        conds.update({
            "dT1<=-4C": dt1 <= -4.0,
            "dT1>=+4C": dt1 >= 4.0,
            "dT3<=-6C": dt3 <= -6.0,
            "dT3>=+6C": dt3 >= 6.0,
            "rain>5mm": pr > 5.0,
            "dry==0mm": pr == 0.0,
            "sw>P90_wmo": sw > g["shortwave_radiation_sum_p90_wmo"].to_numpy(dtype=float),
            "sw<P10_wmo": sw < g["shortwave_radiation_sum_p10_wmo"].to_numpy(dtype=float),
        })
        for fc in ONTOLOGY_FLAGS:
            conds[fc] = g[fc].to_numpy(dtype=bool)

        # Wstępnie obliczone okna przyszłe t+1..t+k (ściśle bez dnia t!)
        s_pr = pd.Series(pr)
        s_ta = pd.Series(ta)
        s_pog = pd.Series(g["flag_pogodnie"].to_numpy(dtype=float))
        s_poc = pd.Series(g["flag_pochmurno"].to_numpy(dtype=float))
        s_fr = pd.Series(g["flag_przymrozek"].to_numpy(dtype=float))
        s_fg = pd.Series(g["is_fog"].to_numpy(dtype=float))
        s_st = pd.Series(g["is_storm"].to_numpy(dtype=float))
        s_wi = pd.Series(g["flag_wichura"].to_numpy(dtype=float))

        fut: Dict[int, Dict[str, np.ndarray]] = {}
        valid_k: Dict[int, np.ndarray] = {}
        for k in (1, 3, 7):
            pr_sum = s_pr.shift(-1).rolling(k, min_periods=k).sum().shift(-(k - 1)).to_numpy()
            ta_mean = s_ta.shift(-1).rolling(k, min_periods=k).mean().shift(-(k - 1)).to_numpy()
            pog_m = s_pog.shift(-1).rolling(k, min_periods=k).mean().shift(-(k - 1)).to_numpy()
            poc_m = s_poc.shift(-1).rolling(k, min_periods=k).mean().shift(-(k - 1)).to_numpy()
            fr_s = s_fr.shift(-1).rolling(k, min_periods=k).sum().shift(-(k - 1)).to_numpy()
            fg_s = s_fg.shift(-1).rolling(k, min_periods=k).sum().shift(-(k - 1)).to_numpy()
            st_s = s_st.shift(-1).rolling(k, min_periods=k).sum().shift(-(k - 1)).to_numpy()
            wi_s = s_wi.shift(-1).rolling(k, min_periods=k).sum().shift(-(k - 1)).to_numpy()
            thr_rad = 1.0 if k == 1 else 0.5
            valid_k[k] = ~np.isnan(pr_sum) & ~np.isnan(ta_mean)
            fut[k] = {
                "ta_mean": ta_mean,
                f"rain>1mm_{k}d": pr_sum > 1.0,
                f"dry_le05mm_{k}d": pr_sum <= 0.5,
                f"pogodnie_{k}d": pog_m >= thr_rad,
                f"pochmurno_{k}d": poc_m >= thr_rad,
                f"przymrozek_{k}d": fr_s >= 1.0,
                f"fog_{k}d": fg_s >= 1.0,
                f"storm_{k}d": st_s >= 1.0,
                f"wichura_{k}d": wi_s >= 1.0,
            }

        m_p2_base = (yr >= P2_START) & (yr <= P2_END)
        m_p1_base = (yr >= P1_START) & (yr <= P1_END)
        m_p2a_base = (yr >= P2_START) & (yr <= P2A_END)
        m_p2b_base = (yr > P2A_END) & (yr <= P2_END)

        for sn in ("ALL", "DJF", "MAM", "JJA", "SON"):
            smask = np.ones(len(g), dtype=bool) if sn == "ALL" else (sea == sn)
            m_p2_s = m_p2_base & smask
            m_p1_s = m_p1_base & smask
            m_p2a_s = m_p2a_base & smask
            m_p2b_s = m_p2b_base & smask

            med_ta_p2 = float(np.nanmedian(ta[m_p2_s]))
            med_ta_p1 = float(np.nanmedian(ta[m_p1_s]))
            med_ta_p2a = float(np.nanmedian(ta[m_p2a_s]))
            med_ta_p2b = float(np.nanmedian(ta[m_p2b_s]))

            for k in (1, 3, 7):
                vk = valid_k[k]
                v2 = m_p2_s & vk
                v1 = m_p1_s & vk
                v2a = m_p2a_s & vk
                v2b = m_p2b_s & vk
                ta_m = fut[k]["ta_mean"]

                targets_p2 = {
                    f"warm_p2_{k}d": ta_m > med_ta_p2,
                    f"cold_p2_{k}d": ta_m <= med_ta_p2,
                }
                targets_p1 = {
                    f"warm_p2_{k}d": ta_m > med_ta_p1,
                    f"cold_p2_{k}d": ta_m <= med_ta_p1,
                }
                targets_p2a = {
                    f"warm_p2_{k}d": ta_m > med_ta_p2a,
                    f"cold_p2_{k}d": ta_m <= med_ta_p2a,
                }
                targets_p2b = {
                    f"warm_p2_{k}d": ta_m > med_ta_p2b,
                    f"cold_p2_{k}d": ta_m <= med_ta_p2b,
                }
                for tn, tarr in fut[k].items():
                    if tn == "ta_mean":
                        continue
                    targets_p2[tn] = tarr
                    targets_p1[tn] = tarr
                    targets_p2a[tn] = tarr
                    targets_p2b[tn] = tarr

                for cn, carr in conds.items():
                    c2 = carr[v2]
                    if int(c2.sum()) < 40:
                        continue
                    c1 = carr[v1]
                    c2a = carr[v2a]
                    c2b = carr[v2b]
                    for tn in targets_p2:
                        r2 = eval_binary_pair(c2, targets_p2[tn][v2], min_cond=40, min_total=500)
                        if r2 is None:
                            continue
                        r1 = eval_binary_pair(c1, targets_p1[tn][v1], min_cond=20, min_total=300)
                        r2a = eval_binary_pair(c2a, targets_p2a[tn][v2a], min_cond=10, min_total=200)
                        r2b = eval_binary_pair(c2b, targets_p2b[tn][v2b], min_cond=10, min_total=200)

                        rule_id = f"A|{sn}|{cn}|{tn}"
                        rows.append({
                            "family": "A_krotkoterminowa",
                            "rule_id": rule_id,
                            "opis_pl": short_term_label_pl(sn, cn, tn),
                            "season_or_window": sn,
                            "horizon_days": k,
                            "warunek": cn,
                            "prognoza": tn,
                            "is_cross_var": not is_trivial_persistence(cn, tn),
                            "jednostka_N": "dni",
                            "city_slug": slug,
                            "miasto": city_name,
                            "N_total_1993_2025": r2["N_total"],
                            "N_warunek_1993_2025": r2["N_warunek"],
                            "N_sukces_1993_2025": r2["N_sukces"],
                            "Skutecznosc_1993_2025": r2["Skutecznosc"],
                            "Baseline_1993_2025": r2["Baseline"],
                            "Lift_1993_2025_pp": r2["Lift_pp"],
                            "OR_1993_2025": r2["OR"],
                            "p_value_1993_2025": r2["p_value"],
                            "N_warunek_1960_1992": r1["N_warunek"] if r1 else 0,
                            "Skutecznosc_1960_1992": r1["Skutecznosc"] if r1 else np.nan,
                            "Baseline_1960_1992": r1["Baseline"] if r1 else np.nan,
                            "Lift_1960_1992_pp": r1["Lift_pp"] if r1 else np.nan,
                            "p_value_1960_1992": r1["p_value"] if r1 else np.nan,
                            "Lift_1993_2009_pp": r2a["Lift_pp"] if r2a else np.nan,
                            "Lift_2010_2025_pp": r2b["Lift_pp"] if r2b else np.nan,
                        })

    out = pd.DataFrame(rows)
    print(f"      -> {len(out):,} testów (reguła × miasto) w rodzinie A.", flush=True)
    return out


def discover_family_b(
    df_all: pd.DataFrame,
    norms: pd.DataFrame,
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Rodzina B: reguły miesięczne i sezonowe (M -> M+1, M+2 oraz M -> pora roku).
    Normy miesięczne liczone bezpośrednio z data/normy_wmo_1961_1990.parquet.
    Zwraca: (tabela testów Fishera, tabela kontrolnych korelacji Spearmana po detrendowaniu).
    """
    print("  [B] Przeszukiwanie reguł miesięcznych i sezonowych (M -> M+1, M+2, pora roku)...", flush=True)
    m_agg = (
        df_all.groupby(["city_slug", "city_name", "year", "month"], observed=True)
        .agg(
            tmean=("temperature_2m_mean", "mean"),
            precip=("precipitation_sum", "sum"),
            sw=("shortwave_radiation_sum", "mean"),
            dom_sec=("wind_sector", lambda s: s.value_counts().index[0]),
        )
        .reset_index()
    )

    # Jawne wykorzystanie data/normy_wmo_1961_1990.parquet do norm miesięcznych
    doy_month = df_all[df_all["year"] == 1965][["doy", "month"]].drop_duplicates()
    n_m = (
        norms.merge(doy_month, on="doy")
        .groupby(["city_slug", "month"], observed=True)
        .agg(
            tmean_wmo=("temperature_2m_mean_mean_wmo", "mean"),
            precip_wmo=("precipitation_sum_mean_wmo", "sum"),
            sw_wmo=("shortwave_radiation_sum_mean_wmo", "mean"),
        )
        .reset_index()
    )
    m_agg = m_agg.merge(n_m, on=["city_slug", "month"], how="left")
    m_agg["t_anom"] = m_agg["tmean"] - m_agg["tmean_wmo"]
    m_agg["p_anom"] = m_agg["precip"] - m_agg["precip_wmo"]
    m_agg["sw_anom"] = m_agg["sw"] - m_agg["sw_wmo"]
    m_agg["period"] = np.where(m_agg["year"] <= P1_END, "P1", "P2")

    # Progi relatywne wewnątrz okresu (eliminują sztuczne zawyżenie z samego ocieplenia/pojaśnienia)
    for v in ("t_anom", "p_anom", "sw_anom"):
        grp = m_agg.groupby(["city_slug", "month", "period"], observed=True)[v]
        med = grp.transform("median")
        q67 = grp.transform(lambda s: s.quantile(2 / 3))
        q33 = grp.transform(lambda s: s.quantile(1 / 3))
        m_agg[f"{v}_hi"] = m_agg[v] > med
        m_agg[f"{v}_lo"] = m_agg[v] <= med
        m_agg[f"{v}_top3"] = m_agg[v] >= q67
        m_agg[f"{v}_bot3"] = m_agg[v] <= q33

    # Tabela sezonowa (DJF przypisany do roku stycznia/lutego)
    m_agg["season"] = m_agg["month"].map(SEASON_MAP)
    m_agg["s_year"] = np.where(m_agg["month"] == 12, m_agg["year"] + 1, m_agg["year"])
    s_agg = (
        m_agg.groupby(["city_slug", "city_name", "period", "s_year", "season"], observed=True)
        .agg(
            t_anom=("t_anom", "mean"),
            p_anom=("p_anom", "sum"),
            sw_anom=("sw_anom", "mean"),
            n_months=("month", "nunique"),
        )
        .reset_index()
    )
    s_agg = s_agg[s_agg["n_months"] == 3].copy()
    for v in ("t_anom", "p_anom", "sw_anom"):
        med = s_agg.groupby(["city_slug", "period", "season"], observed=True)[v].transform("median")
        s_agg[f"{v}_hi"] = s_agg[v] > med
        s_agg[f"{v}_lo"] = s_agg[v] <= med

    cities = sorted(df_all["city_slug"].astype(str).unique())
    city_names = dict(zip(df_all["city_slug"].astype(str), df_all["city_name"].astype(str)))

    idx_p2 = {(str(c), int(m)): g.set_index("year") for (c, m), g in m_agg[m_agg["period"] == "P2"].groupby(["city_slug", "month"], observed=True)}
    idx_p1 = {(str(c), int(m)): g.set_index("year") for (c, m), g in m_agg[m_agg["period"] == "P1"].groupby(["city_slug", "month"], observed=True)}
    sidx_p2 = {(str(c), str(sn)): g.set_index("s_year") for (c, sn), g in s_agg[s_agg["period"] == "P2"].groupby(["city_slug", "season"], observed=True)}
    sidx_p1 = {(str(c), str(sn)): g.set_index("s_year") for (c, sn), g in s_agg[s_agg["period"] == "P1"].groupby(["city_slug", "season"], observed=True)}

    src_cols = [
        ("t_anom_hi", "T_anom>med"), ("t_anom_lo", "T_anom<=med"),
        ("p_anom_hi", "P_anom>med"), ("p_anom_lo", "P_anom<=med"),
        ("sw_anom_hi", "Rsw_anom>med"), ("sw_anom_lo", "Rsw_anom<=med"),
        ("t_anom_top3", "T_top33"), ("t_anom_bot3", "T_bot33"),
        ("p_anom_top3", "P_top33"), ("p_anom_bot3", "P_bot33"),
        ("sw_anom_top3", "Rsw_top33"), ("sw_anom_bot3", "Rsw_bot33"),
    ] + [(f"sec_{s}", f"wiatr_dom={s}") for s in WIND_SECTORS]

    dst_cols = [
        ("t_anom_hi", "T_anom>med"), ("t_anom_lo", "T_anom<=med"),
        ("p_anom_hi", "P_anom>med"), ("p_anom_lo", "P_anom<=med"),
        ("sw_anom_hi", "Rsw_anom>med"), ("sw_anom_lo", "Rsw_anom<=med"),
    ]

    src_pl = {
        "T_anom>med": "cieplejszy niż mediana", "T_anom<=med": "chłodniejszy niż mediana",
        "P_anom>med": "wilgotniejszy niż mediana", "P_anom<=med": "suchszy niż mediana",
        "Rsw_anom>med": "słoneczniejszy niż mediana", "Rsw_anom<=med": "bardziej pochmurny niż mediana",
        "T_top33": "najcieplejszy tercyl", "T_bot33": "najchłodniejszy tercyl",
        "P_top33": "najwilgotniejszy tercyl", "P_bot33": "najsuchszy tercyl",
        "Rsw_top33": "najsłoneczniejszy tercyl", "Rsw_bot33": "najciemniejszy tercyl",
    }
    dst_pl = {
        "T_anom>med": "anomalia T > mediana", "T_anom<=med": "anomalia T ≤ mediana",
        "P_anom>med": "opad > mediana", "P_anom<=med": "opad ≤ mediana",
        "Rsw_anom>med": "Rsw > mediana", "Rsw_anom<=med": "Rsw ≤ mediana",
    }

    rows: List[dict] = []

    def process_pair(
        rule_id: str, opis: str, win_lbl: str, h_days: int,
        c_slug: str, ga_c: pd.DataFrame, gb_c: pd.DataFrame,
        g1a_c: pd.DataFrame, g1b_c: pd.DataFrame,
        s_col: str, s_lbl: str, d_col: str, d_lbl: str,
    ) -> None:
        cond2 = (ga_c["dom_sec"].astype(str).to_numpy() == s_col[4:]) if s_col.startswith("sec_") else ga_c[s_col].to_numpy(dtype=bool)
        prog2 = gb_c[d_col].to_numpy(dtype=bool)
        r2 = eval_binary_pair(cond2, prog2, min_cond=5, min_total=25)
        if r2 is None:
            return
        cond1 = (g1a_c["dom_sec"].astype(str).to_numpy() == s_col[4:]) if s_col.startswith("sec_") else g1a_c[s_col].to_numpy(dtype=bool)
        prog1 = g1b_c[d_col].to_numpy(dtype=bool)
        r1 = eval_binary_pair(cond1, prog1, min_cond=3, min_total=20)
        rows.append({
            "family": "B_miesieczna_sezonowa",
            "rule_id": rule_id,
            "opis_pl": opis,
            "season_or_window": win_lbl,
            "horizon_days": h_days,
            "warunek": s_lbl,
            "prognoza": d_lbl,
            "is_cross_var": True,
            "jednostka_N": "lata",
            "city_slug": c_slug,
            "miasto": city_names[c_slug],
            "N_total_1993_2025": r2["N_total"],
            "N_warunek_1993_2025": r2["N_warunek"],
            "N_sukces_1993_2025": r2["N_sukces"],
            "Skutecznosc_1993_2025": r2["Skutecznosc"],
            "Baseline_1993_2025": r2["Baseline"],
            "Lift_1993_2025_pp": r2["Lift_pp"],
            "OR_1993_2025": r2["OR"],
            "p_value_1993_2025": r2["p_value"],
            "N_warunek_1960_1992": r1["N_warunek"] if r1 else 0,
            "Skutecznosc_1960_1992": r1["Skutecznosc"] if r1 else np.nan,
            "Baseline_1960_1992": r1["Baseline"] if r1 else np.nan,
            "Lift_1960_1992_pp": r1["Lift_pp"] if r1 else np.nan,
            "p_value_1960_1992": r1["p_value"] if r1 else np.nan,
            "Lift_1993_2009_pp": np.nan,
            "Lift_2010_2025_pp": np.nan,
        })

    # B1: M -> M+1, M+2
    for src_m in range(1, 13):
        for lag in (1, 2):
            dst_m = ((src_m - 1 + lag) % 12) + 1
            y_off = 1 if (src_m + lag) > 12 else 0
            for c in cities:
                ga = idx_p2[(c, src_m)]
                gb = idx_p2[(c, dst_m)].copy()
                gb.index = gb.index - y_off
                cm2 = ga.index.intersection(gb.index)
                ga_c, gb_c = ga.loc[cm2], gb.loc[cm2]

                g1a = idx_p1[(c, src_m)]
                g1b = idx_p1[(c, dst_m)].copy()
                g1b.index = g1b.index - y_off
                cm1 = g1a.index.intersection(g1b.index)
                g1a_c, g1b_c = g1a.loc[cm1], g1b.loc[cm1]

                for s_col, s_lbl in src_cols:
                    s_txt = f"wiatr dom. {SECTOR_PL[s_col[4:]]}" if s_col.startswith("sec_") else src_pl[s_lbl]
                    for d_col, d_lbl in dst_cols:
                        rid = f"B|M{src_m:02d}->M{dst_m:02d}|{s_lbl}|{d_lbl}"
                        opis = f"{MONTH_PL[src_m].capitalize()} ({s_txt}) → {MONTH_PL[dst_m]} ({dst_pl[d_lbl]})"
                        process_pair(rid, opis, f"M{src_m:02d}->M{dst_m:02d}", lag * 30, c, ga_c, gb_c, g1a_c, g1b_c, s_col, s_lbl, d_col, d_lbl)

    # B2: M -> nadchodząca pora roku
    for sea, ms in (("DJF", (9, 10, 11)), ("MAM", (12, 1, 2)), ("JJA", (3, 4, 5)), ("SON", (6, 7, 8))):
        for src_m in ms:
            y_off = 1 if (sea == "DJF") or (sea == "MAM" and src_m == 12) else 0
            for c in cities:
                if (c, sea) not in sidx_p2:
                    continue
                ga = idx_p2[(c, src_m)]
                gb = sidx_p2[(c, sea)].copy()
                gb.index = gb.index - y_off
                cm2 = ga.index.intersection(gb.index)
                ga_c, gb_c = ga.loc[cm2], gb.loc[cm2]

                g1a = idx_p1[(c, src_m)]
                g1b = sidx_p1[(c, sea)].copy()
                g1b.index = g1b.index - y_off
                cm1 = g1a.index.intersection(g1b.index)
                g1a_c, g1b_c = g1a.loc[cm1], g1b.loc[cm1]

                for s_col, s_lbl in src_cols:
                    s_txt = f"wiatr dom. {SECTOR_PL[s_col[4:]]}" if s_col.startswith("sec_") else src_pl[s_lbl]
                    for d_col, d_lbl in dst_cols:
                        rid = f"B|M{src_m:02d}->{sea}|{s_lbl}|{d_lbl}"
                        opis = f"{MONTH_PL[src_m].capitalize()} ({s_txt}) → {SEASON_PL[sea]} ({dst_pl[d_lbl]})"
                        process_pair(rid, opis, f"M{src_m:02d}->{sea}", 90, c, ga_c, gb_c, g1a_c, g1b_c, s_col, s_lbl, d_col, d_lbl)

    # B3: Kontrolna analiza korelacji Spearmana (ciągłej, po detrendowaniu liniowym)
    corr_rows: List[dict] = []
    vars_b = [("t_anom", "T_anom"), ("p_anom", "P_anom"), ("sw_anom", "Rsw_anom")]
    targets_map = []
    for src_m in range(1, 13):
        for lag in (1, 2):
            dst_m = ((src_m - 1 + lag) % 12) + 1
            y_off = 1 if (src_m + lag) > 12 else 0
            targets_map.append((src_m, f"M{dst_m:02d}", dst_m, y_off, False))
    for sea, ms in (("DJF", (9, 10, 11)), ("MAM", (12, 1, 2)), ("JJA", (3, 4, 5)), ("SON", (6, 7, 8))):
        for src_m in ms:
            y_off = 1 if (sea == "DJF") or (sea == "MAM" and src_m == 12) else 0
            targets_map.append((src_m, sea, sea, y_off, True))

    for src_m, dst_lbl, dst_key, y_off, is_sea in targets_map:
        for sv, sl in vars_b:
            for dv, dl in vars_b:
                r2s, p2s, r1s = [], [], []
                for c in cities:
                    ga2 = idx_p2[(c, src_m)][[sv]]
                    gb2 = (sidx_p2[(c, dst_key)][[dv]] if is_sea else idx_p2[(c, dst_key)][[dv]]).copy()
                    gb2.index = gb2.index - y_off
                    ab2 = pd.merge(ga2.reset_index().rename(columns={"year": "y"}), gb2.reset_index().rename(columns={gb2.index.name or "index": "y"}), on="y", suffixes=("_s", "_d")).dropna()
                    if len(ab2) < 25:
                        continue
                    r2, p2 = stats.spearmanr(detrend_linear(ab2.iloc[:, 1].to_numpy()), detrend_linear(ab2.iloc[:, 2].to_numpy()))
                    r2s.append(float(r2))
                    p2s.append(float(p2))

                    ga1 = idx_p1[(c, src_m)][[sv]]
                    gb1 = (sidx_p1[(c, dst_key)][[dv]] if is_sea else idx_p1[(c, dst_key)][[dv]]).copy()
                    gb1.index = gb1.index - y_off
                    ab1 = pd.merge(ga1.reset_index().rename(columns={"year": "y"}), gb1.reset_index().rename(columns={gb1.index.name or "index": "y"}), on="y", suffixes=("_s", "_d")).dropna()
                    if len(ab1) >= 20:
                        r1, _ = stats.spearmanr(detrend_linear(ab1.iloc[:, 1].to_numpy()), detrend_linear(ab1.iloc[:, 2].to_numpy()))
                        r1s.append(float(r1))
                if len(r2s) == 6:
                    corr_rows.append({
                        "para": f"M{src_m:02d}:{sl} → {dst_lbl}:{dl}",
                        "r_detrend_1993_2025": float(np.mean(r2s)),
                        "p_med_1993_2025": float(np.median(p2s)),
                        "miasta_p05_1993_2025": int(sum(p < 0.05 for p in p2s)),
                        "r_detrend_1960_1992": float(np.mean(r1s)) if r1s else np.nan,
                    })

    df_b = pd.DataFrame(rows)
    df_corr = pd.DataFrame(corr_rows)
    if len(df_corr) > 0:
        df_corr["q_med_bh"] = benjamini_hochberg(df_corr["p_med_1993_2025"].to_numpy())
        df_corr = df_corr.sort_values(["miasta_p05_1993_2025", "p_med_1993_2025"], ascending=[False, True])
    print(f"      -> {len(df_b):,} testów Fishera w rodzinie B ({len(df_corr)} par korelacji Spearmana po detrendowaniu).", flush=True)
    return df_b, df_corr


def discover_family_c(city_dfs: Dict[str, pd.DataFrame], df_all: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Rodzina C:
      C1) Skan wszystkich 365 dni dla reguł warunkowych typu św. Macieja (T<=0 -> 21d T<0)
          oraz trwałości reżimu termicznego (21d), opadowego (14d) i radiacyjnego (14d).
      C2) Przesunięcia klimatycznych dat progowych (wiosna/lato/zima termiczna, pierwszy/ostatni
          przymrozek, ostatni dzień ≥25°C) między 1960–1992 a 1993–2025.
      C3) Osobliwości kalendarzowe (np. dołki chłodu kwietnia/maja — „Zimni Ogrodnicy”,
          minimum stycznia, szczyt „Babiego lata”).
    """
    print("  [C] Skanowanie wszystkich 365 dni dla współczesnych dat przełomowych...", flush=True)
    rows: List[dict] = []

    for slug, g in city_dfs.items():
        city_name = str(g["city_name"].iloc[0])
        yr = g["year"].to_numpy()
        doy = g["doy"].to_numpy()
        t = g["temperature_2m_mean"].to_numpy(dtype=float)
        ta = g["tmean_anom_wmo"].to_numpy(dtype=float)
        pr = g["precipitation_sum"].to_numpy(dtype=float)
        sw = g["shortwave_radiation_sum"].to_numpy(dtype=float)

        fut21_t = pd.Series(t).shift(-1).rolling(21, min_periods=18).mean().shift(-20).to_numpy()
        fut21_ta = pd.Series(ta).shift(-1).rolling(21, min_periods=18).mean().shift(-20).to_numpy()
        cur3_p = pd.Series(pr).rolling(3, min_periods=3, center=True).sum().to_numpy()
        fut14_p = pd.Series(pr).shift(-2).rolling(14, min_periods=12).sum().shift(-13).to_numpy()
        cur3_sw = pd.Series(sw).rolling(3, min_periods=3, center=True).mean().to_numpy()
        fut14_sw = pd.Series(sw).shift(-2).rolling(14, min_periods=12).mean().shift(-13).to_numpy()

        p2_all = (yr >= P2_START) & (yr <= P2_END)
        p1_all = (yr >= P1_START) & (yr <= P1_END)
        p2a_all = (yr >= P2_START) & (yr <= P2A_END)
        p2b_all = (yr > P2A_END) & (yr <= P2_END)

        for d in range(1, 366):
            mmdd = doy_to_mmdd(d)
            d_pl = mmdd_to_pl(mmdd)
            m_d = doy == d

            def add_date_rule(
                rname: str, opis: str, h_days: int,
                c_vec: np.ndarray, p_vec: np.ndarray,
                v_mask_base: np.ndarray, thr_mode: str,
            ) -> None:
                m2 = p2_all & m_d & v_mask_base
                m1 = p1_all & m_d & v_mask_base
                m2a = p2a_all & m_d & v_mask_base
                m2b = p2b_all & m_d & v_mask_base
                if m2.sum() < 28:
                    return

                def mask_pair(mm: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
                    if thr_mode == "abs_cold":
                        return c_vec[mm] <= 0.0, p_vec[mm] < 0.0
                    c_med = float(np.median(c_vec[mm]))
                    p_med = float(np.median(p_vec[mm]))
                    if thr_mode == "hi":
                        return c_vec[mm] > c_med, p_vec[mm] > p_med
                    return c_vec[mm] <= c_med, p_vec[mm] <= p_med

                c2, pr2 = mask_pair(m2)
                r2 = eval_binary_pair(c2, pr2, min_cond=8, min_total=28)
                if r2 is None:
                    return
                r1 = None
                if m1.sum() >= 25:
                    c1, pr1 = mask_pair(m1)
                    r1 = eval_binary_pair(c1, pr1, min_cond=5, min_total=25)
                r2a = None
                if m2a.sum() >= 12:
                    c2a, pr2a = mask_pair(m2a)
                    r2a = eval_binary_pair(c2a, pr2a, min_cond=4, min_total=12)
                r2b = None
                if m2b.sum() >= 12:
                    c2b, pr2b = mask_pair(m2b)
                    r2b = eval_binary_pair(c2b, pr2b, min_cond=4, min_total=12)

                rows.append({
                    "family": "C_data_przelomowa",
                    "rule_id": f"C|{mmdd}|{rname}",
                    "opis_pl": opis.format(d=d_pl),
                    "season_or_window": mmdd,
                    "horizon_days": h_days,
                    "warunek": rname.split("->")[0],
                    "prognoza": rname.split("->")[1],
                    "is_cross_var": True,
                    "jednostka_N": "lata",
                    "city_slug": slug,
                    "miasto": city_name,
                    "N_total_1993_2025": r2["N_total"],
                    "N_warunek_1993_2025": r2["N_warunek"],
                    "N_sukces_1993_2025": r2["N_sukces"],
                    "Skutecznosc_1993_2025": r2["Skutecznosc"],
                    "Baseline_1993_2025": r2["Baseline"],
                    "Lift_1993_2025_pp": r2["Lift_pp"],
                    "OR_1993_2025": r2["OR"],
                    "p_value_1993_2025": r2["p_value"],
                    "N_warunek_1960_1992": r1["N_warunek"] if r1 else 0,
                    "Skutecznosc_1960_1992": r1["Skutecznosc"] if r1 else np.nan,
                    "Baseline_1960_1992": r1["Baseline"] if r1 else np.nan,
                    "Lift_1960_1992_pp": r1["Lift_pp"] if r1 else np.nan,
                    "p_value_1960_1992": r1["p_value"] if r1 else np.nan,
                    "Lift_1993_2009_pp": r2a["Lift_pp"] if r2a else np.nan,
                    "Lift_2010_2025_pp": r2b["Lift_pp"] if r2b else np.nan,
                })

            if d <= 90 or d >= 305:
                add_date_rule("maciej_T<=0->21dT<0", "Data {d}: Tmean ≤ 0°C → średnia +21 dni < 0°C", 21, t, fut21_t, ~np.isnan(fut21_t), "abs_cold")

            v_ta = ~np.isnan(fut21_ta)
            add_date_rule("persist_T_hi->21dT_hi", "Data {d}: T_anom > med → średnia +21 dni > med", 21, ta, fut21_ta, v_ta, "hi")
            add_date_rule("persist_T_lo->21dT_lo", "Data {d}: T_anom ≤ med → średnia +21 dni ≤ med", 21, ta, fut21_ta, v_ta, "lo")

            # Okna 3-dniowe dla opadu i promieniowania (co 3 dni, bez nakładania się okien)
            if (d - 1) % 3 == 0:
                v_p = ~np.isnan(cur3_p) & ~np.isnan(fut14_p)
                add_date_rule("persist_P3d_hi->14dP_hi", "Data {d} (±1d): mokro (> med) → opad +14 dni > med", 14, cur3_p, fut14_p, v_p, "hi")
                v_sw = ~np.isnan(cur3_sw) & ~np.isnan(fut14_sw)
                add_date_rule("persist_SW3d_hi->14dSW_hi", "Data {d} (±1d): słonecznie (> med) → Rsw +14 dni > med", 14, cur3_sw, fut14_sw, v_sw, "hi")

    df_c = pd.DataFrame(rows)
    print(f"      -> {len(df_c):,} testów (data × reguła × miasto) w rodzinie C.", flush=True)

    # C2: Przesunięcia klimatycznych dat progowych
    thresh_defs = [
        ("Początek termicznej wiosny (5d Tmean ≥ 5°C)", "spring_5c"),
        ("Ostatni przymrozek wiosenny (Tmin ≤ 0°C)", "last_frost"),
        ("Początek termicznego lata (5d Tmean ≥ 15°C)", "summer_15c"),
        ("Ostatni dzień gorący (Tmax ≥ 25°C)", "last_25c"),
        ("Koniec termicznego lata (ostatnie 5d Tmean ≥ 15°C)", "end_summer_15c"),
        ("Pierwszy przymrozek jesienny (Tmin ≤ 0°C)", "first_frost"),
        ("Początek termicznej zimy (5d Tmean ≤ 0°C)", "winter_0c"),
    ]
    shift_rows: List[dict] = []
    for label, key in thresh_defs:
        p1_vals, p2_vals = [], []
        for (slug, yr), g in df_all.groupby(["city_slug", "year"], observed=True):
            g = g.sort_values("doy")
            doy = g["doy"].to_numpy()
            t = g["temperature_2m_mean"].to_numpy(dtype=float)
            tn = g["temperature_2m_min"].to_numpy(dtype=float)
            tx = g["temperature_2m_max"].to_numpy(dtype=float)
            t5 = pd.Series(t).rolling(5, min_periods=5).mean().to_numpy()
            val = None
            if key == "spring_5c":
                m = (doy >= 30) & (doy <= 180) & (t5 >= 5.0)
                val = int(doy[m][0]) if m.any() else None
            elif key == "last_frost":
                m = (doy <= 180) & (tn <= 0.0)
                val = int(doy[m][-1]) if m.any() else None
            elif key == "summer_15c":
                m = (doy >= 90) & (doy <= 240) & (t5 >= 15.0)
                val = int(doy[m][0]) if m.any() else None
            elif key == "last_25c":
                m = tx >= 25.0
                val = int(doy[m][-1]) if m.any() else None
            elif key == "end_summer_15c":
                m = (doy >= 180) & (doy <= 330) & (t5 >= 15.0)
                val = int(doy[m][-1]) if m.any() else None
            elif key == "first_frost":
                m = (doy >= 213) & (tn <= 0.0)
                val = int(doy[m][0]) if m.any() else None
            elif key == "winter_0c":
                m = (doy >= 244) & (t5 <= 0.0)
                val = int(doy[m][0]) if m.any() else None
            if val is not None:
                if yr <= P1_END:
                    p1_vals.append(val)
                else:
                    p2_vals.append(val)
        m1 = float(np.median(p1_vals))
        m2 = float(np.median(p2_vals))
        _, pval = stats.mannwhitneyu(p1_vals, p2_vals, alternative="two-sided")
        shift_rows.append({
            "zjawisko": label,
            "med_1960_1992_doy": m1,
            "med_1960_1992_data": mmdd_to_pl(doy_to_mmdd(int(round(m1)))),
            "med_1993_2025_doy": m2,
            "med_1993_2025_data": mmdd_to_pl(doy_to_mmdd(int(round(m2)))),
            "przesuniecie_dni": m2 - m1,
            "p_mann_whitney": float(pval),
        })
    df_shifts = pd.DataFrame(shift_rows)

    # C3: Osobliwości kalendarzowe (względem gładkiej krzywej 31-dniowej)
    sing_rows: List[dict] = []
    for pname, y1, y2 in (("1960–1992", P1_START, P1_END), ("1993–2025", P2_START, P2_END)):
        sub = df_all[(df_all["year"].between(y1, y2)) & (df_all["doy"] <= 365)]
        clim = sub.groupby("doy").agg(
            tmean=("temperature_2m_mean", "mean"),
            p_tmin_le0=("temperature_2m_min", lambda s: (s <= 0.0).mean() * 100.0),
        )
        ext = pd.concat([clim.iloc[-15:], clim, clim.iloc[:15]])
        clim["t_smooth"] = ext["tmean"].rolling(31, center=True).mean().iloc[15:-15].to_numpy()
        clim["odch_C"] = clim["tmean"] - clim["t_smooth"]

        windows = [
            ("Dołek zimowy (I)", 1, 31, "min"),
            ("Dołek kwietniowy (IV)", 91, 120, "min"),
            ("Dołek majowy / Ogrodnicy (V)", 121, 151, "min"),
            ("Dołek czerwcowy (VI)", 152, 181, "min"),
            ("Ciepłe babie lato (IX–XI)", 244, 334, "max"),
        ]
        for wname, d1, d2, mode in windows:
            sl = clim.loc[d1:d2]
            idx = sl["odch_C"].idxmin() if mode == "min" else sl["odch_C"].idxmax()
            r = sl.loc[idx]
            sing_rows.append({
                "okno": wname,
                "okres": pname,
                "data_szczytu": mmdd_to_pl(doy_to_mmdd(int(idx))),
                "doy": int(idx),
                "odchylenie_od_krzywej_C": float(r["odch_C"]),
                "Tmean_C": float(r["tmean"]),
                "P_Tmin_le0_pct": float(r["p_tmin_le0"]),
            })
    df_sing = pd.DataFrame(sing_rows)

    return df_c, df_shifts, df_sing


def aggregate_rules(df_tests: pd.DataFrame) -> pd.DataFrame:
    """Agreguje wyniki (reguła × miasto) do poziomu ogólnopolskiego (6 miast)."""
    agg = (
        df_tests.groupby(
            ["family", "rule_id", "opis_pl", "season_or_window", "horizon_days", "warunek", "prognoza", "is_cross_var", "jednostka_N"],
            as_index=False,
        )
        .agg(
            n_miast=("city_slug", "nunique"),
            miasta_p05=("istotne_p05", "sum"),
            miasta_fdr05_family=("istotne_fdr05_family", "sum"),
            miasta_fdr05=("istotne_fdr05_global", "sum"),
            miasta_fdr05_1960_1992=("istotne_fdr05_1960_1992", "sum"),
            N_warunek_sr=("N_warunek_1993_2025", "mean"),
            Skutecznosc_1993_2025=("Skutecznosc_1993_2025", "mean"),
            Baseline_1993_2025=("Baseline_1993_2025", "mean"),
            Lift_1993_2025_pp=("Lift_1993_2025_pp", "mean"),
            OR_1993_2025_med=("OR_1993_2025", "median"),
            p_value_med_1993_2025=("p_value_1993_2025", "median"),
            q_fdr_family_med=("p_value_fdr_family", "median"),
            q_fdr_global_med=("p_value_fdr_global", "median"),
            q_fdr_global_max=("p_value_fdr_global", "max"),
            Skutecznosc_1960_1992=("Skutecznosc_1960_1992", "mean"),
            Baseline_1960_1992=("Baseline_1960_1992", "mean"),
            Lift_1960_1992_pp=("Lift_1960_1992_pp", "mean"),
            Lift_1993_2009_pp=("Lift_1993_2009_pp", "mean"),
            Lift_2010_2025_pp=("Lift_2010_2025_pp", "mean"),
        )
    )
    agg["Delta_Skutecznosc_pp"] = agg["Skutecznosc_1993_2025"] - agg["Skutecznosc_1960_1992"]
    agg["Delta_Lift_pp"] = agg["Lift_1993_2025_pp"] - agg["Lift_1960_1992_pp"]
    return agg


def select_top15(agg: pd.DataFrame) -> pd.DataFrame:
    """
    Wybiera Top 15 najsilniejszych, różnorodnych i spójnych ogólnopolsko reguł:
      - STRICT: miasta_fdr05 >= 4 (FDR < 0,05 po globalnej korekcie BH dla ≥4/6 miast),
      - is_cross_var == True (bez trywialnej 1-dniowej autokorelacji tej samej zmiennej),
      - deduplikacja: max 1 horyzont na parę (family, season, warunek, typ_prognozy)
        oraz max 1 data w klastrze ±7 dni dla rodziny C (plus brak lustrzanych duplikatów).
      - rezerwuje miejsca dla najsilniejszych reguł z rodziny C (daty przełomowe),
        a pozostałe uzupełnia z rodziny A (oraz B, gdyby jakaś przetrwała globalny FDR!).
    """
    elig = agg[(agg["miasta_fdr05"] >= 4) & (agg["is_cross_var"]) & (agg["n_miast"] == 6)].copy()
    elig = elig.sort_values(["miasta_fdr05", "Lift_1993_2025_pp", "Skutecznosc_1993_2025"], ascending=[False, False, False])

    seasonal_flags = {
        "flag_zawierucha", "flag_szadz", "flag_przymrozek",
        "flag_tegi_mroz", "flag_plucha_szaruga", "flag_posucha",
    }

    selected_rows: List[pd.Series] = []
    used_keys = set()
    used_c_entries: List[Tuple[str, int]] = []

    def try_add(row: pd.Series) -> bool:
        fam = row["family"]
        if fam == "A_krotkoterminowa":
            sn = row["season_or_window"]
            w = row["warunek"]
            # Nie bierz ALL dla zjawisk ograniczonych sezonowo ani ogólnych skoków dT
            if sn == "ALL" and (w in seasonal_flags or w.startswith("dT")):
                return False
            t_base = row["prognoza"].rsplit("_", 1)[0]
            key = (fam, sn, w, t_base)
            if key in used_keys:
                return False
            # Deduplikuj kierunki sąsiednie o tym samym celu w DJF i JJA
            if sn == "DJF" and w in ("wind=NE", "wind=E", "wind=N") and t_base == "cold_p2":
                k2 = (fam, "DJF", "wind_NE_E_N", "cold_p2")
                if k2 in used_keys:
                    return False
                used_keys.add(k2)
            if sn == "JJA" and w in ("wind=SE", "wind=E") and t_base == "warm_p2":
                k3 = (fam, "JJA", "wind_SE_E", "warm_p2")
                if k3 in used_keys:
                    return False
                used_keys.add(k3)
            # Max 1 reguła dT na kierunek skoku temperatury (ujemny / dodatni) w całym Top 15
            if w.startswith("dT"):
                sign = "neg" if "<=" in w else "pos"
                k4 = (fam, "ALL_SEASONS", f"dT_{sign}", t_base)
                if k4 in used_keys:
                    return False
                used_keys.add(k4)
            # Max 1 reguła na flagę ontologiczną (bez dublowania zawieruchy na przymrozek i cold_p2)
            if w.startswith("flag_"):
                k5 = (fam, "FLAG_UNIQUE", w)
                if k5 in used_keys:
                    return False
                used_keys.add(k5)
            used_keys.add(key)
            selected_rows.append(row)
            return True

        if fam == "C_data_przelomowa":
            mmdd = row["season_or_window"]
            m, d = map(int, mmdd.split("-"))
            doy = int(pd.Timestamp(year=2025, month=m, day=d).day_of_year)
            w_grp = "persist_T" if row["warunek"].startswith("persist_T") else row["warunek"]
            # Klaster ±7 dni dla tej samej grupy reguły oraz ±2 dni niezależnie od typu (bez sąsiednich 21.02 + 22.02)
            for uw, ud in used_c_entries:
                dist = min(abs(doy - ud), 365 - abs(doy - ud))
                if (uw == w_grp and dist <= 7) or dist <= 2:
                    return False
            used_c_entries.append((w_grp, doy))
            selected_rows.append(row)
            return True

        # B_miesieczna_sezonowa
        key = (fam, row["season_or_window"], row["warunek"], row["prognoza"])
        if key in used_keys:
            return False
        used_keys.add(key)
        selected_rows.append(row)
        return True

    # 1. Jeśli jakieś reguły z rodziny B przetrwały globalny FDR (i rodzinny), dodaj max 4
    fam_b = elig[(elig["family"] == "B_miesieczna_sezonowa") & (elig["miasta_fdr05_family"] >= 4)]
    for _, r in fam_b.iterrows():
        if len(selected_rows) >= 4:
            break
        try_add(r)

    # 2. Zarezerwuj do 4 najsilniejszych, rozłącznych dat przełomowych (rodzina C)
    fam_c = elig[elig["family"] == "C_data_przelomowa"].sort_values(
        ["miasta_fdr05", "Lift_1993_2025_pp", "p_value_med_1993_2025"],
        ascending=[False, False, True],
    )
    c_count = 0
    for _, r in fam_c.iterrows():
        if c_count >= 4:
            break
        if try_add(r):
            c_count += 1

    # 3. Uzupełnij z rodziny A, dbając o różnorodność celów (przymrozek, temperatura, mgła, susza/opad)
    fam_a = elig[elig["family"] == "A_krotkoterminowa"]
    # Najpierw po 1 najsilniejszej regule dla każdego typu celu innego niż czysta temperatura (fog, dry_le05mm, rain>1mm, pogodnie)
    for target_prefix in ("przymrozek", "fog", "dry_le05mm"):
        sub_t = fam_a[fam_a["prognoza"].str.startswith(target_prefix)]
        for _, r in sub_t.iterrows():
            if len(selected_rows) >= 15:
                break
            if try_add(r):
                break

    # Następnie pozostałe najsilniejsze reguły z rodziny A (6/6 miast, najwyższy Lift)
    for _, r in fam_a.iterrows():
        if len(selected_rows) >= 15:
            break
        try_add(r)

    top15 = pd.DataFrame(selected_rows).reset_index(drop=True)
    top15 = top15.sort_values(["miasta_fdr05", "Lift_1993_2025_pp"], ascending=[False, False]).reset_index(drop=True)
    return top15


def build_report(
    df_all_tests: pd.DataFrame,
    agg: pd.DataFrame,
    top15: pd.DataFrame,
    df_corr_b: pd.DataFrame,
    df_shifts: pd.DataFrame,
    df_sing: pd.DataFrame,
    city_dfs: Dict[str, pd.DataFrame],
) -> str:
    lines: List[str] = []
    n_tests = len(df_all_tests)
    n_sig_p = int(df_all_tests["istotne_p05"].sum())
    n_sig_fg = int(df_all_tests["istotne_fdr05_global"].sum())
    n_sig_ff = int(df_all_tests["istotne_fdr05_family"].sum())

    lines.append("# Nowe przysłowia pogodowe (1993–2025): systematyczne odkrycie telekoneksji i reguł predykcyjnych")
    lines.append("")
    lines.append("Raport wygenerowany przez [`engine/6_discover_new_proverbs.py`](file:///home/agent/pogoda/engine/6_discover_new_proverbs.py) na podstawie `meteo_6_miast_1960_2025.parquet` (144 642 rekordy dobowe, ERA5/Open-Meteo, 6 miast: Suwałki, Warszawa, Gdańsk, Wrocław, Kraków, Lublin) oraz `data/normy_wmo_1961_1990.parquet`.")
    lines.append("")

    # 1. Metodologia i podsumowanie skanu
    lines.append("## 1. Podsumowanie skanu statystycznego i kontrola wielokrotnego testowania")
    lines.append("")
    lines.append(f"- **Łącznie przetestowanych hipotez (reguła × miasto) w okresie 1993–2025:** **`{n_tests:,}`** (`{len(agg):,}` unikalnych reguł).")
    lines.append(f"- **Istotne surowo (`p < 0,05`, test dokładny Fishera jednostronny):** `{n_sig_p:,}` (`{n_sig_p/n_tests*100:.1f}%`).")
    lines.append(f"- **Po korekcie Benjamini-Hochberga wewnątrz rodziny (`FDR_rodzina < 0,05`):** **`{n_sig_ff:,}`** (`{n_sig_ff/n_tests*100:.1f}%`).")
    lines.append(f"- **Po rygorystycznej globalnej korekcie Benjamini-Hochberga (`FDR_global < 0,05`):** **`{n_sig_fg:,}`** (`{n_sig_fg/n_tests*100:.1f}%`).")
    lines.append("")
    lines.append("| Rodzina reguł | Liczba reguł | Testy (× miasto) | Pary FDR_rodzina<0,05 | Pary FDR_global<0,05 | Reguły ≥4/6 miast (FDR_global<0,05) | Reguły 6/6 miast (FDR_global<0,05) |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|")
    for fam, lbl in (
        ("A_krotkoterminowa", "A. Krótkoterminowe (1–7 dni)"),
        ("B_miesieczna_sezonowa", "B. Miesięczne i sezonowe"),
        ("C_data_przelomowa", "C. Daty przełomowe (skan 365 dni)"),
    ):
        st = df_all_tests[df_all_tests["family"] == fam]
        sa = agg[agg["family"] == fam]
        lines.append(
            f"| **{lbl}** | {len(sa):,} | {len(st):,} | {int(st['istotne_fdr05_family'].sum()):,} | "
            f"{int(st['istotne_fdr05_global'].sum()):,} | **{int((sa['miasta_fdr05']>=4).sum())}** | **{int((sa['miasta_fdr05']==6).sum())}** |"
        )
    lines.append("")
    lines.append("> **Zabezpieczenia przed artefaktami:** (1) `Baseline` i test Fishera w okresie 1993–2025 wyznaczane są wyłącznie wewnątrz 1993–2025 (chroni przed pozornym zyskiem z samego ocieplenia +1,21°C lub wzrostu promieniowania krótkofalowego +7,6% względem normy 1961–1990). (2) Reguły krótkoterminowe są stratyfikowane po porach roku z sezonową medianą anomalii (brak mieszania zimy z latem). (3) Wszystkie prognozy dotyczą ściśle przyszłego okna (`t+1..t+k`), bez przecieku dnia `t`. (4) Dla reguł miesięcznych przeprowadzono dodatkowo kontrolę korelacji Spearmana po usunięciu trendu liniowego.")
    lines.append("")

    # 2. TOP 15 nowoczesnych przysłów
    lines.append("## 2. Top 15 współczesnych przysłów pogodowych (1993–2025, ≥4/6 miast FDR_global < 0,05)")
    lines.append("")
    lines.append("Wybrano 15 najsilniejszych, rozłącznych (bez dublowania horyzontów 1d/3d/7d ani sąsiednich dni z tego samego klastra) i nietrywialnych (wykluczono prostą 1-dniową autokorelację tej samej zmiennej) reguł spełniających **globalną korektę Benjamini-Hochberga `FDR < 0,05` w co najmniej 4 z 6 miast**.")
    lines.append("")
    lines.append("| # | ID reguły | Rodzina | Nowoczesne przysłowie | Skut. 93–25 | Baseline 93–25 | Lift 93–25 | OR (med.) | Miasta FDR<0,05 | Lift 60–92 | Δ Lift |")
    lines.append("|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for i, (_, r) in enumerate(top15.iterrows(), 1):
        formula = PROVERB_FORMULAS.get(r["rule_id"], (r["opis_pl"], ""))[0]
        fam_s = "C (data)" if r["family"].startswith("C") else ("B (mies./sez.)" if r["family"].startswith("B") else "A (krótkoterm.)")
        l1 = f"{r['Lift_1960_1992_pp']:+.1f} pp" if pd.notna(r["Lift_1960_1992_pp"]) else "—"
        dl = f"{r['Delta_Lift_pp']:+.1f} pp" if pd.notna(r["Delta_Lift_pp"]) else "—"
        lines.append(
            f"| {i} | `{r['rule_id']}` | {fam_s} | *„{formula}”* | **{r['Skutecznosc_1993_2025']:.1f}%** | "
            f"{r['Baseline_1993_2025']:.1f}% | **{r['Lift_1993_2025_pp']:+.1f} pp** | {r['OR_1993_2025_med']:.2f} | "
            f"**{int(r['miasta_fdr05'])}/6** | {l1} | {dl} |"
        )
    lines.append("")

    # Szczegółowe karty statystyczne dla każdej z Top 15
    lines.append("### 2.1. Uzasadnienie statystyczne i mechanizm fizyczny (Top 15)")
    lines.append("")
    for i, (_, r) in enumerate(top15.iterrows(), 1):
        formula, phys = PROVERB_FORMULAS.get(r["rule_id"], (r["opis_pl"], "Silna i spójna przestrzennie relacja statystyczna w okresie 1993–2025."))
        sub_c = df_all_tests[df_all_tests["rule_id"] == r["rule_id"]].sort_values("miasto")
        city_str = "; ".join(
            f"{rc['miasto']}: {rc['Skutecznosc_1993_2025']:.1f}% (Lift {rc['Lift_1993_2025_pp']:+.1f} pp, q={rc['p_value_fdr_global']:.2e})"
            for _, rc in sub_c.iterrows()
        )
        p2a_s = f"{r['Lift_1993_2009_pp']:+.1f} pp" if pd.notna(r["Lift_1993_2009_pp"]) else "—"
        p2b_s = f"{r['Lift_2010_2025_pp']:+.1f} pp" if pd.notna(r["Lift_2010_2025_pp"]) else "—"
        lines.append(f"**{i}. *„{formula}”*** (`{r['rule_id']}`)")
        lines.append(f"- **Operacjonalizacja:** {r['opis_pl']} | **Śr. N_warunek:** `{r['N_warunek_sr']:.1f}` ({r['jednostka_N']}/miasto).")
        lines.append(f"- **1993–2025:** skuteczność **`{r['Skutecznosc_1993_2025']:.1f}%`** vs baseline `{r['Baseline_1993_2025']:.1f}%` (**Lift `{r['Lift_1993_2025_pp']:+.1f}` pp**, OR med. `{r['OR_1993_2025_med']:.2f}`, `p_med = {r['p_value_med_1993_2025']:.2e}`, `q_global_med = {r['q_fdr_global_med']:.2e}`, **`{int(r['miasta_fdr05'])}/6` miast** z `FDR_global < 0,05`).")
        lines.append(f"- **Porównanie z 1960–1992 i stabilność:** 1960–1992 skuteczność `{r['Skutecznosc_1960_1992']:.1f}%` (Lift `{r['Lift_1960_1992_pp']:+.1f}` pp, `Δ Lift = {r['Delta_Lift_pp']:+.1f}` pp, istotne w `{int(r['miasta_fdr05_1960_1992'])}/6` miast); podokresy współczesne: 1993–2009 `{p2a_s}`, 2010–2025 `{p2b_s}`.")
        lines.append(f"- **Miasta (1993–2025):** {city_str}.")
        lines.append(f"- **Mechanizm:** {phys}")
        lines.append("")

    # 3. Rodzina A - dodatkowe ciekawe reguły & porównanie z autokorelacją
    lines.append("## 3. Rodzina A — reguły krótkoterminowe (przegląd dodatkowy)")
    lines.append("")
    top_a_wind = (
        agg[(agg["family"] == "A_krotkoterminowa") & (agg["warunek"].str.startswith("wind=")) & (agg["miasta_fdr05"] >= 4)]
        .sort_values("Lift_1993_2025_pp", ascending=False)
        .head(15)
    )
    lines.append("### 3.1. Najsilniejsze reguły kierunku wiatru (8 sektorów, 1993–2025 vs 1960–1992)")
    lines.append("")
    lines.append("| ID reguły | Opis | Skut. 93–25 | Base 93–25 | Lift 93–25 | Lift 60–92 | Δ Lift | Miasta FDR<0,05 |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|")
    for _, r in top_a_wind.iterrows():
        lines.append(
            f"| `{r['rule_id']}` | {r['opis_pl']} | {r['Skutecznosc_1993_2025']:.1f}% | {r['Baseline_1993_2025']:.1f}% | "
            f"**{r['Lift_1993_2025_pp']:+.1f} pp** | {r['Lift_1960_1992_pp']:+.1f} pp | {r['Delta_Lift_pp']:+.1f} pp | {int(r['miasta_fdr05'])}/6 |"
        )
    lines.append("")

    top_a_persist = (
        agg[(agg["family"] == "A_krotkoterminowa") & (~agg["is_cross_var"]) & (agg["miasta_fdr05"] == 6)]
        .sort_values("Lift_1993_2025_pp", ascending=False)
        .head(8)
    )
    if len(top_a_persist) > 0:
        lines.append("### 3.2. Wykluczone z Top 15: silna autokorelacja tej samej zmiennej (dla przejrzystości)")
        lines.append("")
        lines.append("| ID reguły | Opis | Skut. 93–25 | Base 93–25 | Lift 93–25 | Lift 60–92 |")
        lines.append("|---|---|---:|---:|---:|---:|")
        for _, r in top_a_persist.iterrows():
            lines.append(
                f"| `{r['rule_id']}` | {r['opis_pl']} | {r['Skutecznosc_1993_2025']:.1f}% | {r['Baseline_1993_2025']:.1f}% | "
                f"{r['Lift_1993_2025_pp']:+.1f} pp | {r['Lift_1960_1992_pp']:+.1f} pp |"
            )
        lines.append("")

    # 4. Rodzina B - telekoneksje miesięczne i sezonowe (uczciwy wynik BH FDR!)
    lines.append("## 4. Rodzina B — reguły miesięczne i sezonowe (M → M+1, M+2, pora roku)")
    lines.append("")
    b_sig_glob = int((agg[agg["family"] == "B_miesieczna_sezonowa"]["miasta_fdr05"] >= 4).sum())
    b_sig_fam = int((agg[agg["family"] == "B_miesieczna_sezonowa"]["miasta_fdr05_family"] >= 4).sum())
    lines.append(
        f"**Kluczowy wynik ujemny (dyscyplina statystyczna):** po korekcie Benjamini-Hochberga liczba reguł miesięcznych i sezonowych osiągających `≥4/6 miast FDR < 0,05` wynosi **`{b_sig_glob}`** (globalnie) oraz **`{b_sig_fam}`** (w obrębie samej rodziny B). "
        "Uwaga metodologiczna: w pojedynczych parach (np. `M07:Rsw → M09:T`) kolumna `FDR_global` wykazuje `3/6` miast wyłącznie przez efekt skali globalnej procedury BH — 6 255 bardzo silnych sygnałów z rodziny A podnosi próg odcięcia `p` dla całego połączonego zbioru, podczas gdy miarodajny test wewnątrz samej rodziny B (`FDR_rodzina < 0,05`) daje **`0` par**. "
        "Przy `N = 33` latach na miasto (1993–2025) moc jednostronnego testu Fishera jest zbyt niska, by po tysiącach porównań wyłowić pewne reguły binarne `M → M+1/pora` bez ryzyka fałszywych odkryć — dlatego **żadna reguła miesięczna nie została sztucznie wprowadzona do Top 15**. Poniżej zestawiono najsilniejsze kandydatki wg surowego `p < 0,05` oraz kontrolę ciągłą Spearmana **po usunięciu trendu liniowego**."
    )
    lines.append("")
    top_b = (
        agg[agg["family"] == "B_miesieczna_sezonowa"]
        .sort_values(["miasta_p05", "p_value_med_1993_2025", "Lift_1993_2025_pp"], ascending=[False, True, False])
        .head(12)
    )
    lines.append("### 4.1. Najsilniejsze kandydatki binarne (surowe `p < 0,05`, `FDR_rodzina`: 0 istotnych par)")
    lines.append("")
    lines.append("| ID reguły | Opis | Skut. 93–25 | Base 93–25 | Lift 93–25 | Lift 60–92 | p_med | Miasta p<0,05 | Miasta FDR_rodzina<0,05 |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for _, r in top_b.iterrows():
        l1 = f"{r['Lift_1960_1992_pp']:+.1f} pp" if pd.notna(r["Lift_1960_1992_pp"]) else "—"
        lines.append(
            f"| `{r['rule_id']}` | {r['opis_pl']} | {r['Skutecznosc_1993_2025']:.1f}% | {r['Baseline_1993_2025']:.1f}% | "
            f"{r['Lift_1993_2025_pp']:+.1f} pp | {l1} | {r['p_value_med_1993_2025']:.4f} | {int(r['miasta_p05'])}/6 | {int(r['miasta_fdr05_family'])}/6 |"
        )
    lines.append("")

    if len(df_corr_b) > 0:
        lines.append("### 4.2. Kontrola ciągła: najsilniejsze korelacje Spearmana po liniowym detrendowaniu (1993–2025 vs 1960–1992)")
        lines.append("")
        lines.append("| Para (M → cel) | Śr. r (93–25, detrend.) | p_med (93–25) | q_BH (p_med) | Miasta p<0,05 | Śr. r (60–92, detrend.) |")
        lines.append("|---|---:|---:|---:|---:|---:|")
        for _, r in df_corr_b.head(12).iterrows():
            r1 = f"{r['r_detrend_1960_1992']:+.3f}" if pd.notna(r["r_detrend_1960_1992"]) else "—"
            lines.append(
                f"| `{r['para']}` | **{r['r_detrend_1993_2025']:+.3f}** | {r['p_med_1993_2025']:.4f} | {r['q_med_bh']:.3f} | {int(r['miasta_p05_1993_2025'])}/6 | {r1} |"
            )
        lines.append("")

    # 5. Rodzina C - współczesne daty przełomowe (Maciej & Zimni Ogrodnicy)
    lines.append("## 5. Rodzina C — współczesne „daty przełomowe” (nowy św. Maciej i nowi Zimni Ogrodnicy)")
    lines.append("")
    lines.append("### 5.1. Przesunięcie św. Macieja: profil lutego (warunek dnia `d` → kolejne 21 dni)")
    lines.append("")
    lines.append("| Data | Typ reguły | Skut. 93–25 | Base 93–25 | Lift 93–25 | Miasta FDR<0,05 | Skut. 60–92 | Lift 60–92 | Δ Lift |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|")
    feb_days = ["02-07", "02-10", "02-11", "02-12", "02-13", "02-14", "02-21", "02-22", "02-24", "02-26"]
    c_feb = agg[(agg["family"] == "C_data_przelomowa") & (agg["season_or_window"].isin(feb_days)) & (agg["warunek"].isin(["persist_T_hi", "maciej_T<=0"]))]
    c_feb = c_feb.sort_values(["warunek", "season_or_window"], ascending=[False, True])
    for _, r in c_feb.iterrows():
        lines.append(
            f"| **{mmdd_to_pl(r['season_or_window'])}** | `{r['warunek']}→{r['prognoza']}` | "
            f"{r['Skutecznosc_1993_2025']:.1f}% | {r['Baseline_1993_2025']:.1f}% | **{r['Lift_1993_2025_pp']:+.1f} pp** | "
            f"{int(r['miasta_fdr05'])}/6 | {r['Skutecznosc_1960_1992']:.1f}% | {r['Lift_1960_1992_pp']:+.1f} pp | {r['Delta_Lift_pp']:+.1f} pp |"
        )
    lines.append("")

    lines.append("### 5.2. Przesunięcia klimatycznych dat progowych (mediana z 6 miast × 33 lata)")
    lines.append("")
    lines.append("| Zjawisko progowe | Mediana 1960–1992 | Mediana 1993–2025 | Przesunięcie (dni) | p (Mann-Whitney) |")
    lines.append("|---|---:|---:|---:|---:|")
    for _, r in df_shifts.iterrows():
        lines.append(
            f"| **{r['zjawisko']}** | {r['med_1960_1992_data']} (DOY {r['med_1960_1992_doy']:.1f}) | "
            f"**{r['med_1993_2025_data']}** (DOY {r['med_1993_2025_doy']:.1f}) | **{r['przesuniecie_dni']:+.1f} dni** | {r['p_mann_whitney']:.2e} |"
        )
    lines.append("")

    lines.append("### 5.3. Osobliwości kalendarzowe (odchylenie średniej Tmean od gładkiej krzywej ±15 dni)")
    lines.append("")
    lines.append("| Okno kalendarzowe | Okres | Data szczytu | Odchylenie od krzywej | Tmean (°C) | P(Tmin ≤ 0°C) |")
    lines.append("|---|---|---:|---:|---:|---:|")
    for _, r in df_sing.iterrows():
        lines.append(
            f"| {r['okno']} | {r['okres']} | **{r['data_szczytu']}** | {r['odchylenie_od_krzywej_C']:+.2f}°C | {r['Tmean_C']:.2f}°C | {r['P_Tmin_le0_pct']:.1f}% |"
        )
    lines.append("")

    # Podział 12-15.05 vs 18-24.04
    lines.append("### 5.4. Los „Zimnych Ogrodników” (12–15.05) vs połowa kwietnia (18–24.04)")
    lines.append("")
    lines.append("| Okno | P(Tmin ≤ 0°C) 1960–1992 | P(Tmin ≤ 0°C) 1993–2025 | Tmean 1960–1992 | Tmean 1993–2025 |")
    lines.append("|---|---:|---:|---:|---:|")
    for lbl, mm, d1, d2 in (
        ("18–24.04 („nowi kwietniowi ogrodnicy”)", 4, 18, 24),
        ("25–30.04", 4, 25, 30),
        ("01–07.05", 5, 1, 7),
        ("12–15.05 (tradycyjni Zimni Ogrodnicy)", 5, 12, 15),
    ):
        s1 = df_all_ref_mask(city_dfs, P1_START, P1_END, mm, d1, d2)
        s2 = df_all_ref_mask(city_dfs, P2_START, P2_END, mm, d1, d2)
        lines.append(
            f"| {lbl} | {s1[0]:.1f}% | **{s2[0]:.1f}%** | {s1[1]:.2f}°C | {s2[1]:.2f}°C |"
        )
    lines.append("")

    # 6. Krótki test sanity check (sub-miesiące dla zawieruchy MAM i posuchy JJA)
    lines.append("## 6. Kontrola wewnętrzna (sub-sezonowa dla reguł granicznych)")
    lines.append("")
    lines.append("Aby wykluczyć pozorny efekt przejścia z marca do maja wewnątrz wiosny (`MAM`) lub z kwietnia do lipca wewnątrz `ALL`, poniżej podano Lift reguł `flag_zawierucha → przymrozek (+3d)` oraz `flag_posucha → pogodnie (+1d)` w rozbiciu na pojedyncze miesiące (1993–2025, 6 miast):")
    lines.append("")
    lines.append("| Reguła kontrolna | Miesiąc | Śr. N_warunek/miasto | Skuteczność | Baseline | Lift |")
    lines.append("|---|---|---:|---:|---:|---:|")
    for mm, mname in ((3, "Marzec"), (4, "Kwiecień")):
        st = month_check_stat(city_dfs, mm, "flag_zawierucha", "przymrozek", 3)
        if st:
            lines.append(f"| `flag_zawierucha → przymrozek (+3d)` | {mname} | {st[0]:.1f} | {st[1]:.1f}% | {st[2]:.1f}% | **{st[3]:+.1f} pp** |")
    for mm, mname in ((6, "Czerwiec"), (7, "Lipiec"), (8, "Sierpień")):
        st = month_check_stat(city_dfs, mm, "flag_posucha", "pogodnie", 1)
        if st:
            lines.append(f"| `flag_posucha → pogodnie (+1d)` | {mname} | {st[0]:.1f} | {st[1]:.1f}% | {st[2]:.1f}% | **{st[3]:+.1f} pp** |")
    lines.append("")

    # 7. Przyjęte założenia i ograniczenia
    lines.append("## 7. Założenia metodologiczne i ograniczenia")
    lines.append("")
    lines.append("1. **Rozdział okresów:** 1993–2025 (33 lata współczesne) vs 1960–1992 (33 lata referencyjne), spójnie z `engine/3_backtest_engine.py`.")
    lines.append("2. **Korekta wielokrotnego testowania:** zastosowano dokładny test Fishera (`alternative='greater'`) i korektę Benjamini-Hochberga zarówno w ramach rodziny (`p_value_fdr_family`), jak i globalnie (`p_value_fdr_global`). Do Top 15 dopuszczono wyłącznie reguły spełniające `FDR_global < 0,05` w `≥4/6` miast.")
    lines.append("3. **Korelacja przestrzenna miast:** 6 miast Polski leży w jednym regionie synoptycznym, więc nie sumowano ich w jedną sztucznie dużą próbę (`N × 6`). Zamiast tego raportowano liczbę miast niezależnie przekraczających próg `FDR < 0,05`.")
    lines.append("4. **Brak sztucznych efektów trendu:** w rodzinach A i B progi binarne wyznaczono względem mediany/tercyli własnego okresu, a dla rodziny B podano dodatkowo korelację Spearmana po liniowym usunięciu trendu. Efekt europejskiego pojaśnienia (wzrost `shortwave_radiation_sum` z 10,20 do 10,98 MJ/m² między okresami) nie zawyża więc sztucznie zysku Lift.")
    lines.append("5. **Plik CSV (`results/nowe_przyslowia_1993_2025.csv`):** zawiera wszystkie wybrane reguły Top 15 oraz pełen ranking kandydatów istotnych ogólnopolsko (≥4/6 miast FDR_global < 0,05) i top 30 kandydatów z rodziny B do dalszej eksploracji (kolumna `w_top15`).")
    lines.append("")
    return "\n".join(lines)


def df_all_ref_mask(city_dfs: Dict[str, pd.DataFrame], y1: int, y2: int, mm: int, d1: int, d2: int) -> Tuple[float, float]:
    vals_fr, vals_t = [], []
    for g in city_dfs.values():
        m = g["year"].between(y1, y2) & (g["month"] == mm) & g["day"].between(d1, d2)
        sub = g.loc[m]
        vals_fr.append(float((sub["temperature_2m_min"] <= 0.0).mean() * 100.0))
        vals_t.append(float(sub["temperature_2m_mean"].mean()))
    return float(np.mean(vals_fr)), float(np.mean(vals_t))


def month_check_stat(
    city_dfs: Dict[str, pd.DataFrame],
    month: int,
    cond_col: str,
    target_kind: str,
    k: int,
) -> Optional[Tuple[float, float, float, float]]:
    ncs, accs, bases, lifts = [], [], [], []
    for g in city_dfs.values():
        m = (g["year"] >= P2_START) & (g["month"] == month)
        cond = g[cond_col].to_numpy(dtype=bool)
        if target_kind == "przymrozek":
            pr = g["flag_przymrozek"].astype(float).shift(-1).rolling(k, min_periods=k).sum().shift(-(k - 1)).to_numpy() >= 1.0
        else:
            pr = g["flag_pogodnie"].astype(float).shift(-1).rolling(k, min_periods=k).mean().shift(-(k - 1)).to_numpy() >= (1.0 if k == 1 else 0.5)
        vm = m.to_numpy() & ~np.isnan(pr)
        cv = cond[vm]
        pv = pr[vm]
        if cv.sum() < 5:
            continue
        nc = int(cv.sum())
        acc = float((cv & pv).sum() / nc * 100.0)
        base = float(pv.mean() * 100.0)
        ncs.append(nc)
        accs.append(acc)
        bases.append(base)
        lifts.append(acc - base)
    if not ncs:
        return None
    return float(np.mean(ncs)), float(np.mean(accs)), float(np.mean(bases)), float(np.mean(lifts))


def main() -> int:
    # Szybki test poprawności hypergeom.sf vs fisher_exact
    _, p_ref = stats.fisher_exact([[14, 2], [3, 14]], alternative="greater")
    p_fast = fisher_p_greater(14, 16, 17, 33)
    assert abs(p_ref - p_fast) < 1e-12, f"Rozbieżność testu Fishera: {p_ref} vs {p_fast}"

    if not METEO_PARQUET.exists() or not NORMS_PARQUET.exists():
        raise FileNotFoundError("Brak wymaganych plików parquet wejściowych.")

    print("Ładowanie danych meteo oraz norm WMO 1961–1990...", flush=True)
    df_all = pd.read_parquet(METEO_PARQUET)
    norms = pd.read_parquet(NORMS_PARQUET)
    df_all = df_all.sort_values(["city_slug", "date"]).reset_index(drop=True)
    df_all["season"] = df_all["month"].map(SEASON_MAP)

    city_dfs: Dict[str, pd.DataFrame] = {
        str(slug): g.sort_values("date").reset_index(drop=True)
        for slug, g in df_all.groupby("city_slug", observed=True)
    }
    print(f"Załadowano {len(city_dfs)} miast, {len(df_all):,} wierszy dobowych, {len(norms):,} wierszy norm WMO.", flush=True)

    df_a = discover_family_a(city_dfs)
    df_b, df_corr_b = discover_family_b(df_all, norms)
    df_c, df_shifts, df_sing = discover_family_c(city_dfs, df_all)

    df_tests = pd.concat([df_a, df_b, df_c], ignore_index=True)
    print(f"Łącznie testów (reguła × miasto): {len(df_tests):,}. Obliczanie korekty Benjamini-Hochberga...", flush=True)

    # Korekta BH: wewnątrz rodziny oraz globalnie (1993–2025) + porównawczo dla 1960–1992
    df_tests["p_value_fdr_family"] = np.nan
    for fam in df_tests["family"].unique():
        mask = df_tests["family"] == fam
        df_tests.loc[mask, "p_value_fdr_family"] = benjamini_hochberg(
            df_tests.loc[mask, "p_value_1993_2025"].to_numpy(dtype=float)
        )
    df_tests["p_value_fdr_global"] = benjamini_hochberg(df_tests["p_value_1993_2025"].to_numpy(dtype=float))
    df_tests["p_value_fdr_global_1960_1992"] = benjamini_hochberg(df_tests["p_value_1960_1992"].to_numpy(dtype=float))

    df_tests["istotne_p05"] = df_tests["p_value_1993_2025"] < 0.05
    df_tests["istotne_fdr05_family"] = df_tests["p_value_fdr_family"] < 0.05
    df_tests["istotne_fdr05_global"] = df_tests["p_value_fdr_global"] < 0.05
    df_tests["istotne_fdr05_1960_1992"] = df_tests["p_value_fdr_global_1960_1992"] < 0.05

    agg = aggregate_rules(df_tests)
    top15 = select_top15(agg)

    # Eksport CSV: Top 15 + wszystkie reguły ≥4/6 miast FDR_global < 0,05 + top 30 z rodziny B (wg p_med)
    top15_ids = set(top15["rule_id"])
    export_sig = agg[agg["miasta_fdr05"] >= 4].copy()
    export_b = agg[(agg["family"] == "B_miesieczna_sezonowa") & (~agg["rule_id"].isin(export_sig["rule_id"]))].sort_values(
        ["miasta_p05", "p_value_med_1993_2025", "Lift_1993_2025_pp"], ascending=[False, True, False]
    ).head(30)
    export_df = pd.concat([export_sig, export_b], ignore_index=True)
    export_df["w_top15"] = export_df["rule_id"].isin(top15_ids)
    export_df["przyslowie_pl"] = export_df["rule_id"].map(lambda rid: PROVERB_FORMULAS.get(rid, ("", ""))[0])
    export_df["uzasadnienie_fizyczne"] = export_df["rule_id"].map(lambda rid: PROVERB_FORMULAS.get(rid, ("", ""))[1])
    export_df = export_df.sort_values(
        ["w_top15", "miasta_fdr05", "Lift_1993_2025_pp"], ascending=[False, False, False]
    ).reset_index(drop=True)

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    export_df.to_csv(OUT_CSV, index=False, encoding="utf-8-sig")

    md = build_report(df_tests, agg, top15, df_corr_b, df_shifts, df_sing, city_dfs)
    OUT_MD.write_text(md, encoding="utf-8")

    print(f"\nGOTOWE!")
    print(f"  Zapisano CSV: {OUT_CSV} ({len(export_df)} wierszy, w tym {int(export_df['w_top15'].sum())} w Top 15)")
    print(f"  Zapisano MD : {OUT_MD}")
    print("\n--- PODSUMOWANIE TOP 15 ---")
    for i, (_, r) in enumerate(top15.iterrows(), 1):
        print(
            f"  {i:2d}. {r['rule_id']:38s} | {int(r['miasta_fdr05'])}/6 FDR | "
            f"Acc={r['Skutecznosc_1993_2025']:5.1f}% Base={r['Baseline_1993_2025']:5.1f}% "
            f"Lift={r['Lift_1993_2025_pp']:+5.1f}pp (P1={r['Lift_1960_1992_pp']:+5.1f}pp)"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
