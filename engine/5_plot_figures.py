#!/usr/bin/env python3
"""
Etap 5: Generowanie publikacyjnych wykresów (300 DPI, PNG + PDF [+ SVG dla EN])
na podstawie gotowych wyników analizy statystycznej polskich przysłów pogodowych (1960–2025).

Wejścia (tylko do odczytu):
  - data/backtest_results.parquet
  - data/rolling_20y_results.parquet
  - data/calibration_summary.json
  - wyniki_przyslowia_6_miast.csv

Wyjścia:
  - PL (--lang pl lub both) w katalogu figures/ (PNG 300 DPI + PDF):
      1. fig1_rolling_20y_dewaluacja.{png,pdf}
      2. fig2_regional_6_cities.{png,pdf}
      3. fig3_fdr_spatial_consistency.{png,pdf}
      4. fig4_julian_vs_gregorian.{png,pdf}
  - EN (--lang en lub both) w katalogu paper/figures/ (PNG 300 DPI + PDF + SVG):
      1. fig1_rolling_20y_devaluation.{png,pdf,svg}
      2. fig2_regional_6_cities.{png,pdf,svg}
      3. fig3_fdr_spatial_consistency.{png,pdf,svg}
      4. fig4_julian_vs_gregorian.{png,pdf,svg}
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.gridspec import GridSpec
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
BACKTEST_PARQUET = ROOT / "data" / "backtest_results.parquet"
ROLLING_PARQUET = ROOT / "data" / "rolling_20y_results.parquet"
CALIBRATION_JSON = ROOT / "data" / "calibration_summary.json"
RESULTS_CSV = ROOT / "wyniki_przyslowia_6_miast.csv"
FIG_DIR_PL = ROOT / "figures"
FIG_DIR_EN = ROOT / "paper" / "figures"

# Paleta akademicka bezpieczna dla daltonistów (inspirowana Okabe-Ito / Tol)
C_INK = "#1E293B"      # grafit / wszystkie reguły / tekst główny
C_MUTED = "#64748B"    # opisy poboczne / baseline
C_GRID = "#CBD5E1"     # delikatna siatka
C_LIGHT = "#E2E8F0"    # tła pomocnicze
C_THERM = "#C2410C"    # ceglasty — reguły termiczne / spadki
C_WIND = "#0072B2"     # niebieski — kierunek wiatru / Okres I
C_RAD = "#D97706"      # bursztynowy — radiacyjne (shortwave_radiation_sum)
C_TEAL = "#0F766E"     # morski — wzrosty / 6/6 miast FDR / poprawa juliańska
C_PURPLE = "#6D28D9"   # fioletowy — reguły krótkoterminowe / korelacje
C_SLATE_BAR = "#94A3B8"
C_PALE_BAR = "#CBD5E1"
C_KEY_POS_BG = "#ECFDF5"
C_KEY_NEG_BG = "#FEF2F2"

SOURCE_NOTE = {
    "pl": (
        "Źródło: ERA5 / Open-Meteo (1960–2025), 6 miast (Suwałki, Warszawa, Gdańsk, "
        "Wrocław, Kraków, Lublin), normy WMO 1961–1990."
    ),
    "en": (
        "Source: ERA5 / Open-Meteo daily reanalysis (1960–2025), 6 Polish cities "
        "(Suwałki, Warszawa, Gdańsk, Wrocław, Kraków, Lublin), WMO 1961–1990 normals."
    ),
}

REGION_EN = {
    "północny wschód": "Northeast",
    "południe": "South",
    "wybrzeże": "Coast",
    "wschód": "East",
    "centrum": "Central",
    "południowy zachód": "Southwest",
}

TOP15_LABELS = {
    "pl": {
        "219": "Na św. Augustyna odchodzą upały",
        "058": "Po lutym marzec — koniec zimy",
        "205": "Na Przemienienie Pańskie woda chłodna",
        "190": "Od św. Anki zimne wieczory i ranki",
        "442": "Scholastyka — mróz utyka (do Walentego)",
        "441": "Na św. Jacenty łamią się pod lodem pręty",
        "655": "Śnieg w grudniu — drugi rok taki sam",
        "445": "W św. Konrada zima nie rada",
        "135": "Przed Pankracym nie ma lata, po Bonifacym mróz odlata",
        "067": "Na św. Kazimierza zima do morza zmierza",
        "065": "Na św. Grzegorza idzie zima do morza",
        "657": "Wigilia Narodzenia = pogoda do Nowego Roku",
        "330": "Na św. Szczepana zima czasem przełamana",
        "094": "Kwiecień-plecień (zmienność temperatury)",
        "352": "Deszcz bąble na wodzie — długi deszcz",
    },
    "en": {
        "219": "St. Augustine: heat departs, chill begins",
        "058": "After February, March ends winter",
        "205": "Transfiguration: water & nights cool",
        "190": "From St. Anne's Day: cool evenings & mornings",
        "442": "St. Scholastica: frost falters before St. Valentine",
        "441": "On St. Hyacinth ice starts cracking",
        "655": "December snow foretells the same next year",
        "445": "On St. Conrad's Day winter weakens",
        "135": "No summer before St. Pancras; frost ends after Boniface",
        "067": "On St. Casimir's Day winter heads to the sea",
        "065": "On St. Gregory's Day winter goes to the sea",
        "657": "Christmas Eve weather holds until New Year",
        "330": "On St. Stephen's Day winter sometimes breaks",
        "094": "Fickle April weaves winter and summer",
        "352": "Rain making bubbles on water lasts long",
    },
}

JULIAN_LABELS = {
    "pl": {
        "287": "Św. Marcin na białym koniu jedzie",
        "065": "Św. Grzegorz — idzie zima do morza",
        "650": "Po św. Łucji pogoda → śnieg w grudniu",
        "215": "Jaki Bartłomiej, taka cała jesień",
        "055": "Św. Maciej zimę traci albo bogaci",
        "304": "Św. Klemens zimę niesie",
        "099": "Na św. Izydora chłodna pora",
        "271": "Św. Szymon i Juda — śnieg i gruda",
        "173": "MB Jagodnej deszcz → słota w lipcu",
        "107": "Św. Jerzy z pola śnieg bierzy",
        "307": "Św. Andrzej ze śniegiem → 100 dni śniegu",
        "017": "Św. Hilary mróz → sanie, nie wóz",
        "243": "Św. Michał wiatr wsch. → ostra zima",
        "174": "Nawiedzenie Panny deszcz → 40 dni słoty",
        "183": "Św. Eliasz burza → burzliwe lato",
        "322": "Św. Mikołaj — rozbestwia się zima",
        "049": "Św. Agata — wysuszy na płocie szmatę",
        "187": "Jaki Jakub przed/po południu → zima",
        "320": "Św. Barbara po lodzie, BN po wodzie",
    },
    "en": {
        "287": "St. Martin rides a white horse",
        "065": "St. Gregory: winter goes to the sea",
        "650": "Fair after St. Lucy → late-Dec. snow",
        "215": "As St. Bartholomew, so the whole autumn",
        "055": "St. Matthias loses winter or enriches it",
        "304": "St. Clement brings winter",
        "099": "On St. Isidore's Day it is often chilly",
        "271": "Sts. Simon & Jude: snow and frozen ruts",
        "173": "Rain on 2 July → wet July",
        "107": "St. George takes snow from the field",
        "307": "Snow on St. Andrew → 100 days of snow",
        "017": "Frost on St. Hilary → ready the sleigh",
        "243": "East wind on Michaelmas → harsh winter",
        "174": "Rain on Visitation → 40 days of rain",
        "183": "Thunder on St. Elijah → stormy summer",
        "322": "On St. Nicholas winter unleashes fury",
        "049": "St. Agatha dries a cloth on the fence",
        "187": "St. James morning/afternoon → winter",
        "320": "St. Barbara on ice, Christmas on water",
    },
}

JULIAN_KEY_IDS = {"287", "065", "215", "304", "320"}


def fmt_num(val: float, lang: str = "pl", dec: int = 1, signed: bool = False, suffix: str = "") -> str:
    """Formatuje liczbę zgodnie z konwencją PL (przecinek) lub EN (kropka) i typograficznym minusem."""
    if pd.isna(val):
        return "—"
    rounded = round(float(val), dec)
    if rounded == 0.0:
        rounded = 0.0  # unikamy "-0.0" / "-0,0"
    s = f"{rounded:+.{dec}f}" if signed else f"{rounded:.{dec}f}"
    if lang == "pl":
        s = s.replace(".", ",")
    s = s.replace("-", "−")
    return f"{s}{suffix}"


def configure_style() -> None:
    mpl.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["DejaVu Sans"],
            "axes.unicode_minus": True,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.edgecolor": C_INK,
            "axes.linewidth": 0.8,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.titlecolor": C_INK,
            "axes.labelcolor": C_INK,
            "axes.labelsize": 10.0,
            "axes.titlesize": 11.0,
            "xtick.color": C_INK,
            "ytick.color": C_INK,
            "xtick.labelsize": 9.0,
            "ytick.labelsize": 9.0,
            "legend.frameon": False,
            "legend.fontsize": 8.6,
            "grid.color": C_GRID,
            "grid.linestyle": "--",
            "grid.linewidth": 0.6,
            "grid.alpha": 0.65,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "svg.fonttype": "none",
        }
    )


def save_figure(fig: plt.Figure, out_dir: Path, stem: str, save_svg: bool = False) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    saved: list[Path] = []
    png_path = out_dir / f"{stem}.png"
    pdf_path = out_dir / f"{stem}.pdf"
    fig.savefig(png_path, dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.18)
    fig.savefig(pdf_path, facecolor="white", bbox_inches="tight", pad_inches=0.18)
    saved.extend([png_path, pdf_path])
    if save_svg:
        svg_path = out_dir / f"{stem}.svg"
        fig.savefig(svg_path, facecolor="white", bbox_inches="tight", pad_inches=0.18)
        saved.append(svg_path)
    plt.close(fig)
    return saved


def aggregate_proverbs(df: pd.DataFrame) -> pd.DataFrame:
    """Agregacja ogólnopolska (średnia po 6 miastach), spójna z engine/4_export_results.py."""
    return (
        df.groupby(
            [
                "id",
                "tekst",
                "typ",
                "rule_mode",
                "jednostka_N",
                "warunek_param",
                "prognoza_param",
                "warunek_operator",
                "kalendarz_julianski",
            ],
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


def plot_fig1_rolling_20y(df_bt: pd.DataFrame, df_roll: pd.DataFrame, lang: str = "pl") -> list[Path]:
    """Fig. 1: Dynamika sprawdzalności w 20-letnich oknach kroczących (1960–2025)."""
    en = lang == "en"
    meta = df_bt[["id", "city_slug", "ontology_warunek", "jednostka_N"]].drop_duplicates()
    rl = df_roll.merge(meta, on=["id", "city_slug"], how="left")
    rl = rl.dropna(subset=["Skutecznosc"]).copy()

    groups = [
        {
            "key": "rad",
            "label": "Radiation (shortwave_radiation_sum / sun & cloud)" if en else "Radiacyjne (shortwave_radiation_sum / słońce i zachm.)",
            "short": "Radiation" if en else "Radiacyjne",
            "mask": rl["warunek_param"].isin(["naslonecznienie", "zachmurzenie"])
            | rl["ontology_warunek"].isin(["pogodnie", "pochmurno"]),
            "color": C_RAD,
            "ls": "-",
            "lw": 2.3,
            "y_offset": 0.0,
        },
        {
            "key": "all",
            "label": "All rules" if en else "Wszystkie reguły",
            "short": "All rules" if en else "Wszystkie",
            "mask": pd.Series(True, index=rl.index),
            "color": C_INK,
            "ls": "-",
            "lw": 2.5,
            "y_offset": 1.15,
        },
        {
            "key": "therm",
            "label": "Thermal (temp., frost, ground frost, thaw)" if en else "Termiczne (temp., mróz, przymrozek, odwilż)",
            "short": "Thermal" if en else "Termiczne",
            "mask": rl["warunek_param"].isin(["temperatura", "mroz", "przymrozek", "odwilz"]),
            "color": C_THERM,
            "ls": "-",
            "lw": 2.2,
            "y_offset": -1.35,
        },
        {
            "key": "wind",
            "label": "Wind direction (directional)" if en else "Kierunek wiatru (directional)",
            "short": "Wind (dir.)" if en else "Wiatr (kier.)",
            "mask": rl["warunek_operator"] == "directional",
            "color": C_WIND,
            "ls": "--",
            "lw": 2.1,
            "y_offset": 0.0,
        },
    ]

    fig, ax = plt.subplots(figsize=(10.2, 5.9))

    ax.axvspan(1993, 2006.5, color="#F1F5F9", zorder=0)
    ax.axvline(1993, color=C_MUTED, linestyle=":", linewidth=1.0, zorder=1)
    ax.text(
        1993.45,
        55.0,
        "Windows fully in Period II\n(1993–2025)" if en else "Okna w całości w Okresie II\n(1993–2025)",
        fontsize=8.0,
        color=C_MUTED,
        va="top",
        ha="left",
    )

    legend_handles = []
    for g in groups:
        sub = rl[g["mask"]]
        stats = (
            sub.groupby("win_start")["Skutecznosc"]
            .agg(mean="mean", std="std", count="count")
            .sort_index()
        )
        stats["se"] = stats["std"] / np.sqrt(stats["count"])

        x = stats.index.to_numpy()
        y = stats["mean"].to_numpy()
        se = stats["se"].to_numpy()

        ax.fill_between(x, y - se, y + se, color=g["color"], alpha=0.11, linewidth=0, zorder=2)
        ax.plot(x, y, color=g["color"], linestyle=g["ls"], linewidth=g["lw"], zorder=3)
        ax.scatter([x[0], x[-1]], [y[0], y[-1]], color=g["color"], s=28, zorder=4)

        delta = y[-1] - y[0]
        n_min, n_max = int(stats["count"].min()), int(stats["count"].max())

        y_end = y[-1]
        y_lbl = y_end + g["y_offset"]
        if abs(g["y_offset"]) > 0.1:
            ax.plot([x[-1] + 0.35, x[-1] + 1.05], [y_end, y_lbl], color=g["color"], lw=0.85, zorder=4)
            tx = x[-1] + 1.2
        else:
            tx = x[-1] + 0.85

        ax.text(
            tx,
            y_lbl,
            f"{g['short']}: {fmt_num(y_end, lang, 1, suffix='%')} ({fmt_num(delta, lang, 1, signed=True, suffix=' pp')})",
            color=g["color"],
            fontsize=8.3,
            fontweight="bold",
            va="center",
            ha="left",
        )

        y0_off = 0.85 if g["key"] == "rad" else (-0.95 if g["key"] == "wind" else 0.0)
        ax.text(
            x[0] - 0.7,
            y[0] + y0_off,
            fmt_num(y[0], lang, 1, suffix="%"),
            color=g["color"],
            fontsize=7.7,
            va="center",
            ha="right",
        )

        legend_handles.append(
            Line2D(
                [0],
                [0],
                color=g["color"],
                lw=g["lw"],
                ls=g["ls"],
                label=(
                    f"{g['label']} "
                    f"(n = {n_min}–{n_max}; Δ = {fmt_num(delta, lang, 2, signed=True, suffix=' pp')})"
                ),
            )
        )

    ax.set_xlim(1956.0, 2018.2)
    ax.set_ylim(30.0, 56.0)

    tick_starts = [1960, 1965, 1970, 1975, 1980, 1985, 1990, 1995, 2000, 2006]
    ax.set_xticks(tick_starts)
    ax.set_xticklabels([f"{w}–\n{w+19}" for w in tick_starts], fontsize=8.3)
    ax.set_yticks(np.arange(30, 56, 5))
    ax.set_yticklabels([f"{t}%" for t in np.arange(30, 56, 5)])

    ax.set_xlabel("20-year rolling window (step = 1 year)" if en else "20-letnie okno kroczące (krok = 1 rok)", labelpad=8)
    ax.set_ylabel("Mean predictive accuracy (%)" if en else "Średnia sprawdzalność (%)")
    ax.yaxis.grid(True)
    ax.xaxis.grid(False)
    ax.set_axisbelow(True)

    fig.suptitle(
        "Multidecadal Accuracy of Polish Weather Proverbs in 20-Year Rolling Windows (1960–2025)"
        if en
        else "Dynamika sprawdzalności polskich przysłów w 20-letnich oknach kroczących (1960–2025)",
        fontsize=12.4 if en else 12.6,
        fontweight="bold",
        x=0.075,
        y=1.06,
        ha="left",
        color=C_INK,
    )
    ax.set_title(
        "Aggregate gains are driven by radiation rules (+15.6 pp), whereas thermal rules decline (−3.0 pp). Shaded bands = ±1 SE."
        if en
        else "Wzrost średniej ogólnej napędzają reguły radiacyjne (+15,6 pp), podczas gdy reguły termiczne słabną (−3,0 pp). Pas = ±1 SE.",
        fontsize=9.2,
        color=C_MUTED,
        loc="left",
        pad=42,
    )

    ax.legend(
        handles=legend_handles,
        loc="lower left",
        bbox_to_anchor=(0.0, 1.015),
        ncol=2,
        fontsize=7.65,
        handlelength=2.1,
        columnspacing=1.5,
        labelspacing=0.42,
        frameon=True,
        facecolor="#F8FAFC",
        edgecolor=C_LIGHT,
    )

    fig.text(
        0.075,
        -0.025,
        SOURCE_NOTE[lang]
        + (
            " Δ denotes the accuracy shift between the 2006–2025 and 1960–1979 windows."
            if en
            else " Zmiana Δ oznacza różnicę między oknem 2006–2025 a 1960–1979."
        ),
        fontsize=7.6,
        color=C_MUTED,
        ha="left",
    )

    out_dir = FIG_DIR_EN if en else FIG_DIR_PL
    stem = "fig1_rolling_20y_devaluation" if en else "fig1_rolling_20y_dewaluacja"
    return save_figure(fig, out_dir, stem, save_svg=en)


def plot_fig2_regional_6_cities(df_bt: pd.DataFrame, cal: dict, lang: str = "pl") -> list[Path]:
    """Fig. 2: Porównanie 6 miast — kalibracja św. Macieja, średni Lift i zmiana Δ%."""
    en = lang == "en"
    mac = pd.DataFrame(cal["maciej_benchmark"]).copy()
    mac = mac.sort_values("Acc_1960_1992", ascending=True).reset_index(drop=True)

    vc = df_bt[(df_bt["jednostka_N"] == "lata") & (df_bt["N_warunek"] >= 10)].copy()
    therm_mask = vc["warunek_param"].isin(["temperatura", "mroz", "przymrozek", "odwilz"])

    city_stats = (
        vc.groupby(["miasto", "region"], as_index=False)
        .agg(
            n_rules=("id", "nunique"),
            sr_lift=("Lift_pp", "mean"),
            se_lift=("Lift_pp", lambda s: s.std(ddof=1) / np.sqrt(len(s))),
            sr_delta=("Dewaluacja_Delta_pp", "mean"),
            se_delta=("Dewaluacja_Delta_pp", lambda s: s.std(ddof=1) / np.sqrt(len(s))),
            trend_20y=("Trend_20y_pp_dekada", "mean"),
            pct_fdr=("istotne_fdr05", lambda s: s.mean() * 100.0),
        )
    )
    therm_delta = (
        vc[therm_mask]
        .groupby("miasto", as_index=False)
        .agg(therm_delta=("Dewaluacja_Delta_pp", "mean"))
    )
    city_stats = city_stats.merge(therm_delta, on="miasto", how="left")

    fig = plt.figure(figsize=(10.6, 7.6))
    gs = GridSpec(2, 2, height_ratios=[1.18, 1.0], hspace=0.45, wspace=0.28)

    # --- Panel A: St. Matthias' Day (24 Feb) calibration ---
    ax_a = fig.add_subplot(gs[0, :])
    y_pos = np.arange(len(mac))
    lbl_bbox = dict(facecolor="white", edgecolor="none", pad=0.7, alpha=0.9)

    for i, r in mac.iterrows():
        x1, x2, xall, xbase = r["Acc_1960_1992"], r["Acc_1993_2025"], r["Skutecznosc"], r["Baseline"]
        if i % 2 == 1:
            ax_a.axhspan(i - 0.42, i + 0.42, color="#F8FAFC", zorder=0)

        ax_a.annotate(
            "",
            xy=(x2 + 0.9, i),
            xytext=(x1 - 0.9, i),
            arrowprops=dict(arrowstyle="-|>,head_length=0.55,head_width=0.28", color=C_SLATE_BAR, lw=2.0),
            zorder=2,
        )
        ax_a.plot([xbase, xbase], [i - 0.24, i + 0.24], color=C_MUTED, lw=1.8, zorder=2)

        ax_a.scatter(x1, i, color=C_WIND, s=78, zorder=4, edgecolors="white", linewidth=0.7)
        ax_a.scatter(x2, i, color=C_THERM, s=78, zorder=4, edgecolors="white", linewidth=0.7)
        ax_a.scatter(xall, i, color=C_INK, marker="D", s=40, zorder=5, edgecolors="white", linewidth=0.6)

        ax_a.text(x1 + 1.4, i, fmt_num(x1, lang, 1, suffix="%"), fontsize=8.0, color=C_WIND, va="center", ha="left", fontweight="bold", bbox=lbl_bbox, zorder=5)
        ax_a.text(x2 - 1.4, i, fmt_num(x2, lang, 1, suffix="%"), fontsize=8.0, color=C_THERM, va="center", ha="right", fontweight="bold", bbox=lbl_bbox, zorder=5)

        ax_a.text(
            101.0,
            i,
            f"Δ = {fmt_num(r['Delta_pp'], lang, 1, signed=True, suffix=' pp')}  |  "
            f"60–25: {fmt_num(xall, lang, 1, suffix='%')}  (N={int(r['N_warunek'])})",
            fontsize=8.2,
            color=C_INK,
            va="center",
            ha="left",
        )

    ax_a.axvline(83.0, color=C_TEAL, linestyle="--", linewidth=1.1, zorder=1, alpha=0.8)
    ax_a.text(
        83.0,
        len(mac) - 0.38,
        "Matczak et al. (2020) benchmark (~83%, Suwałki)" if en else "Benchmark Matczaka (~83%, Suwałki)",
        fontsize=7.6,
        color=C_TEAL,
        ha="center",
        va="bottom",
        fontweight="bold",
    )

    ax_a.set_yticks(y_pos)
    ax_a.set_yticklabels(
        [
            f"{r['miasto']}  ({REGION_EN.get(r['region'], r['region']) if en else r['region']})"
            for _, r in mac.iterrows()
        ],
        fontsize=9.1,
    )
    ax_a.set_xlim(15, 100)
    ax_a.set_ylim(-0.6, len(mac) - 0.15)
    ax_a.set_xticks(np.arange(20, 101, 10))
    ax_a.set_xticklabels([f"{t}%" for t in np.arange(20, 101, 10)])
    ax_a.set_xlabel(
        "St. Matthias' Day rule accuracy (24 Feb: T mean ≤ 0 °C → next 21-day mean T < 0 °C)"
        if en
        else "Sprawdzalność reguły św. Macieja (24.02: T śr. ≤ 0 °C → średnia T w kolejnych 21 dniach < 0 °C)"
    )
    ax_a.xaxis.grid(True)
    ax_a.yaxis.grid(False)
    ax_a.set_axisbelow(True)
    ax_a.set_title(
        "A. St. Matthias' Day (24 February) calibration: Period I (1960–1992) vs Period II (1993–2025)"
        if en
        else "A. Kalibracja św. Macieja (24.02): Okres I (1960–1992) vs Okres II (1993–2025)",
        loc="left",
        fontweight="bold",
        fontsize=10.6,
        pad=15,
    )

    legend_a = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor=C_WIND, markersize=7.5, label="Period I (1960–1992)" if en else "Okres I (1960–1992)"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=C_THERM, markersize=7.5, label="Period II (1993–2025)" if en else "Okres II (1993–2025)"),
        Line2D([0], [0], marker="D", color="w", markerfacecolor=C_INK, markersize=5.8, label="Overall (1960–2025)" if en else "Łącznie (1960–2025)"),
        Line2D([0], [0], color=C_MUTED, marker="|", linestyle="None", markersize=11, markeredgewidth=1.8, label="Baseline (1960–2025)"),
    ]
    ax_a.legend(handles=legend_a, loc="lower right", ncol=2, fontsize=7.9, frameon=True, facecolor="white", edgecolor=C_LIGHT)

    # --- Panel B: Mean Lift ---
    ax_b = fig.add_subplot(gs[1, 0])
    cs_lift = city_stats.sort_values("sr_lift", ascending=True).reset_index(drop=True)
    yb = np.arange(len(cs_lift))
    colors_b = [C_TEAL if c == cs_lift.iloc[-1]["miasto"] else C_WIND for c in cs_lift["miasto"]]
    ax_b.barh(yb, cs_lift["sr_lift"], color=colors_b, height=0.62, alpha=0.88, zorder=3)
    ax_b.errorbar(
        cs_lift["sr_lift"],
        yb,
        xerr=cs_lift["se_lift"],
        fmt="none",
        ecolor=C_INK,
        elinewidth=1.1,
        capsize=3,
        zorder=4,
    )
    for i, r in cs_lift.iterrows():
        ax_b.text(
            r["sr_lift"] + r["se_lift"] + 0.08,
            i,
            f"{fmt_num(r['sr_lift'], lang, 2, signed=True, suffix=' pp')}  (n={int(r['n_rules'])})",
            fontsize=7.8,
            va="center",
            ha="left",
            color=C_INK,
            fontweight="bold" if i == len(cs_lift) - 1 else "normal",
        )
    ax_b.set_yticks(yb)
    ax_b.set_yticklabels(cs_lift["miasto"], fontsize=9.0)
    ax_b.set_xlim(0, 6.0)
    ax_b.set_xlabel("Mean Lift over baseline (pp, ±1 SE)" if en else "Średni Lift ponad baseline (pp, ±1 SE)")
    ax_b.xaxis.grid(True)
    ax_b.yaxis.grid(False)
    ax_b.set_axisbelow(True)
    ax_b.set_title(
        "B. Mean Lift (calendar rules, N ≥ 10 years)" if en else "B. Średni Lift (reguły kalendarzowe, N ≥ 10 lat)",
        loc="left",
        fontweight="bold",
        fontsize=10.3,
        pad=10,
    )

    # --- Panel C: Mean Δ shift + thermal-only context ---
    ax_c = fig.add_subplot(gs[1, 1])
    cs_del = city_stats.sort_values("sr_delta", ascending=True).reset_index(drop=True)
    yc = np.arange(len(cs_del))
    ax_c.axvline(0, color=C_INK, linewidth=0.9, zorder=2)
    ax_c.barh(
        yc,
        cs_del["sr_delta"],
        color=C_TEAL,
        height=0.58,
        alpha=0.82,
        zorder=3,
        label="All calendar rules (Δ ±1 SE)" if en else "Wszystkie kalendarzowe (Δ ±1 SE)",
    )
    ax_c.errorbar(
        cs_del["sr_delta"],
        yc,
        xerr=cs_del["se_delta"],
        fmt="none",
        ecolor=C_INK,
        elinewidth=1.05,
        capsize=3,
        zorder=4,
    )
    ax_c.scatter(
        cs_del["therm_delta"],
        yc,
        color=C_THERM,
        marker="s",
        s=38,
        zorder=5,
        edgecolors="white",
        linewidth=0.6,
        label="Thermal rules only (Δ)" if en else "Tylko termiczne (Δ)",
    )
    for i, r in cs_del.iterrows():
        ax_c.text(
            r["sr_delta"] + r["se_delta"] + 0.14,
            i,
            f"{fmt_num(r['sr_delta'], lang, 2, signed=True)}",
            fontsize=7.8,
            va="center",
            ha="left",
            color=C_INK,
            fontweight="bold" if i == 0 else "normal",
        )
        ax_c.text(
            r["therm_delta"] - 0.18,
            i,
            fmt_num(r["therm_delta"], lang, 1, signed=True),
            fontsize=7.4,
            va="center",
            ha="right",
            color=C_THERM,
        )

    ax_c.set_yticks(yc)
    ax_c.set_yticklabels(cs_del["miasto"], fontsize=9.0)
    ax_c.set_xlim(-4.3, 5.75)
    ax_c.set_xlabel("Accuracy shift Δ: 1993–2025 − 1960–1992 (pp)" if en else "Zmiana Δ skuteczności: 1993–2025 − 1960–1992 (pp)")
    ax_c.xaxis.grid(True)
    ax_c.yaxis.grid(False)
    ax_c.set_axisbelow(True)
    ax_c.set_title(
        "C. Accuracy shift Δ across 6 cities (pp)" if en else "C. Zmiana sprawdzalności Δ% w 6 miastach (pp)",
        loc="left",
        fontweight="bold",
        fontsize=10.3,
        pad=10,
    )
    ax_c.legend(
        loc="upper center",
        bbox_to_anchor=(0.48, -0.24),
        ncol=2,
        fontsize=7.6,
        frameon=True,
        facecolor="white",
        edgecolor=C_LIGHT,
    )

    fig.suptitle(
        "Regional Comparison Across Six Polish Cities: St. Matthias Calibration, Lift, and Shift Δ (1960–2025)"
        if en
        else "Porównanie regionalne 6 miast Polski: kalibracja św. Macieja, Lift i zmiana Δ% (1960–2025)",
        fontsize=12.1 if en else 12.6,
        fontweight="bold",
        x=0.06,
        y=0.975,
        ha="left",
        color=C_INK,
    )
    fig.text(
        0.06,
        -0.045,
        SOURCE_NOTE[lang]
        + (
            " In Panel C, orange squares denote mean Δ for thermal rules only (declining in all six cities; steepest in Wrocław at −2.8 pp)."
            if en
            else " W panelu C kwadraty oznaczają średnią zmianę Δ samych reguł termicznych (spadek w każdym mieście; najsilniejszy we Wrocławiu: −2,8 pp)."
        ),
        fontsize=7.6,
        color=C_MUTED,
        ha="left",
    )

    out_dir = FIG_DIR_EN if en else FIG_DIR_PL
    return save_figure(fig, out_dir, "fig2_regional_6_cities", save_svg=en)


def plot_fig3_fdr_spatial(df_csv: pd.DataFrame, lang: str = "pl") -> list[Path]:
    """Fig. 3: Rozkład istotności FDR < 0.05 (0/6..6/6 miast) i Top 15 reguł ogólnopolskich (6/6)."""
    en = lang == "en"
    df_pl = aggregate_proverbs(df_csv)
    fdr_counts = df_pl["miasta_fdr05"].value_counts().reindex(range(7), fill_value=0)
    total_rules = int(fdr_counts.sum())

    top15 = (
        df_pl[df_pl["miasta_fdr05"] == 6]
        .sort_values(["Lift_pp", "Skutecznosc"], ascending=[False, False])
        .head(15)
        .copy()
        .sort_values("Lift_pp", ascending=True)
        .reset_index(drop=True)
    )

    fig = plt.figure(figsize=(14.8, 7.6))
    ax_a = fig.add_axes([0.055, 0.19, 0.215, 0.67])
    ax_b = fig.add_axes([0.520, 0.19, 0.300, 0.67])
    ax_c = fig.add_axes([0.840, 0.19, 0.130, 0.67], sharey=ax_b)

    # --- Panel A ---
    xs = np.arange(7)
    vals = fdr_counts.to_numpy()
    bar_colors = [C_PALE_BAR, C_SLATE_BAR, C_SLATE_BAR, C_SLATE_BAR, C_WIND, C_WIND, C_TEAL]
    ax_a.bar(xs, vals, color=bar_colors, width=0.68, edgecolor="white", linewidth=0.6, zorder=3)

    for x, v in zip(xs, vals):
        pct = v / total_rules * 100.0
        lbl = f"{v}\n({fmt_num(pct, lang, 1, suffix='%')})" if x in (0, 6) else f"{v}"
        ax_a.text(x, v + 7, lbl, ha="center", va="bottom", fontsize=7.8, color=C_INK, fontweight="bold" if x in (0, 6) else "normal")

    ax_a.set_xticks(xs)
    ax_a.set_xticklabels([f"{k}/6" for k in xs], fontsize=8.5)
    ax_a.set_ylim(0, 462)
    ax_a.set_xlabel("Cities reaching FDR q < 0.05" if en else "Liczba miast z istotnością (q < 0,05)")
    ax_a.set_ylabel("Number of proverbs (N = 501)" if en else "Liczba przysłów (N = 501)")
    ax_a.yaxis.grid(True)
    ax_a.xaxis.grid(False)
    ax_a.set_axisbelow(True)
    ax_a.set_title(
        "A. Spatial consistency\n(Benjamini–Hochberg FDR < 0.05)"
        if en
        else "A. Spójność przestrzenna\n(FDR Benjamini-Hochberga < 0,05)",
        loc="left",
        fontweight="bold",
        fontsize=10.4,
        pad=11,
    )

    ax_in = ax_a.inset_axes([0.23, 0.34, 0.74, 0.54])
    x_in = np.arange(1, 7)
    v_in = vals[1:]
    ax_in.bar(x_in, v_in, color=bar_colors[1:], width=0.66, edgecolor="white", linewidth=0.5, zorder=3)
    for x, v in zip(x_in, v_in):
        ax_in.text(x, v + 1.3, f"{v}", ha="center", va="bottom", fontsize=7.8, fontweight="bold" if x == 6 else "normal", color=C_INK)
    ax_in.set_xticks(x_in)
    ax_in.set_xticklabels([f"{k}/6" for k in x_in], fontsize=7.6)
    ax_in.set_ylim(0, 52)
    ax_in.set_yticks([0, 20, 40])
    ax_in.tick_params(axis="y", labelsize=7.4)
    ax_in.yaxis.grid(True, linestyle=":", alpha=0.6)
    ax_in.set_axisbelow(True)
    ax_in.set_facecolor("#F8FAFC")
    for spine in ax_in.spines.values():
        spine.set_visible(True)
        spine.set_color(C_SLATE_BAR)
        spine.set_linewidth(0.75)
    ax_in.set_title("Zoom: 1/6–6/6 cities (n = 102)" if en else "Powiększenie: 1/6–6/6 miast (n = 102)", fontsize=7.6, color=C_INK, pad=4, fontweight="bold")

    leg_a = [
        mpatches.Patch(color=C_TEAL, label="6/6 cities (n = 42)" if en else "6/6 miast (n = 42)"),
        mpatches.Patch(color=C_WIND, label="4–5/6 cities (n = 19)" if en else "4–5/6 miast (n = 19)"),
        mpatches.Patch(color=C_SLATE_BAR, label="1–3/6 cities (n = 41)" if en else "1–3/6 miast (n = 41)"),
        mpatches.Patch(color=C_PALE_BAR, label="0/6 cities (n = 399)" if en else "0/6 miast (n = 399)"),
    ]
    ax_a.legend(
        handles=leg_a,
        loc="upper center",
        bbox_to_anchor=(0.48, -0.13),
        ncol=2,
        fontsize=7.6,
        frameon=True,
        facecolor="white",
        edgecolor=C_LIGHT,
    )

    # --- Panel B ---
    y_t = np.arange(len(top15))
    mode_colors = {
        "kalendarzowa_bezwarunkowa": C_WIND,
        "warunkowa": C_TEAL,
        "korelacja_zgodnosci": C_RAD,
        "krotkoterminowa": C_PURPLE,
    }
    mode_labels = (
        {
            "kalendarzowa_bezwarunkowa": "Unconditional calendar",
            "warunkowa": "Conditional",
            "korelacja_zgodnosci": "Concordance",
            "krotkoterminowa": "Short-term",
        }
        if en
        else {
            "kalendarzowa_bezwarunkowa": "Kalendarzowa bezwar.",
            "warunkowa": "Warunkowa",
            "korelacja_zgodnosci": "Korelacja zgodności",
            "krotkoterminowa": "Krótkoterminowa",
        }
    )

    b_colors = [mode_colors.get(m, C_INK) for m in top15["rule_mode"]]
    ax_b.barh(y_t, top15["Lift_pp"], color=b_colors, height=0.66, alpha=0.90, zorder=3)

    base_word = "base" if en else "baz."
    for i, r in top15.iterrows():
        if i % 2 == 1:
            ax_b.axhspan(i - 0.48, i + 0.48, color="#F8FAFC", zorder=0)
        ax_b.text(
            r["Lift_pp"] + 1.2,
            i,
            f"{fmt_num(r['Lift_pp'], lang, 1, signed=True, suffix=' pp')}  ({fmt_num(r['Skutecznosc'], lang, 1, suffix='%')}, {base_word} {fmt_num(r['Baseline'], lang, 1, suffix='%')})",
            va="center",
            ha="left",
            fontsize=7.35,
            color=C_INK,
        )

    y_labels = [f"[{r['id']}] {TOP15_LABELS[lang].get(r['id'], r['tekst'][:38])}" for _, r in top15.iterrows()]
    ax_b.set_yticks(y_t)
    ax_b.set_yticklabels(y_labels, fontsize=8.0)
    ax_b.set_ylim(-0.6, len(top15) - 0.4)
    ax_b.set_xlim(0, 114)
    ax_b.set_xlabel("Mean Lift over baseline (pp, 6-city average)" if en else "Średni Lift ponad baseline (pp, średnia z 6 miast)")
    ax_b.xaxis.grid(True)
    ax_b.yaxis.grid(False)
    ax_b.set_axisbelow(True)
    ax_b.set_title(
        "B. Top 15 nationwide rules\n(6/6 cities FDR < 0.05, ranked by Lift)"
        if en
        else "B. Top 15 reguł ogólnopolskich\n(6/6 miast FDR < 0,05, wg Lift)",
        loc="left",
        fontweight="bold",
        fontsize=10.4,
        pad=11,
    )

    present_modes = [m for m in mode_colors if m in set(top15["rule_mode"])]
    leg_b = [mpatches.Patch(color=mode_colors[m], alpha=0.9, label=mode_labels[m]) for m in present_modes]
    ax_b.legend(
        handles=leg_b,
        loc="upper center",
        bbox_to_anchor=(0.45, -0.13),
        ncol=2,
        fontsize=7.6,
        frameon=True,
        facecolor="white",
        edgecolor=C_LIGHT,
        title="Rule mode" if en else "Tryb reguły",
        title_fontsize=7.7,
    )

    # --- Panel C ---
    ax_c.axvline(0, color=C_INK, linewidth=0.9, zorder=2)

    for i, r in top15.iterrows():
        if i % 2 == 1:
            ax_c.axhspan(i - 0.48, i + 0.48, color="#F8FAFC", zorder=0)
        d = r["Dewaluacja_Delta_pp"]
        col = C_THERM if d < -0.05 else (C_TEAL if d > 0.05 else C_MUTED)
        ax_c.plot([0, d], [i, i], color=col, linewidth=2.2, zorder=3)
        ax_c.scatter([d], [i], color=col, s=34, zorder=4, edgecolors="white", linewidth=0.5)
        if d >= 0:
            ax_c.text(d + 0.9, i, fmt_num(d, lang, 1, signed=True), va="center", ha="left", fontsize=7.5, color=col, fontweight="bold" if abs(d) >= 10 else "normal")
        else:
            ax_c.text(d - 0.9, i, fmt_num(d, lang, 1, signed=True), va="center", ha="right", fontsize=7.5, color=col, fontweight="bold" if abs(d) >= 10 else "normal")

    ax_c.set_xlim(-13, 28)
    ax_c.set_xticks([-10, 0, 10, 20])
    ax_c.set_xticklabels(["−10", "0", "+10", "+20"])
    ax_c.tick_params(axis="y", left=False, labelleft=False)
    ax_c.spines["left"].set_visible(False)
    ax_c.set_xlabel("Δ (pp)\n1993–2025 vs 1960–1992")
    ax_c.xaxis.grid(True)
    ax_c.yaxis.grid(False)
    ax_c.set_axisbelow(True)
    ax_c.set_title(
        "C. Shift Δ\n(pp)" if en else "C. Zmiana Δ\n(pp)",
        loc="left",
        fontweight="bold",
        fontsize=10.4,
        pad=11,
    )

    fig.suptitle(
        "Benjamini–Hochberg FDR Significance (q < 0.05) and Top 15 Nationwide Polish Weather Proverbs"
        if en
        else "Istotność statystyczna po korekcie Benjamini-Hochberga (FDR < 0,05) i Top 15 reguł ogólnopolskich",
        fontsize=12.8 if en else 13.0,
        fontweight="bold",
        x=0.055,
        y=0.96,
        ha="left",
        color=C_INK,
    )
    fig.text(
        0.055,
        0.015,
        SOURCE_NOTE[lang]
        + (
            " FDR correction covered all 3,006 pairs (501 rules × 6 cities); 408 pairs (13.6%) achieved q < 0.05. Full Polish/English proverb texts in paper/figures/README_figures_en.md."
            if en
            else " Korekta FDR objęła wszystkie 3 006 par (501 reguł × 6 miast); 408 par (13,6%) osiągnęło q < 0,05. Pełne brzmienie przysłów w figures/README_figury.md."
        ),
        fontsize=7.7,
        color=C_MUTED,
        ha="left",
    )

    out_dir = FIG_DIR_EN if en else FIG_DIR_PL
    return save_figure(fig, out_dir, "fig3_fdr_spatial_consistency", save_svg=en)


def plot_fig4_julian_vs_gregorian(df_csv: pd.DataFrame, lang: str = "pl") -> list[Path]:
    """Fig. 4: Efekt przesunięcia kalendarza juliańskiego (+10 dni) w Okresie I (1960–1992) i 1960–2025."""
    en = lang == "en"
    df_pl = aggregate_proverbs(df_csv)
    jul = df_pl[df_pl["kalendarz_julianski"]].dropna(subset=["Skutecznosc_julianski"]).copy()
    jul["d_all"] = jul["Skutecznosc_julianski"] - jul["Skutecznosc"]
    jul["d_p1"] = jul["Skutecznosc_julianski_1960_1992"] - jul["Acc_1960_1992"]
    jul = jul.sort_values("d_all", ascending=True).reset_index(drop=True)

    mean_p1 = float(jul["d_p1"].mean())
    mean_all = float(jul["d_all"].mean())

    fig, (ax_a, ax_b) = plt.subplots(1, 2, figsize=(11.8, 7.8), sharey=True)
    plt.subplots_adjust(wspace=0.10, top=0.835, bottom=0.125)

    ys = np.arange(len(jul))
    panels = [
        (ax_a, "d_p1", "Acc_1960_1992", "Skutecznosc_julianski_1960_1992", mean_p1, "A. Period I (1960–1992)" if en else "A. Okres I (1960–1992)"),
        (ax_b, "d_all", "Skutecznosc", "Skutecznosc_julianski", mean_all, "B. Full period (1960–2025)" if en else "B. Cały okres (1960–2025)"),
    ]

    mean_prefix = "Mean" if en else "Śr."
    for ax, dcol, gcol, jcol, mean_val, title in panels:
        for i, r in jul.iterrows():
            is_key = r["id"] in JULIAN_KEY_IDS
            d = r[dcol]
            if is_key:
                bg = C_KEY_POS_BG if d > 0 else C_KEY_NEG_BG
                ax.axhspan(i - 0.44, i + 0.44, color=bg, zorder=0)
            elif i % 2 == 1:
                ax.axhspan(i - 0.44, i + 0.44, color="#F8FAFC", zorder=0)

            col = C_TEAL if d > 0.05 else (C_THERM if d < -0.05 else C_MUTED)
            ax.barh(i, d, color=col, height=0.58 if not is_key else 0.64, alpha=0.92 if is_key else 0.72, zorder=3)

            pair_str = f"({fmt_num(r[gcol], lang, 0)}→{fmt_num(r[jcol], lang, 0)}%)"
            if d > 0.05 or (abs(d) <= 0.05 and dcol == "d_all"):
                ax.text(
                    d + 0.65,
                    i,
                    f"{fmt_num(d, lang, 1, signed=True)}  {pair_str}",
                    va="center",
                    ha="left",
                    fontsize=7.15,
                    color=C_INK,
                    fontweight="bold" if is_key else "normal",
                )
            else:
                ax.text(
                    d - 0.65,
                    i,
                    f"{pair_str}  {fmt_num(d, lang, 1, signed=True)}",
                    va="center",
                    ha="right",
                    fontsize=7.15,
                    color=C_INK,
                    fontweight="bold" if is_key else "normal",
                )

        ax.axvline(0, color=C_INK, linewidth=0.95, zorder=2)
        ax.axvline(mean_val, color=C_WIND, linestyle="--", linewidth=1.25, zorder=4)
        ax.text(
            mean_val + 0.55,
            len(jul) - 0.25,
            f"{mean_prefix} {fmt_num(mean_val, lang, 2, signed=True, suffix=' pp')}",
            color=C_WIND,
            fontsize=7.9,
            fontweight="bold",
            va="bottom",
            ha="left",
        )

        ax.set_xlim(-32.0, 31.5)
        ax.set_xticks([-20, -10, 0, 10, 20])
        ax.set_xticklabels(["−20", "−10", "0", "+10", "+20"])
        ax.set_xlabel(
            "Accuracy difference: Julian (+10 days) − Gregorian (pp)"
            if en
            else "Różnica: kalendarz juliański (+10 dni) − gregoriański (pp)"
        )
        ax.xaxis.grid(True)
        ax.yaxis.grid(False)
        ax.set_axisbelow(True)
        ax.set_title(title, loc="left", fontweight="bold", fontsize=10.6, pad=18)

    y_labels = [f"[{r['id']}] {JULIAN_LABELS[lang].get(r['id'], r['tekst'][:38])}" for _, r in jul.iterrows()]
    ax_a.set_yticks(ys)
    ax_a.set_yticklabels(y_labels, fontsize=8.1)
    ax_a.set_ylim(-0.65, len(jul) + 0.22)
    for tick, (_, r) in zip(ax_a.get_yticklabels(), jul.iterrows()):
        if r["id"] in JULIAN_KEY_IDS:
            tick.set_fontweight("bold")
            tick.set_color(C_TEAL if r["d_all"] > 0 else C_THERM)

    ax_b.tick_params(axis="y", left=False, labelleft=False)
    ax_b.spines["left"].set_visible(False)

    leg_handles = [
        mpatches.Patch(color=C_TEAL, alpha=0.88, label="Higher accuracy under +10-day shift (Δ > 0)" if en else "Wyższa sprawdzalność po przesunięciu +10 dni (Δ > 0)"),
        mpatches.Patch(color=C_THERM, alpha=0.88, label="Lower accuracy under +10-day shift (Δ < 0)" if en else "Niższa sprawdzalność po przesunięciu +10 dni (Δ < 0)"),
        Line2D([0], [0], color=C_WIND, lw=1.25, ls="--", label="Mean across 19 proverbs" if en else "Średnia dla 19 przysłów"),
    ]
    fig.legend(
        handles=leg_handles,
        loc="lower center",
        bbox_to_anchor=(0.54, 0.015),
        ncol=3,
        fontsize=8.2,
        frameon=False,
    )

    fig.suptitle(
        "Effect of the +10-Day Julian Calendar Shift Across 19 Historically Flagged Proverbs"
        if en
        else "Efekt przesunięcia kalendarza juliańskiego (+10 dni) dla 19 przysłów historycznych",
        fontsize=12.6,
        fontweight="bold",
        x=0.05,
        y=0.968,
        ha="left",
        color=C_INK,
    )
    fig.text(
        0.05,
        0.928,
        "Highlighted reference cases: St. Martin, St. Gregory, St. Bartholomew, St. Clement (gain) vs St. Barbara (loss). Parentheses: Greg.%→Jul.%."
        if en
        else "Wyróżniono przypadki referencyjne: św. Marcin, św. Grzegorz, św. Bartłomiej, św. Klemens (zysk) vs św. Barbara (strata). W nawiasach: Greg.%→Jul.%.",
        fontsize=8.9 if en else 9.0,
        color=C_MUTED,
        ha="left",
    )
    fig.text(
        0.05,
        -0.025,
        SOURCE_NOTE[lang]
        + (
            " Six-city means covering all 19 rules flagged with kalendarz_julianski = True."
            if en
            else " Średnia dla 6 miast; zbiór obejmuje wszystkie 19 reguł oznaczonych flagą kalendarz_julianski = True."
        ),
        fontsize=7.6,
        color=C_MUTED,
        ha="left",
    )

    out_dir = FIG_DIR_EN if en else FIG_DIR_PL
    return save_figure(fig, out_dir, "fig4_julian_vs_gregorian", save_svg=en)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generuje wykresy publikacyjne PL i/lub EN.")
    parser.add_argument(
        "--lang",
        choices=["pl", "en", "both"],
        default="both",
        help="Wersja językowa: pl (figures/), en (paper/figures/), both (domyślnie).",
    )
    args = parser.parse_args()

    configure_style()

    df_bt = pd.read_parquet(BACKTEST_PARQUET)
    df_roll = pd.read_parquet(ROLLING_PARQUET)
    df_csv = pd.read_csv(RESULTS_CSV, dtype={"id": str})
    with CALIBRATION_JSON.open("r", encoding="utf-8") as f:
        cal = json.load(f)

    langs = ["pl", "en"] if args.lang == "both" else [args.lang]
    for lang in langs:
        outputs: list[Path] = []
        outputs.extend(plot_fig1_rolling_20y(df_bt, df_roll, lang=lang))
        outputs.extend(plot_fig2_regional_6_cities(df_bt, cal, lang=lang))
        outputs.extend(plot_fig3_fdr_spatial(df_csv, lang=lang))
        outputs.extend(plot_fig4_julian_vs_gregorian(df_csv, lang=lang))

        print(f"Wygenerowano wykresy [{lang.upper()}]:")
        for p in outputs:
            print(f"  - {p.relative_to(ROOT)} ({p.stat().st_size / 1024:.0f} KB)")

    return 0


if __name__ == "__main__":
    sys.exit(main())
