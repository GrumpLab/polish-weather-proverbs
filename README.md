# Empirical Verification of Polish Weather Proverbs (1960–2025)

**Reproducibility package** for the manuscript *"Empirical Verification of Polish Weather Proverbs (1960–2025): Frost Signal Erosion, Global Brightening Artifacts, and Robustness of Wind Advection Rules"* (prepared for *International Journal of Climatology* / *Przegląd Geofizyczny*).

---

## Key Findings

- **Corpus & formal ontology:** 688 unique Polish weather proverbs curated and deduplicated, yielding **501 operational rules (72.8%)** formalized through `METEO_ONTOLOGY` (10 Boolean meteorological indicators) and local **WMO 1961–1990** percentile normals (circular ±3-day DOY window).
- **ERA5 dataset (1960–2025):** 144,642 gap-free daily records across six cities spanning Poland's continentality gradient (**Suwałki, Lublin, Kraków, Warszawa, Wrocław, Gdańsk**; Open-Meteo Archive API / ECMWF ERA5).
- **Calibration benchmark:** Reproduces **83.3%** accuracy for St. Matthias' Day (24 February) in Suwałki (`N = 42`, lift `+22.7 pp`), matching Matczak et al. (2020), while documenting a decline in every city between 1960–1992 and 1993–2025 (`−18.4` to `−33.3 pp`).
- **Multiple-testing rigor:** Across 3,006 proverb–city pairs, **408 pairs (13.6%)** survive Benjamini–Hochberg `FDR < 0.05`; **61 proverbs (12.2%)** are significant in ≥ 4/6 cities (42 in 6/6), while **399 (79.6%)** show no skill anywhere.
- **Divergent climate responses:**
  - *Thermal & frost rules:* decline in all six cities (`Δ = −0.91 pp`; frost/ground-frost `−2.72 pp`, steepest in Wrocław at `−2.78 pp`) under `+1.21°C` annual warming (`+1.65°C` in DJF).
  - *Radiation / sunshine rules:* surge `+13.62 pp` (only `5.3%` FDR < 0.05), driven by post-1980s European *global brightening* (`+7.6%` annual and `+9.2%` April–August ERA5 shortwave radiation relative to 1961–1990).
  - *Short-term wind-direction rules:* remain significant in 6/6 cities with virtually zero drift (`Δ = +0.36 pp`, `+0.08 pp/decade`, `75.0%` FDR < 0.05) due to stationary wind-rose frequencies (`< 1.0 pp` shifts).
  - *Julian shift (+10 days):* improves 19 historically flagged proverbs by `+0.95 pp` overall (`+1.05 pp` in 1960–1992), with strong rule-to-rule divergence.
- **Data-driven discovery (1993–2025):** A systematic scan of **47,011 candidate tests** (`8,324` rules) identifies **959** robust short-term synoptic rules and **51** turning-point rules (`≥ 4/6` cities `FDR_global < 0.05`)—including a 12-day earlier *"new St. Matthias"* on **12 February** (`+34.7 pp` lift, 6/6 cities), a `−16.5`-day advance in thermal spring onset, and a `−10.0`-day advance in last spring frost (mid-May *Ice Saints* frost risk dropping to `0.1%`)—alongside **zero** significant monthly-to-seasonal binary rules.

---

## Repository Structure

```text
├── paper/
│   ├── manuscript_ijoc_en.md        # Full English manuscript (International Journal of Climatology)
│   ├── artykul_przyslowia_pogodowe.md  # Full Polish manuscript (Przegląd Geofizyczny)
│   └── figures/                     # English publication figures (300 DPI PNG, PDF, SVG) + captions
├── figures/                         # Polish publication figures (300 DPI PNG, PDF) + captions
├── engine/
│   ├── 1_preprocess.py              # ERA5 preprocessing, 8-sector wind rose, WMO 1961–1990 normals
│   ├── 2_parse_proverbs.py          # Operational parser & METEO_ONTOLOGY mapping (688 → 501 rules)
│   ├── 3_backtest_engine.py         # Vectorized backtest, Fisher/binomial + BH-FDR, 20y rolling, Julian
│   ├── 4_export_results.py          # Spatial validation tables & diagnostic reports
│   ├── 5_plot_figures.py            # Publication figure generator (PL & EN)
│   ├── 6_discover_new_proverbs.py   # 1993–2025 systematic rule-discovery scan (47,011 tests)
│   └── run_all.py                   # Pipeline runner (steps 1–4)
├── scripts/
│   ├── fetch_weather.py             # Downloads ERA5 daily series (1960–2025) from Open-Meteo Archive API
│   └── validate_db.py               # Corpus schema validator & deduplicator
├── data/
│   ├── przyslowia.json / .csv       # Curated corpus of 688 Polish weather proverbs
│   ├── normy_wmo_1961_1990.parquet  # Local WMO 1961–1990 percentile normals per city & DOY
│   ├── backtest_results.parquet     # Full 3,006 proverb–city backtest matrix
│   ├── rolling_20y_results.parquet  # 47 overlapping 20-year rolling windows (1960–2025)
│   └── calibration_summary.json     # Matczak et al. (2020) benchmark calibration results
├── results/
│   ├── wyniki.csv / wyniki_polska.csv       # Full and national-mean CSV tables
│   ├── raport_statystyczny.md               # Statistical diagnostic summary
│   └── nowe_przyslowia_1993_2025.{csv,md}   # Data-driven 1993–2025 discovery outputs
├── reguly_skalibrowane.json         # Formalized 501 operational rules
├── wyniki_przyslowia_6_miast.csv    # Main 3,006-row verification matrix
├── tabela_operacjonalizacji.md      # METEO_ONTOLOGY formal specification
├── kalibracja_i_wyniki.md           # Main calibration & results report
├── RAPORT.md                        # Proverb corpus coverage & source summary
├── requirements.txt                 # Python dependencies
├── CITATION.cff                     # Citation metadata (GitHub / Zenodo)
└── LICENSE                          # MIT (code) / CC-BY 4.0 (data, figures, text)
```

---

## Reproducing the Analysis

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 1. Fetch daily ERA5 series (1960–2025) from Open-Meteo Archive API (~11 MB)
python3 scripts/fetch_weather.py

# 2. Run preprocessing, parsing, backtest, and export (generates all tables & parquets)
python3 engine/run_all.py

# 3. Generate publication figures (Polish and English)
python3 engine/5_plot_figures.py
python3 engine/5_plot_figures.py --lang en

# 4. Run systematic 1993–2025 modern rule discovery (47,011 tests)
python3 engine/6_discover_new_proverbs.py
```

*Note:* Raw ERA5 CSV caches (`data/weather_cache/`) and the merged daily parquet (`meteo_6_miast_1960_2025.parquet`) are excluded from Git to keep the repository lightweight; both are reproduced deterministically by steps 1–2 above.

---

## Data Sources & Attribution

- **Meteorological data:** Open-Meteo Archive API (Zippenfenig, 2023) serving ECMWF ERA5 global reanalysis (Hersbach et al., 2020), 1960–2025.
- **Historical proverb sources:** Public-domain archival collections (including Brzozowski, 1896; Kolberg, 1885 via Polona / National Library of Poland), Polish Wikiquote, Polish Wiktionary, and curated proverb compilations.

## License

- **Code (`engine/`, `scripts/`):** MIT License (see [`LICENSE`](LICENSE)).
- **Curated datasets, figures, and manuscripts (`data/`, `results/`, `figures/`, `paper/`):** Creative Commons Attribution 4.0 International (CC-BY 4.0).

---

*Polskie podsumowanie:* Repozytorium zawiera kompletny pakiet odtwarzalności badań nad 688 polskimi przysłowiami pogodowymi (501 reguł operacyjnych) na danych dobowych ERA5 (1960–2025) dla 6 miast Polski oraz systematycznym skanem 47 011 współczesnych hipotez (1993–2025). Pełny manuskrypt polski znajduje się w [`paper/artykul_przyslowia_pogodowe.md`](paper/artykul_przyslowia_pogodowe.md), a wersja anglojęzyczna pod *International Journal of Climatology* w [`paper/manuscript_ijoc_en.md`](paper/manuscript_ijoc_en.md).
