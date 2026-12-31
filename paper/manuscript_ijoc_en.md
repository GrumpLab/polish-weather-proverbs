# Empirical Verification of Polish Weather Proverbs (1960–2025): Frost Signal Erosion, Global Brightening Artifacts, and Robustness of Wind Advection Rules

**Author:** Radosław D. Ostrowski  
**Affiliation:** Theological Seminary of the Old Catholic Church of the Eastern and Western Rite in Bulgaria (Rector); M.A., Faculty of Journalism and Political Science, University of Warsaw  
**Corresponding author / ORCID iD:** *[corresponding email and ORCID iD to be inserted prior to submission]*  
**Running head:** Empirical Verification of Polish Weather Proverbs (1960–2025)  
**Target journal:** *International Journal of Climatology* (Royal Meteorological Society / Wiley)  
**Article type:** Research Article (Free Format submission compliant with RMetS/Wiley Author Guidelines)  
**Date:** December 2026

---

## Abstract

Traditional weather proverbs encode pre-instrumental conditional rules linking calendar dates or atmospheric cues to subsequent weather. We evaluated 501 operational rules from 688 Polish proverbs against daily ERA5 reanalysis records (Open-Meteo Archive API, 1960–2025; 144,642 city-days, zero missing values) across six cities spanning Poland's continentality gradient (Suwałki, Lublin, Kraków, Warszawa, Wrocław, Gdańsk). Archaic descriptors were formalized into ten Boolean indicators (`METEO_ONTOLOGY`), relative terms were referenced to local World Meteorological Organization (WMO) 1961–1990 percentile normals (±3-day window), and 3,006 proverb–city pairs were tested with one-sided Fisher's exact or binomial tests under Benjamini–Hochberg false discovery rate (FDR) control.

The St. Matthias' Day (24 February) benchmark reached 83.3% accuracy in Suwałki (N = 42, lift +22.7 pp), reproducing Matczak et al. (2020), yet declined in all six cities between 1960–1992 and 1993–2025 (−18.4 to −33.3 pp). Overall, 408 pairs (13.6%) survived FDR < 0.05; 61 proverbs (12.2%) were significant in ≥ 4/6 cities (42 in 6/6), while 399 (79.6%) showed no skill. Under +1.21°C annual warming (+1.65°C in December–February), thermal proverbs declined (−0.91 pp; frost/ground-frost −2.72 pp; Wrocław −2.78 pp), whereas radiation rules jumped +13.62 pp (only 5.3% FDR < 0.05) due to European global brightening (+7.6% annual, +9.2% April–August shortwave radiation). Short-term wind-direction rules held 6/6 significance with negligible drift (+0.36 pp; 75.0% FDR), reflecting stationary wind-sector frequencies (< 1.0 pp shifts). A +10-day Julian shift across 19 proverbs added +0.95 pp overall (+1.05 pp in 1960–1992). Finally, a systematic 1993–2025 discovery scan (47,011 tests across 8,324 candidate rules) found 959 robust short-term synoptic rules and 51 turning-point rules (≥ 4/6 cities FDR < 0.05)—including a 12-day earlier "new St. Matthias" on 12 February (+34.7 pp lift, 6/6) alongside a −16.5-day spring onset and −10.0-day last-frost advance—but zero significant monthly-to-seasonal binary rules.

**Keywords:** weather lore, weather proverbs, ERA5 reanalysis, climate change, global brightening, wind advection, Julian calendar, Poland

---

## 1. Introduction

Weather proverbs preserve pre-instrumental conditional rules (*if event A occurs in time window t₁, then event B follows in window t₂*) accumulated by agrarian communities long before instrumental meteorological networks existed (Inwards, 1893/2014). Some proverbs capture genuine synoptic relationships, airflow-type persistence, or seasonal thermal inertia; others reflect geographic transplantation, seasonal base-rate shifts, or confirmation bias. Separating physical forecast skill from chance requires formal operationalization of archaic vocabulary, comparison against local climatological baselines, and rigorous multiple-testing control.

Climatological scrutiny of folk weather lore has deep roots in European and global meteorology. Classic synoptic studies linked calendar-bound sayings (*Bauernregeln*, saint-day spells) to recurring annual singularities (*Witterungsregelfälle*) across Central Europe and the British Isles (Flohn and Hess, 1949; Lamb, 1950; Bissolli and Schönwiese, 1991). Subsequent statistical re-examinations, however, showed that prominent calendar singularities such as the North American January Thaw can behave as statistical phantoms (Godfrey et al., 2002), and that popular spring-onset lore such as Groundhog Day performs no better than chance across broad continental networks (Ross et al., 2021). Conversely, rigorous empirical studies have also demonstrated that specific traditional environmental indicators—such as Andean Pleiades visibility linked to El Niño (Orlove et al., 2000) or East African multi-indicator seasonal cues (Radeny et al., 2019)—can encode real atmospheric signals while facing growing pressure from anthropogenic climate change. In Central Europe, recent phenological and instrumental analyses of the mid-May "Ice Saints" (*Eisheilige*) singularity documented weakening late-spring frost fidelity under warming (Škvareninová et al., 2022).

For Poland specifically, Matczak et al. (2020) conducted the first widely cited quantitative evaluation of temperature-related proverbs across 20 stations (1951–2012). They reported low average accuracy for calendar-based temperature proverbs (~25%), a decline in accuracy during the second half of the observational record, and higher winter-rule accuracy in northeastern Poland (including ~83% for St. Matthias' Day in Suwałki and ~66% for the 17 March transition rule). Those results pointed toward an eastern origin for parts of the Polish proverb repertoire and indicated erosion of folk meteorological knowledge under recent warming. However, previous work did not simultaneously assess a comprehensive multi-variable corpus exceeding 500 rules—encompassing wind direction, precipitation, solar radiation, and short-term synoptic cues—within a formal ontology anchored to WMO percentile normals and controlled for false discovery rates through 2025.

This study evaluates 501 operational Polish weather proverbs across six cities spanning Poland's maritime-to-continental gradient (1960–2025) and tests three hypotheses:

1. **H1 (Warming-driven erosion):** The predictive accuracy of calendar-based thermal proverbs—particularly frost and ground-frost rules—declines between 1960–1992 and 1993–2025 owing to winter warming and reduced frequency of cold-threshold conditions.
2. **H2 (Julian calendar effect):** Traditional saint-day proverbs flagged as pre-Gregorian achieve higher accuracy when shifted by +10 days (accounting for the 1582 Gregorian reform), particularly during the cooler 1960–1992 reference half.
3. **H3 (Robustness of wind-advection rules):** Rules based on wind direction (8-sector wind rose) exhibit greater multidecadal stability than thermal rules because advective links between airflow direction, cloudiness, temperature, and precipitation are governed by fixed continental–oceanic geometry.

We also examine radiation and sunshine proverbs in the context of European *global brightening* following the 1980s (Wild et al., 2005; Wild, 2009; Bartoszek et al., 2021), testing whether apparent gains in summer sunshine proverbs reflect genuine skill or baseline non-stationarity. Finally, moving beyond retrospective verification, we conduct a systematic data-driven scan of the 1993–2025 climate (`47,011` hypothesis tests) to identify whether new, statistically robust "modern weather proverbs" and shifted calendar turning points have emerged under contemporary Polish climate conditions.

---

## 2. Data and Methods

### 2.1. Study area and six-city continentality gradient

Six cities were selected to span Poland's west–east continentality gradient and north–south climatic contrast (Table 1). Under the WMO 1961–1990 reference normal, annual mean temperature amplitude (July minus January) peaks in northeastern Suwałki (22.18 K) and eastern Lublin (22.04 K), and reaches its minimum in coastal Gdańsk (19.33 K) and southwestern Wrocław (20.27 K).

**Table 1.** Geographic coordinates and ERA5 climatological characteristics of the six study cities (WMO 1961–1990 normals and changes between 1960–1992 and 1993–2025).

| City | Region | Coordinates | T mean (1961–1990) | Jan / Jul T | Annual amp. | Annual precip. | Mean SW rad. | ΔT annual | ΔT DJF | ΔSW annual |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Suwałki** | Northeast | 54.11°N, 22.93°E | 6.39°C | −5.26 / 16.92°C | 22.18 K | 678 mm | 9.68 MJ m⁻² d⁻¹ | +1.15 K | +1.61 K | +8.1% |
| **Lublin** | East | 51.25°N, 22.57°E | 7.76°C | −4.05 / 17.98°C | 22.04 K | 724 mm | 10.29 MJ m⁻² d⁻¹ | +1.13 K | +1.59 K | +8.5% |
| **Kraków** | South | 50.06°N, 19.95°E | 7.78°C | −4.01 / 17.70°C | 21.71 K | 796 mm | 10.43 MJ m⁻² d⁻¹ | +1.38 K | +1.97 K | +7.5% |
| **Warszawa** | Central | 52.23°N, 21.01°E | 7.95°C | −3.49 / 18.04°C | 21.53 K | 674 mm | 10.03 MJ m⁻² d⁻¹ | +1.18 K | +1.60 K | +8.1% |
| **Wrocław** | Southwest | 51.11°N, 17.04°E | 8.65°C | −2.05 / 18.22°C | 20.27 K | 691 mm | 10.33 MJ m⁻² d⁻¹ | +1.19 K | +1.55 K | +7.9% |
| **Gdańsk** | Coast | 54.35°N, 18.65°E | 7.82°C | −1.97 / 17.36°C | 19.33 K | 619 mm | 10.26 MJ m⁻² d⁻¹ | +1.21 K | +1.55 K | +5.5% |

*Source: ERA5 daily dataset (`meteo_6_miast_1960_2025.parquet`) retrieved via Open-Meteo Archive API.*

### 2.2. Meteorological dataset and WMO 1961–1990 reference normals

Daily meteorological series from 1 January 1960 to 31 December 2025 (66 years; 24,107 days per city; 144,642 total records with zero missing values) were obtained from the Open-Meteo Archive API (Zippenfenig, 2023), serving the ECMWF ERA5 global reanalysis (Hersbach et al., 2020) in local `Europe/Warsaw` time. Fourteen daily variables were extracted: 2-m mean, minimum, and maximum air temperature (`temperature_2m_mean`, `temperature_2m_min`, `temperature_2m_max`), total precipitation, rain, and snowfall (`precipitation_sum`, `rain_sum`, `snowfall_sum`), 10-m maximum wind speed, maximum gusts, and dominant wind direction (`wind_speed_10m_max`, `wind_gusts_10m_max`, `wind_direction_10m_dominant`), daily shortwave radiation sum (`shortwave_radiation_sum`), sunshine duration (`sunshine_duration`), mean cloud cover (`cloud_cover_mean`), mean 2-m relative humidity (`relative_humidity_2m_mean`), and maximum snow depth (`snow_depth_max`).

Local climatological normals for the WMO standard period **1961–1990** (WMO, 2017)—comprising mean, standard deviation, and percentiles P10, P25, P50, P75, and P90—were computed separately for each city and day of year (DOY 1–366) using a circular ±3-day window (~210 daily observations per DOY). Derived daily indices included diurnal temperature range, 7-day rolling standard deviation of `temperature_2m_mean`, 14-day rolling precipitation sum, and deterministic proxy flags for thunderstorms, fog, dew, and hoarfrost.

### 2.3. Proverb corpus and rule extraction (688 → 501)

A deduplicated, schema-validated corpus of **688 unique Polish weather proverbs** (`data/przyslowia.json`; zero duplicates, zero schema errors) was compiled from archival collections and 2015 source compilations (272 records), lexical compilations (263), Polish Wikiquote (122), digitized historical sources from `archive.org` and Polona including Brzozowski (1896) and Kolberg (1885) (19), Polish Wiktionary (11), and Polish Wikipedia (1).

Of the 688 entries, **501 (72.8%)** were classified as statistically testable operational rules and **187 (27.2%)** were excluded as non-operational (all 86 phenological proverbs plus 48 monthly, 41 saint-day, and 12 short-term sayings lacking a measurable meteorological antecedent or consequent, such as purely agronomic yield maxims). The 501 operational rules comprised 346 single-day calendar rules (`kalendarzowe_dzien`), 130 monthly rules (`kalendarzowe_miesiac`), and 25 short-term weather-cue rules (`zjawisko_krotkoterminowe`).

Each rule was parsed into an evaluation mode (`rule_mode`): conditional (`warunkowa`, 402 rules), persistence/concordance correlation (`korelacja_zgodnosci`, 46), unconditional calendar transition (`kalendarzowa_bezwarunkowa`, 27), short-term daily series (`krotkoterminowa`, 22), inverse correlation (`korelacja_odwrotna`, 3), and bidirectional (`dwustronna`, 1). Thus, 479 rules operated on annual sampling units (`N ≤ 66` years per city) and 22 short-term rules operated on daily sampling units. Antecedent operators comprised `absolute` thresholds (254), `quantile_wmo` thresholds (224), `directional` wind-rose operators (17), and `variability` operators (6); consequent operators comprised `quantile_wmo` (276), `absolute` (219), and `variability` (6).

### 2.4. Formal operationalization of archaic weather descriptors (`METEO_ONTOLOGY`)

To eliminate subjective interpretation of historical folk terms, ten recurring archaic categories were mapped onto reproducible Boolean flags (`METEO_ONTOLOGY`) evaluated on ERA5 daily series and local WMO 1961–1990 percentiles (Table 2).

**Table 2.** Operationalization of archaic Polish meteorological descriptors (`METEO_ONTOLOGY`, adapted from `tabela_operacjonalizacji.md`).

| Ontology key | Meteorological concept | Representative folk phrases (Polish / gloss) | Operator type | Formal definition (ERA5 / WMO 1961–1990) | Input variables |
|---|---|---|---|---|---|
| `pogoda_w_kratke` | Highly variable / changeable weather | *w garncu, w kratkę, przeplatana* (checkered / mixed) | `variability` | `rolling_7d_std(temperature_2m_mean) > P75_doy OR (temperature_2m_max - temperature_2m_min) > P75_doy` | `temperature_2m_mean`, `temperature_2m_max`, `temperature_2m_min`, WMO DOY P75 |
| `szadz` | Rime / freezing hoarfrost | *szadź, okiść, oszronione drzewa* (rime, frosted trees) | `absolute` | `(temperature_2m_mean < 0) AND (temperature_2m_mean > -10) AND (relative_humidity_2m_mean > 85) AND (wind_speed_10m_max < 15)` | `temperature_2m_mean`, `relative_humidity_2m_mean`, `wind_speed_10m_max` |
| `plucha_szaruga` | Prolonged wet gloomy spell | *plucha, szaruga, słota, chlapa* (slush, dreary rain) | `absolute` | `rolling_3d_min(rain_sum > 1.0) == True AND (shortwave_radiation_sum < P25_doy)` | `rain_sum`, `shortwave_radiation_sum`, WMO DOY P25 |
| `wichura` | Gale / windstorm | *wichura, wicher, huragan* (gale, fierce wind) | `absolute` | `(wind_gusts_10m_max >= 60) OR (wind_speed_10m_max > P95_all)` | `wind_gusts_10m_max`, `wind_speed_10m_max`, P95_all (1961–1990) |
| `zawierucha` | Blizzard / blowing snow | *zawierucha, zamieć, zawieja* (snowstorm, blizzard) | `absolute` | `(wind_gusts_10m_max >= 50) AND (snowfall_sum > 0)` | `wind_gusts_10m_max`, `snowfall_sum` |
| `przymrozek` | Radiative / spring–autumn frost | *przymrozek, zimni ogrodnicy* (ground frost, Ice Saints) | `absolute` | `(temperature_2m_min <= 0) AND (temperature_2m_max > 0)` | `temperature_2m_min`, `temperature_2m_max` |
| `tegi_mroz` | Severe frost | *tęgi / ostry / siarczysty mróz* (bitter / biting frost) | `absolute` | `(temperature_2m_min < -10)` | `temperature_2m_min` |
| `posucha` | Growing-season dry spell | *posucha, susza, spieka* (drought, parching heat, Apr–Sep) | `absolute` | `rolling_14d_sum(precipitation_sum) < 2.0` (months Apr–Sep) | `precipitation_sum` (14-day rolling sum), month |
| `pogodnie` | Fair / sunny / bright | *pogodnie, słonecznie, jasno* (fair, sunny, bright) | `quantile_wmo` | `(shortwave_radiation_sum > P75_doy)` | `shortwave_radiation_sum`, WMO DOY P75 |
| `pochmurno` | Overcast / gloomy | *pochmurno, bez słońca* (cloudy, sunless) | `quantile_wmo` | `(shortwave_radiation_sum < P25_doy)` | `shortwave_radiation_sum`, WMO DOY P25 |

*Note: Units are °C for temperature, % for relative humidity, km h⁻¹ for wind speed/gusts, mm d⁻¹ for precipitation, and MJ m⁻² d⁻¹ for shortwave radiation. Antecedent ontology occurrences across the 501 rules included `pogodnie` (61), `plucha_szaruga` (15), `przymrozek` (13), `pochmurno` (7), `pogoda_w_kratke` (5), `tegi_mroz` (2), `szadz` (2), and `wichura` (1).*

Three additional engine conventions were applied consistently:
1. **Eight-sector wind rose:** `wind_direction_10m_dominant` (0–360°) was binned into 45° sectors (`N, NE, E, SE, S, SW, W, NW`; `N` spanning ≥ 337.5° or < 22.5°). Directional rules allowed ±1 adjacent sector (e.g., easterly `E` included `NE, E, SE`) and required ≥ 40% of days in the antecedent window to fall within the allowed sectors.
2. **Relative WMO quantiles (1961–1990):** Adjectives such as *warm*, *cool*, *wet*, or *dry* were evaluated against local city-specific percentiles (`P10, P25, P50, P75, P90`), ensuring spatial comparability between northeastern and southwestern Poland.
3. **Flexible calendar window (±3 days):** Single-day saint-day rules used a ±3-day window around the nominal date in the main backtest, whereas exact dates were used for calibration benchmarks.

### 2.5. Calibration, temporal splits, rolling windows, Julian shift, and statistical testing

The backtest engine was calibrated against two published benchmarks from Matczak et al. (2020):
- **St. Matthias' Day (24 February):** antecedent `T_mean(24 Feb) ≤ 0°C` predicting 21-day mean `T_mean < 0°C` (~83% benchmark in northeastern Poland).
- **St. Patrick / St. Gertrude (17 March):** unconditional transition to `T_mean > 0°C` over the subsequent +7 and +14 days, compared against the preceding 7-day baseline (~66% benchmark).

To quantify climate non-stationarity, the 1960–2025 record was split into two equal 33-year subperiods: **Period I (1960–1992)** and **Period II (1993–2025)**, with change defined as $\Delta = \text{Acc}_{1993\text{–}2025} - \text{Acc}_{1960\text{–}1992}$ (in percentage points, pp). In parallel, accuracy was tracked across **47 overlapping 20-year rolling windows** (1960–1979 through 2006–2025, 1-year step; minimum 3 antecedent occurrences per window), and linear trends (pp decade⁻¹) were estimated via ordinary least squares for rules with ≥ 10 valid windows.

For 19 rules historically linked to pre-Gregorian dates (`kalendarz_julianski = True`), the entire backtest was repeated with a **+10-day Julian shift** applied to both antecedent and consequent windows.

For each of the 3,006 proverb–city pairs, we calculated conditional accuracy, local baseline frequency (unconditional consequent rate, or the preceding 30-day control rate for unconditional calendar rules), and forecast skill gain $\text{Lift} = \text{Accuracy} - \text{Baseline}$ (pp). Statistical significance was tested with a one-sided Fisher's exact test (Fisher, 1922; `alternative="greater"`) for conditional and short-term rules, and a one-sided binomial test for concordance, inverse, bidirectional, and unconditional rules. All 3,006 *p*-values were adjusted via the Benjamini–Hochberg procedure (Benjamini and Hochberg, 1995), with significance set at `FDR < 0.05` (`q < 0.05`). Subgroup summaries were restricted to pairs with `N_cond ≥ 10`.

### 2.6. Systematic discovery of contemporary empirical rules (1993–2025)

To test which predictive rules operate in Poland's warmed 1993–2025 climate without inheriting static 1961–1990 baseline artifacts, we conducted an exhaustive data-driven scan (`engine/6_discover_new_proverbs.py`) across three hypothesis families (`8,324` unique candidate rules; `47,011` rule–city tests):
- **Family A (Short-term, 1–7 days):** 8 wind sectors, 1- and 3-day temperature jumps (`ΔT`), precipitation, shortwave radiation extremes (`P10`/`P90`), and all 10 `METEO_ONTOLOGY` flags predicting strictly future windows (`t+1..t+k`), stratified by season (`DJF, MAM, JJA, SON, ALL`) against within-period 1993–2025 medians (`3,690` rules; `21,600` tests).
- **Family B (Monthly and seasonal lags):** monthly anomalies of `T_mean`, precipitation, shortwave radiation, and dominant wind sector in month *M* predicting `M+1`, `M+2`, or the subsequent season (`3,528` rules; `18,864` tests), supplemented by detrended Spearman rank correlations.
- **Family C (Modern calendar turning points):** full 365-day scan for 21-day persistence and St. Matthias-type freezing rules (`1,106` rules; `6,547` tests), paired with Mann–Whitney tests of multidecadal shifts in climatic threshold dates (thermal spring/summer/winter onset, last spring frost, first autumn frost) and calendar singularities (±15-day smoothed anomalies).

All Family A–C binary rules were evaluated by one-sided Fisher's exact test with both within-family (`FDR_family`) and global (`FDR_global`) Benjamini–Hochberg control; temporal stability was checked against 1960–1992 and split-half subperiods (1993–2009 vs. 2010–2025), and trivial same-variable 1-day autocorrelations were excluded from the Top 15 modern proverb selection.

---

## 3. Results

### 3.1. Calibration against Matczak et al. (2020)

For St. Matthias' Day (24 February), the engine reproduced **83.3%** accuracy in Suwałki (35/42 years; baseline 60.6%; lift +22.7 pp), closely matching the ~83% benchmark (Table 3; Figure 2a). Across the remaining five cities, accuracy ranged from 44.4% (Wrocław) to 67.9% (Kraków), while lift remained remarkably uniform (+21.6 to +30.0 pp). Between 1960–1992 and 1993–2025, St. Matthias' accuracy declined in **every city**: by −18.4 pp in Warszawa, −19.4 pp in Suwałki (91.7% to 72.2%), −20.0 pp in Wrocław, −26.2 pp in Kraków, −27.5 pp in Lublin, and −33.3 pp in Gdańsk (75.0% to 41.7%).

**Table 3.** Calibration of the St. Matthias' Day benchmark (24 February: `T_mean ≤ 0°C` → +21-day `T_mean < 0°C`) across six Polish cities, 1960–2025 (`data/calibration_summary.json`).

| City | Region | N_cond | N_succ | Accuracy | Baseline | Lift | 1960–1992 | 1993–2025 | Δ (pp) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Suwałki** | Northeast | 42 | 35 | 83.3% | 60.6% | +22.7 pp | 91.7% | 72.2% | −19.4 |
| **Kraków** | South | 28 | 19 | 67.9% | 37.9% | +30.0 pp | 80.0% | 53.8% | −26.2 |
| **Gdańsk** | Coast | 32 | 20 | 62.5% | 37.9% | +24.6 pp | 75.0% | 41.7% | −33.3 |
| **Lublin** | East | 32 | 20 | 62.5% | 40.9% | +21.6 pp | 73.7% | 46.2% | −27.5 |
| **Warszawa** | Central | 31 | 19 | 61.3% | 39.4% | +21.9 pp | 68.4% | 50.0% | −18.4 |
| **Wrocław** | Southwest | 27 | 12 | 44.4% | 21.2% | +23.2 pp | 53.3% | 33.3% | −20.0 |

For the 17 March transition rule (St. Patrick / St. Gertrude), +7-day accuracy in Suwałki reached **65.2%** (baseline 53.0%; Table 4), matching the ~66% literature benchmark. Warmer cities ranged from 75.8% (Gdańsk) to 86.4% (Wrocław) over +7 days, and from 72.7% (Suwałki) to 97.0% (Wrocław) over +14 days. Because this rule predicts spring thawing, recent warming increased its +7-day hit rate in all six cities (from +3.0 pp in Kraków to +18.1 pp in Gdańsk).

**Table 4.** Calibration of the 17 March benchmark (`T_mean > 0°C` over +7 and +14 days vs. preceding 7-day baseline).

| City | Region | Accuracy (+7 d) | Accuracy (+14 d) | Baseline (−7 d) | 1960–1992 (+7 d) | 1993–2025 (+7 d) |
|---|---|---:|---:|---:|---:|---:|
| **Suwałki** | Northeast | 65.2% | 72.7% | 53.0% | 63.6% | 66.7% |
| **Gdańsk** | Coast | 75.8% | 86.4% | 69.7% | 66.7% | 84.8% |
| **Warszawa** | Central | 78.8% | 92.4% | 71.2% | 72.7% | 84.8% |
| **Lublin** | East | 78.8% | 84.8% | 65.2% | 75.8% | 81.8% |
| **Kraków** | South | 80.3% | 92.4% | 74.2% | 78.8% | 81.8% |
| **Wrocław** | Southwest | 86.4% | 97.0% | 77.3% | 81.8% | 90.9% |

### 3.2. Corpus-wide significance and spatial validation across six cities

Across all 3,006 proverb–city pairs, mean accuracy was 40.40% against a mean baseline of 36.78% (mean lift +3.47 pp). Raw significance (`p < 0.05`) occurred in **562 pairs (18.7%)**, of which **408 pairs (13.6%)** survived Benjamini–Hochberg correction (`FDR < 0.05`). Spatial consistency was strongly bimodal (Figure 3a): **399 proverbs (79.6%)** failed to reach `FDR < 0.05` in any city (0/6), **24** passed in 1/6, **7** in 2/6, **10** in 3/6, **7** in 4/6, **12** in 5/6, and **42** in all six cities (6/6). Exactly **61 proverbs (12.2%)** met the nationwide consistency criterion of `FDR < 0.05` in ≥ 4/6 cities.

Table 5 and Figure 2b–c summarize spatial validation for calendar rules (`N_cond ≥ 10` years; 2,473 pairs total). The proportion of `FDR < 0.05` pairs was uniform across Poland (12.7% in Kraków to 13.0% in Warszawa; 13.2% in Wrocław to 14.0% in Suwałki and Warszawa when short-term daily rules are included).

**Table 5.** Spatial validation of calendar rules (`N_cond ≥ 10` years) across six Polish cities (`kalibracja_i_wyniki.md`).

| City | Region | N rules | Mean acc. | Mean baseline | Mean lift | p < 0.05 | FDR < 0.05 | 1960–1992 | 1993–2025 | Δ overall | 20-yr trend |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Wrocław** | Southwest | 410 | 40.48% | 36.85% | +3.63 pp | 17.1% | 12.9% | 39.42% | 41.02% | +1.60 pp | +0.46 pp dec⁻¹ |
| **Suwałki** | Northeast | 410 | 42.41% | 39.33% | +3.08 pp | 18.5% | 12.9% | 41.01% | 43.58% | +2.57 pp | +0.58 pp dec⁻¹ |
| **Warszawa** | Central | 415 | 42.23% | 38.65% | +3.58 pp | 19.3% | 13.0% | 40.71% | 43.50% | +2.79 pp | +0.90 pp dec⁻¹ |
| **Gdańsk** | Coast | 415 | 41.33% | 37.61% | +3.72 pp | 18.8% | 12.8% | 39.75% | 42.75% | +3.00 pp | +0.73 pp dec⁻¹ |
| **Kraków** | South | 408 | 41.72% | 38.27% | +3.45 pp | 18.6% | 12.7% | 39.73% | 43.27% | +3.54 pp | +0.89 pp dec⁻¹ |
| **Lublin** | East | 415 | 42.29% | 38.95% | +3.34 pp | 18.8% | 12.8% | 40.25% | 43.84% | +3.58 pp | +1.03 pp dec⁻¹ |

Aggregate Δ across *all* calendar rules was positive in every city, ranging from +1.60 pp in Wrocław to +3.58 pp in Lublin. Disaggregation by physical category (Section 3.3) shows that this aggregate masks opposing trends: thermal rules declined in every city (steepest in Wrocław at −2.78 pp), whereas radiation rules surged by +12.03 pp (Gdańsk) to +16.67 pp (Lublin). Highest mean lift persisted in Gdańsk (+3.72 pp) and lowest in Suwałki (+3.08 pp), where the higher baseline (39.33%) compresses lift margins.

### 3.3. Physical subgroups: wind, temperature, precipitation, and radiation

Disaggregating the corpus into four physical domains reveals sharply diverging multidecadal trajectories (Table 6).

**Table 6.** Performance and temporal change across physical subgroups (`N_cond ≥ 10` pairs; thermal, precipitation, and radiation subgroups restricted to annual calendar rules; directional wind split into short-term daily and seasonal annual rules).

| Rule subgroup | Pairs | Mean acc. | Mean baseline | Mean lift | FDR < 0.05 | 1960–1992 | 1993–2025 | Δ (pp) | 20-yr trend |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Wind direction (`directional`, all)** | 99 | 36.45% | 35.22% | +1.23 pp | 19.2% | 35.12% | 38.22% | +3.10 pp | +0.73 pp dec⁻¹ |
| — short-term (`days`, 4 rules) | 24 | 46.13% | 43.45% | +2.67 pp | 75.0% | 45.95% | 46.31% | +0.36 pp | +0.08 pp dec⁻¹ |
| — seasonal (`years`, 13 rules) | 75 | 33.35% | 32.58% | +0.77 pp | 1.3% | 31.65% | 35.63% | +3.98 pp | +0.94 pp dec⁻¹ |
| **Thermal (`temperature/frost/thaw`)** | 665 | 43.82% | 38.99% | +4.83 pp | 24.4% | 44.35% | 43.45% | −0.91 pp | −0.15 pp dec⁻¹ |
| — frost & ground-frost (`mroz`, `przymrozek`) | 276 | 47.83% | 41.95% | +5.88 pp | — | 48.98% | 46.26% | −2.72 pp | −0.67 pp dec⁻¹ |
| — frost only (`mroz`) | 241 | 44.89% | 40.69% | +4.20 pp | — | 45.94% | 44.19% | −1.75 pp | −0.28 pp dec⁻¹ |
| **Precipitation & snow (`opady/pokrywa`)** | 607 | 32.66% | 31.95% | +0.71 pp | 3.3% | 32.24% | 32.86% | +0.63 pp | +0.01 pp dec⁻¹ |
| **Radiation (`shortwave_radiation_sum` / sun)** | 396 | 42.58% | 40.28% | +2.30 pp | 5.3% | 34.84% | 48.46% | +13.62 pp | +3.97 pp dec⁻¹ |

**Thermal rules** delivered the highest mean lift (+4.83 pp) and highest `FDR < 0.05` share (24.4%), yet constituted the only major group with negative temporal drift (Δ = −0.91 pp). City-level Δ was negative in all six locations: Gdańsk (−0.32 pp), Lublin (−0.39 pp), Suwałki (−0.57 pp), Warszawa (−0.63 pp), Kraków (−0.83 pp), and Wrocław (−2.78 pp). Within the frost/ground-frost subset, accuracy fell by −2.72 pp (−0.67 pp decade⁻¹), and mean antecedent occurrence (`N_cond`) for `mroz` rules dropped by −14.0% (from 19.81 to 17.04 years per city).

**Precipitation and snow rules** showed minimal predictive skill: mean lift was +0.71 pp, only 3.3% of pairs survived `FDR < 0.05`, and the 20-year rolling trend was flat (+0.01 pp decade⁻¹).

**Radiation/sunshine rules** recorded the largest temporal jump (Δ = +13.62 pp; +3.97 pp decade⁻¹), ranging from +12.03 pp in Gdańsk to +16.67 pp in Lublin, yet only 5.3% of pairs passed `FDR < 0.05`. In the underlying ERA5 series (1960–1992 vs. 1993–2025), mean daily shortwave radiation rose from 10.20 to 10.98 MJ m⁻² d⁻¹ (+7.6% annually), from 16.51 to 18.03 MJ m⁻² d⁻¹ (+9.2%) during April–August, and by +9.6% in summer (JJA), while mean cloud cover fell from 70.3% to 66.8% (62.9% to 58.3% in April–August). Consequently, antecedent frequency (`N_cond`) for radiation rules rose by +25.0% (15.14 to 18.93 years per city).

**Wind-direction rules** (Table 7) split cleanly between short-term daily advection and long-range seasonal lore. Three of the four short-term rules (`345` easterly = dry/fair, `347` southerly = warm/rain, `344` westerly = rain) achieved `FDR < 0.05` in 6/6 cities with virtually zero multidecadal drift (short-term subset: Δ = +0.36 pp, +0.08 pp decade⁻¹, 75.0% FDR). Only northerly wind (`346`) yielded negative lift (−2.7 pp). By contrast, seasonal wind rules (`years`, 13 rules) showed almost no statistical validity (1.3% FDR; 1/6 cities for `239`); large apparent gains for `239` (+28.6 pp), `625` (+28.3 pp), and `519` (+27.1 pp) reflected winter/spring warming in the consequent window rather than altered circulation skill. Across the 66-year ERA5 record, the frequency of every wind-rose sector shifted by less than 1.0 pp between Period I and Period II (SW −0.99 pp, W +0.86 pp, NE +0.62 pp, S −0.48 pp, E +0.30 pp, SE −0.26 pp, N −0.14 pp, NW +0.08 pp).

**Table 7.** Detailed verification of all 17 directional wind rules (`directional`, six-city means; `results/wyniki_polska.csv`).

| ID | Polish proverb (*English gloss*) | Unit | Mean N | Acc. | Base. | Lift | 1960–1992 | 1993–2025 | Δ (pp) | FDR < 0.05 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `334` | Gdy w noc sylwestrową mróz i wiatr ze wschodu, w styczniu nie zabraknie śniegu i chłodu. (*Frost and east wind on New Year's Eve bring snowy, cold January*) | years | 17 | 86.2% | 70.0% | +16.2 pp | 86.3% | 85.9% | −0.4 | 0/6 |
| `345` | Wiatr wschodni przynosi pogodę i suszę. (*East wind brings fair weather and dryness*) | days | 6712 | 51.5% | 44.2% | +7.3 pp | 50.3% | 52.6% | +2.3 | 6/6 |
| `239` | Kiedy na świętego Mateusza wiatr z południa wieje, łagodną zimę daje. (*South wind on St. Matthew's Day brings a mild winter*) | years | 35 | 61.9% | 55.9% | +6.0 pp | 48.8% | 77.4% | +28.6 | 1/6 |
| `347` | Wiatr południowy ciepło i deszcz zapowiada. (*South wind foretells warmth and rain*) | days | 9480 | 53.3% | 49.9% | +3.4 pp | 52.8% | 53.9% | +1.1 | 6/6 |
| `344` | Wiatr zachodni deszcz przynosi. (*West wind brings rain*) | days | 12804 | 33.3% | 30.7% | +2.6 pp | 34.2% | 32.4% | −1.8 | 6/6 |
| `561` | Gdy w sierpniu z północy dmucha, następuje zwykle posucha. (*North wind in August brings drought*) | years | 16 | 8.4% | 7.1% | +1.4 pp | 9.4% | 7.5% | −1.9 | 0/6 |
| `625` | Jeśli na Marcina wiatr z południa wieje, lekkiej zimy daje nadzieję. (*South wind on St. Martin's Day promises a mild winter*) | years | 48 | 56.9% | 55.9% | +1.0 pp | 43.7% | 72.0% | +28.3 | 0/6 |
| `193` | Gdy na świętego Ignacego wiatr od wschodu wieje, suchy sierpień zajaśnieje. (*East wind on St. Ignatius' Day brings a dry August*) | years | 22 | 0.0% | 0.0% | +0.0 pp | 0.0% | 0.0% | +0.0 | 0/6 |
| `260` | Gdy na świętego Franciszka wiatr z północy wieje, wkrótce zima nadejdzie. (*North wind on St. Francis' Day brings early winter*) | years | 13 | 0.0% | 0.0% | +0.0 pp | 0.0% | 0.0% | +0.0 | 0/6 |
| `506` | Póki w maju wiatr z północy, ma się u nas zimno w nocy. (*North wind in May brings cold nights*) | years | 32 | 0.0% | 0.0% | +0.0 pp | 0.0% | 0.0% | +0.0 | 0/6 |
| `432` | Chmury w lutym ku północy, to są ciepła prorocy. (*Clouds moving north in February foretell warmth*) | years | 63 | 71.0% | 71.2% | −0.2 pp | 70.1% | 72.0% | +1.8 | 0/6 |
| `243` | Gdy na świętego Michała wiatr od wschodu wieje, to zima będzie ostra i mroźna. (*East wind on Michaelmas brings a harsh winter*) | years | 23 | 6.8% | 7.9% | −1.1 pp | 14.0% | 0.0% | −14.0 | 0/6 |
| `346` | Wiatr północny chłód i pogodę sprowadza. (*North wind brings chill and fair weather*) | days | 6682 | 46.4% | 49.1% | −2.7 pp | 46.5% | 46.3% | −0.2 | 0/6 |
| `600` | Gdy w Michała wiatr od wschodu lub północy, w zimie mrozy wielkiej mocy. (*East or north wind on Michaelmas brings severe winter frosts*) | years | 41 | 4.6% | 7.9% | −3.4 pp | 8.1% | 0.0% | −8.1 | 0/6 |
| `235` | Gdy na Podwyższenie Krzyża wiatr od północy wieje, to zima wcześnie zawieje. (*North wind on Holy Cross Day brings early winter*) | years | 16 | 12.9% | 16.9% | −4.0 pp | 18.1% | 9.2% | −8.9 | 0/6 |
| `220` | Kiedy w sierpniu z północy wiatr wieje, to zwykle pogodę niesie. (*North wind in August brings fair weather*) | years | 16 | 61.7% | 65.7% | −4.0 pp | 60.3% | 65.8% | +5.5 | 0/6 |
| `519` | Gdy wiatr w maju z południa wieje, wkrótce deszcz poleje. (*South wind in May soon brings rain*) | years | 14 | 68.4% | 72.7% | −4.4 pp | 53.6% | 80.6% | +27.1 | 0/6 |

*Note: Zero rates in `193` reflect daily August P25 precipitation of 0.0 mm (`< 0.0` unattainable), and in `506` reflect full-month May parsing with a 3-day June window.*

### 3.4. Dynamics across 20-year rolling windows (1960–2025)

Twenty-year rolling accuracy explains the U-shaped aggregate curve (Table 8; Figure 1). All-rule accuracy dipped from 41.02% (1960–1979) to a trough of 39.08% (1970–1989) before rising to 43.94% (2006–2025; Δ = +2.92 pp). Thermal accuracy stepped down from 46.69% (1960–1979) to a lower plateau of 42.89–43.67% after 1989 (Δ = −3.02 pp). Directional wind accuracy oscillated within a narrow band (34.82–39.03%; Δ = +3.36 pp). Radiation accuracy climbed monotonically from its 1970–1989 minimum of 33.02% to **49.23%** in 2006–2025 (+16.21 pp for `naslonecznienie`/`zachmurzenie` parameters in Table 8; 35.2% to 50.8%, Δ = +15.60 pp in Figure 1 when `pogodnie`/`pochmurno` ontology flags are also included), mirroring the European transition from dimming to brightening.

**Table 8.** Mean accuracy (%) across selected 20-year rolling windows (`data/rolling_20y_results.parquet`).

| 20-year window | All rules | Thermal | Wind direction | Precipitation & snow | Radiation |
|---|---:|---:|---:|---:|---:|
| 1960–1979 | 41.02% | 46.69% | 34.90% | 34.86% | 34.68% |
| 1965–1984 | 39.71% | 45.85% | 35.50% | 33.41% | 33.12% |
| 1970–1989 | 39.08% | 43.49% | 36.32% | 33.61% | 33.02% |
| 1975–1994 | 39.23% | 43.06% | 34.82% | 32.51% | 35.58% |
| 1980–1999 | 39.73% | 43.32% | 38.01% | 32.21% | 37.23% |
| 1985–2004 | 39.81% | 43.06% | 38.72% | 31.11% | 39.05% |
| 1990–2009 | 40.43% | 42.89% | 37.37% | 32.29% | 41.36% |
| 1995–2014 | 41.60% | 43.43% | 39.03% | 33.71% | 42.93% |
| 2000–2019 | 42.58% | 43.08% | 36.65% | 35.20% | 45.94% |
| 2006–2025 | 43.94% | 43.67% | 38.27% | 36.17% | 49.23% |

### 3.5. Julian calendar shift (+10 days)

Across the 19 proverbs flagged for pre-Gregorian origin, mean Gregorian accuracy (1960–2025) was **46.82%** versus **47.77%** under the +10-day Julian shift (+0.95 pp; 10 rules improved, 8 declined, 1 tied; Table 9; Figure 4). Consistent with H2, the Julian gain was slightly larger in Period I (1960–1992: +1.05 pp; 46.70% vs. 47.75%; 10 improved, 7 declined; Figure 4a) than in Period II (1993–2025: +0.72 pp; 47.24% vs. 47.96%; 8 improved, 10 declined).

Substantial positive shifts appeared for late-autumn and late-winter transition rules: `287` (St. Martin, +14.7 pp), `065` (St. Gregory, +10.1 pp; +15.7 pp in 1960–1992), `650` (St. Lucy, +8.6 pp), and `215` (St. Bartholomew, +8.1 pp). Negative shifts occurred for rules anchored to winter solstice or mid-winter contrasts, notably `320` (St. Barbara–Christmas, −13.9 pp) and `187` (St. James, −8.7 pp).

**Table 9.** Gregorian versus Julian (+10 days) accuracy for 19 historically flagged proverbs (`results/wyniki_polska.csv`).

| ID | Polish proverb (*English gloss*) | Greg. (60–25) | Jul. +10d (60–25) | Δ all | Greg. (60–92) | Jul. (60–92) | Δ (60–92) | Δ (93–25) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `287` | Święty Marcin na białym koniu jedzie. (*St. Martin rides a white horse*) | 12.6% | 27.2% | +14.7 pp | 24.5% | 31.1% | +6.6 pp | +18.9 pp |
| `065` | Na świętego Grzegorza idzie zima do morza. (*On St. Gregory's Day winter goes to the sea*) | 87.1% | 97.2% | +10.1 pp | 82.3% | 98.0% | +15.7 pp | +4.5 pp |
| `650` | Po świętej Łucji pogoda na koniec grudnia śnieg poda. (*Fair weather after St. Lucy brings late-December snow*) | 10.9% | 19.4% | +8.6 pp | 12.6% | 21.0% | +8.5 pp | +9.5 pp |
| `215` | Jaki Bartłomiej, taka cała jesień. (*As St. Bartholomew, so the whole autumn*) | 48.2% | 56.3% | +8.1 pp | 41.4% | 52.0% | +10.6 pp | +5.6 pp |
| `055` | Święty Maciej zimę traci, albo ją bogaci. (*St. Matthias loses winter or enriches it*) | 19.2% | 25.3% | +6.1 pp | 20.7% | 20.7% | −0.0 pp | +12.1 pp |
| `304` | Święty Klemens zimę niesie. (*St. Clement brings winter*) | 11.6% | 16.0% | +4.4 pp | 13.3% | 22.8% | +9.5 pp | −0.3 pp |
| `099` | Na świętego Izydora często bywa chłodna pora. (*On St. Isidore's Day it is often chilly*) | 77.1% | 80.3% | +3.2 pp | 72.0% | 72.5% | +0.5 pp | +3.4 pp |
| `271` | Na świętego Szymona i Judy spodziewaj się śniegu i grudy. (*On Sts. Simon and Jude expect snow and frozen ruts*) | 0.8% | 2.3% | +1.4 pp | 1.1% | 5.1% | +4.0 pp | −0.6 pp |
| `173` | Jak w dzień Matki Boskiej Jagodnej deszcz pada, to przez cały lipiec słota nie ustaje. (*Rain on 2 July brings a wet July*) | 27.8% | 28.2% | +0.4 pp | 24.3% | 27.9% | +3.7 pp | −2.9 pp |
| `107` | Święty Jerzy z pola śnieg bierzy. (*St. George takes snow from the field*) | 98.7% | 99.0% | +0.3 pp | 97.2% | 99.0% | +1.8 pp | −1.0 pp |
| `307` | Gdy święty Andrzej ze śniegiem przybieży, sto dni śnieg na polu leży. (*Snow on St. Andrew's Day means 100 days of snow*) | 100.0% | 100.0% | +0.0 pp | 100.0% | 100.0% | +0.0 pp | +0.0 pp |
| `017` | Na świętego Hilarego mróz, szykuj chłopie sanie, nie wóz. (*Frost on St. Hilary's Day: ready the sleigh*) | 100.0% | 99.6% | −0.4 pp | 100.0% | 100.0% | +0.0 pp | −1.0 pp |
| `243` | Gdy na świętego Michała wiatr od wschodu wieje, to zima będzie ostra i mroźna. (*East wind on Michaelmas brings a harsh winter*) | 6.8% | 5.3% | −1.5 pp | 14.0% | 10.7% | −3.3 pp | +1.0 pp |
| `174` | Gdy w Nawiedzenie Panny deszcz z nieba popłynie, przez czterdzieści dni słota ziemi nie ominie. (*Rain on Visitation brings 40 days of rain*) | 27.2% | 24.1% | −3.1 pp | 24.8% | 27.4% | +2.6 pp | −8.9 pp |
| `183` | Gdy na świętego Eliasza zagrzmi, to przez całe lato burze będą biły. (*Thunder on St. Elijah's Day brings a stormy summer*) | 89.2% | 85.9% | −3.3 pp | 89.4% | 82.4% | −7.0 pp | +1.4 pp |
| `322` | Na świętego Mikołaja rozbestwia się zima cała. (*On St. Nicholas' Day winter unleashes its fury*) | 5.5% | 1.4% | −4.1 pp | 8.7% | 2.2% | −6.5 pp | −2.2 pp |
| `049` | Na świętą Agatę wysuszy na płocie szmatę. (*St. Agatha dries a cloth on the fence*) | 64.6% | 60.4% | −4.1 pp | 62.1% | 61.8% | −0.2 pp | −8.7 pp |
| `187` | Jaki Jakub przed południem, taka zima przed Godami; jaki po południu, taka po Godach. (*St. James morning/afternoon predicts early/late winter*) | 57.9% | 49.2% | −8.7 pp | 57.6% | 46.5% | −11.1 pp | −6.3 pp |
| `320` | Święta Barbara po lodzie, Boże Narodzenie po wodzie. (*St. Barbara on ice, Christmas on water*) | 44.5% | 30.6% | −13.9 pp | 41.3% | 26.0% | −15.3 pp | −10.7 pp |

### 3.6. Nationally significant proverbs (FDR < 0.05 in ≥ 4/6 cities)

All **61 proverbs** reaching `FDR < 0.05` in at least four of six cities (42 in 6/6, 12 in 5/6, 7 in 4/6) exhibited positive lift (+0.3 to +95.2 pp; Table 10; Top 15 nationwide 6/6 rules and their Δ shifts shown in Figure 3b–c). The set comprised 48 calendar (`years`) and 13 short-term (`days`) rules, distributed across conditional (27), unconditional calendar (14), short-term (13), persistence/concordance (6), and bidirectional (1) modes, with antecedent operators `absolute` (32), `quantile_wmo` (24), `directional` (3), and `variability` (2).

**Table 10.** Complete list of 61 Polish weather proverbs significant after Benjamini–Hochberg correction (`FDR < 0.05`) in ≥ 4/6 cities (1960–2025; `results/wyniki_polska.csv`).

| # | ID | Polish proverb (*English gloss*) | Mode | Operator | Cities FDR | Mean N | Acc. | Base. | Lift | Δ (pp) | Trend (/dec.) |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `219` | Na świętego Augustyna odchodzą już upały, a chłody się zaczynają. (*On St. Augustine heat departs and chill begins*) | uncond. cal. | `quantile_wmo` | 6/6 | 66.0 yr | 68.9% | 0.0%\* | +68.9 pp | +3.5 pp | +3.4 |
| 2 | `058` | A po lutym marzec spieszy, koniec zimy wszystkich cieszy. (*After February, March hurries; winter's end gladdens all*) | uncond. cal. | `quantile_wmo` | 6/6 | 66.0 yr | 100.0% | 37.1% | +62.9 pp | +0.0 pp | +0.0 |
| 3 | `205` | Na Przemienienie Pańskie woda już chłodna i noc coraz zimniejsza. (*At Transfiguration water cools and nights grow colder*) | uncond. cal. | `quantile_wmo` | 6/6 | 66.0 yr | 62.1% | 0.0%\* | +62.1 pp | −5.0 pp | −0.1 |
| 4 | `190` | Od świętej Anki zimne wieczory i ranki. (*From St. Anne's Day, cool evenings and mornings*) | uncond. cal. | `quantile_wmo` | 6/6 | 66.0 yr | 56.8% | 0.0%\* | +56.8 pp | +6.6 pp | +3.0 |
| 5 | `442` | Scholastyka – mróz utyka, zanim Walenty nam zaświeci, obaczymy, mróz kark skręci. (*St. Scholastica: frost falters before St. Valentine*) | conditional | `absolute` | 6/6 | 29.2 yr | 89.0% | 43.9% | +45.1 pp | +2.8 pp | +0.9 |
| 6 | `441` | Na św. Jacenty łamią się pod lodem pręty. (*On St. Hyacinth ice starts cracking*) | conditional | `absolute` | 6/6 | 29.2 yr | 81.0% | 39.6% | +41.4 pp | +0.1 pp | −0.5 |
| 7 | `655` | Gdy w grudniu śnieg pada, drugi rok taki sam zapowiada. (*December snow foretells the same next year*) | conditional | `absolute` | 6/6 | 39.3 yr | 100.0% | 59.6% | +40.4 pp | +0.0 pp | +0.0 |
| 8 | `445` | W świętego Konrada zima nie rada. (*On St. Conrad's Day winter weakens*) | conditional | `absolute` | 6/6 | 25.8 yr | 84.7% | 46.2% | +38.5 pp | +15.6 pp | +4.4 |
| 9 | `135` | Przed Pankracym nie ma lata, po Bonifacym mróz odlata. (*No summer before St. Pancras; after St. Boniface frost departs*) | uncond. cal. | `absolute` | 6/6 | 66.0 yr | 98.5% | 60.6% | +37.9 pp | +3.0 pp | +1.3 |
| 10 | `067` | Na świętego Kazimierza zima do morza zmierza. (*On St. Casimir's Day winter heads to the sea*) | uncond. cal. | `quantile_wmo` | 6/6 | 66.0 yr | 74.7% | 42.4% | +32.3 pp | +19.2 pp | +4.6 |
| 11 | `065` | Na świętego Grzegorza idzie zima do morza. (*On St. Gregory's Day winter goes to the sea*) | uncond. cal. | `quantile_wmo` | 6/6 | 66.0 yr | 87.1% | 56.3% | +30.8 pp | +9.6 pp | +2.4 |
| 12 | `657` | Pogoda na Wigilię Narodzenia, do Nowego Roku się nie zmienia. (*Christmas Eve weather holds until New Year*) | concordance | `quantile_wmo` | 6/6 | 66.0 yr | 79.3% | 50.0% | +29.3 pp | −1.0 pp | −1.6 |
| 13 | `330` | Na świętego Szczepana bywa czasem zima przełamana. (*On St. Stephen's Day winter sometimes breaks*) | conditional | `quantile_wmo` | 6/6 | 35.5 yr | 76.9% | 48.5% | +28.4 pp | +16.0 pp | +1.5 |
| 14 | `094` | Kwiecień-plecień – bo przeplata trochę zimy, trochę lata. (*Fickle April weaves bits of winter and summer*) | conditional | `variability` | 6/6 | 47.7 yr | 100.0% | 72.2% | +27.8 pp | +0.0 pp | +0.0 |
| 15 | `352` | Gdy deszcz bąble na wodzie robi, długo padać będzie. (*Rain making bubbles on water will last long*) | short-term | `absolute` | 6/6 | 2453.3 d | 57.2% | 30.7% | +26.5 pp | −3.5 pp | −1.5 |
| 16 | `685` | Jeśli Maciej lodów nie roztopi, będą jeszcze chuchali w zimne ręce chłopi, a jak ciepło na Macieja, to już wiosny nadzieja. (*Cold St. Matthias prolongs frost; warm brings spring hope*) | bidirectional | `quantile_wmo` | 6/6 | 66.0 yr | 76.3% | 50.4% | +25.8 pp | +4.0 pp | +2.6 |
| 17 | `449` | Jaka pogoda w nocy świętego Piotra i Macieja, takiej czterdzieści dni i nocy nadzieja. (*Weather on St. Peter & Matthias persists for 40 days*) | concordance | `quantile_wmo` | 6/6 | 66.0 yr | 75.8% | 50.0% | +25.8 pp | +5.0 pp | +2.9 |
| 18 | `419` | Na świętego Karola wyjrzy spod śniegu rola. (*On St. Charles' Day soil peeks from under snow*) | conditional | `absolute` | 6/6 | 23.2 yr | 41.3% | 16.2% | +25.2 pp | +4.6 pp | +5.6 |
| 19 | `447` | Gdy mróz w lutym dwudziestym drugim, dzień straszy nas mrozem długim. (*Frost on 22 February threatens long frost*) | conditional | `absolute` | 6/6 | 36.2 yr | 59.1% | 35.4% | +23.7 pp | −16.7 pp | −3.0 |
| 20 | `542` | Jaka Małgorzatka, takie będzie pół latka. (*As St. Margaret, so half the summer*) | concordance | `quantile_wmo` | 6/6 | 66.0 yr | 73.2% | 50.0% | +23.2 pp | −3.0 pp | −2.3 |
| 21 | `078` | Święty Józef kiwnie brodą, idzie zimno na dół z wodą. (*St. Joseph nods his beard, cold departs with thaw*) | uncond. cal. | `absolute` | 6/6 | 66.0 yr | 92.4% | 69.2% | +23.2 pp | +4.0 pp | +0.2 |
| 22 | `422` | Na świętego Ludwika koń na grudzie utyka. (*On St. Louis' Day horses stumble on frozen ground*) | conditional | `absolute` | 6/6 | 41.5 yr | 81.6% | 59.9% | +21.7 pp | −8.2 pp | −3.1 |
| 23 | `080` | Czterdziestu Męczenników – jakich, czterdzieści dni po nich takich. (*Forty Martyrs' weather lasts 40 days*) | concordance | `quantile_wmo` | 6/6 | 66.0 yr | 71.0% | 50.0% | +21.0 pp | +2.5 pp | +0.9 |
| 24 | `082` | Na świętą Gertrudę zima gubi grudę. (*On St. Gertrude's Day winter loses frozen clods*) | uncond. cal. | `absolute` | 6/6 | 66.0 yr | 87.6% | 66.7% | +21.0 pp | +6.6 pp | +1.5 |
| 25 | `351` | Gdy deszcz w południe pada, na długo się słota zakłada. (*Rain at noon sets in for a long wet spell*) | short-term | `absolute` | 6/6 | 7402.3 d | 68.9% | 48.4% | +20.4 pp | −3.3 pp | −1.3 |
| 26 | `353` | Deszcz przy słońcu – jutro znów popada. (*Sunshower means rain again tomorrow*) | short-term | `absolute` | 6/6 | 7402.3 d | 50.3% | 30.7% | +19.6 pp | −2.4 pp | −1.0 |
| 27 | `680` | Starej baby taniec i deszcz ranny nietrwałe. (*Morning rain does not last*) | short-term | `absolute` | 6/6 | 7402.3 d | 50.3% | 30.7% | +19.6 pp | −2.4 pp | −1.0 |
| 28 | `440` | Gdy 10 lutego mróz panuje, jeszcze 40 dni takich zwiastuje. (*Frost on 10 February foretells 40 more days*) | conditional | `absolute` | 6/6 | 36.8 yr | 64.3% | 44.7% | +19.6 pp | −15.5 pp | −4.1 |
| 29 | `661` | W Gody słonko świeci, tak i tydzień zleci. (*Sunny Christmas brings a sunny week*) | conditional | `quantile_wmo` | 6/6 | 36.8 yr | 53.1% | 34.3% | +18.8 pp | +14.4 pp | +4.8 |
| 30 | `011` | Jaki Nowy Rok, taki cały rok. (*As New Year's Day, so the whole year*) | concordance | `quantile_wmo` | 6/6 | 65.0 yr | 68.7% | 50.0% | +18.7 pp | −4.2 pp | −3.1 |
| 31 | `417` | Na świętego Tymoteusza trzeba ci czapki, nie kapelusza. (*On St. Timothy's Day wear a winter cap*) | conditional | `absolute` | 6/6 | 43.3 yr | 83.1% | 64.9% | +18.2 pp | −8.0 pp | +0.4 |
| 32 | `054` | Gdy na Katedrę świętego Piotra mróz trzyma, czterdzieści dni jeszcze będzie zima. (*Frost on Chair of St. Peter brings 40 days of winter*) | conditional | `absolute` | 6/6 | 36.2 yr | 40.7% | 23.7% | +16.9 pp | −11.5 pp | −1.6 |
| 33 | `451` | Zimno w Piotra Stolicę, czterdzieści dni takich naliczę. (*Cold on Chair of St. Peter means 40 such days*) | conditional | `absolute` | 6/6 | 36.2 yr | 40.7% | 23.7% | +16.9 pp | −11.5 pp | −1.6 |
| 34 | `354` | Obfita rosa wieczorem i rankiem wróży pogodny dzień. (*Heavy evening/morning dew foretells a fair day*) | short-term | `absolute` | 6/6 | 518.2 d | 42.7% | 29.5% | +13.2 pp | +2.6 pp | +0.7 |
| 35 | `436` | Na dzień świętej Doroty ma być śniegu nad płoty. (*On St. Dorothy's Day snow reaches above fences*) | conditional | `absolute` | 6/6 | 55.8 yr | 93.8% | 83.1% | +10.7 pp | −6.1 pp | −1.2 |
| 36 | `337` | Gdy słońce w chmury zachodzi, jutro deszcz nadchodzi. (*Sun setting into clouds brings rain tomorrow*) | short-term | `quantile_wmo` | 6/6 | 5657.8 d | 39.4% | 30.7% | +8.7 pp | −1.4 pp | −0.7 |
| 37 | `342` | Wysokie chmury wróżą pogodę, niskie zaś deszcz. (*High clouds foretell fair weather; low clouds rain*) | short-term | `quantile_wmo` | 6/6 | 5657.8 d | 39.4% | 30.7% | +8.7 pp | −1.4 pp | −0.7 |
| 38 | `345` | Wiatr wschodni przynosi pogodę i suszę. (*East wind brings fair weather and dryness*) | short-term | `directional` | 6/6 | 6711.8 d | 51.5% | 44.2% | +7.3 pp | +2.3 pp | +0.8 |
| 39 | `348` | Gdy wiatr wieczorem cichnie, nazajutrz będzie pogoda. (*Wind calming at dusk foretells fair weather*) | short-term | `quantile_wmo` | 6/6 | 5992.5 d | 34.9% | 29.5% | +5.4 pp | +9.6 pp | +3.2 |
| 40 | `347` | Wiatr południowy ciepło i deszcz zapowiada. (*South wind foretells warmth and rain*) | short-term | `directional` | 6/6 | 9479.8 d | 53.3% | 49.9% | +3.4 pp | +1.1 pp | +0.3 |
| 41 | `344` | Wiatr zachodni deszcz przynosi. (*West wind brings rain*) | short-term | `directional` | 6/6 | 12804.0 d | 33.3% | 30.7% | +2.6 pp | −1.8 pp | −0.9 |
| 42 | `355` | Gdy rano nie ma rosy, w południe będzie deszcz. (*No morning dew brings noon rain*) | short-term | `absolute` | 6/6 | 23588.8 d | 31.0% | 30.7% | +0.3 pp | −1.4 pp | −0.6 |
| 43 | `113` | Bywa śnieg i w maju. (*Snow happens even in May*) | conditional | `absolute` | 5/6 | 3.2 yr† | 100.0% | 4.8% | +95.2 pp | +0.0 pp | — |
| 44 | `485` | Na św. Franciszka nieraz dobrze grzmi i łyska. (*On St. Francis' Day thunder and lightning often strike*) | conditional | `absolute` | 5/6 | 10.8 yr | 55.6% | 17.2% | +38.5 pp | −17.4 pp | −8.7 |
| 45 | `020` | Od Fabiana i Sebastiana zima już przełamana. (*From Sts. Fabian and Sebastian winter is broken*) | uncond. cal. | `quantile_wmo` | 5/6 | 66.0 yr | 60.1% | 34.9% | +25.2 pp | −14.1 pp | −6.7 |
| 46 | `099` | Na świętego Izydora często bywa chłodna pora. (*On St. Isidore's Day it is often chilly*) | conditional | `quantile_wmo` | 5/6 | 35.7 yr | 77.1% | 53.8% | +23.3 pp | +10.3 pp | +5.0 |
| 47 | `629` | Na Stanisława Kostkę ujrzysz śniegu drobnostkę, a na Ofiarowanie przydadzą się sanie. (*Light snow on St. Stanislaus Kostka; sleighs by Presentation*) | uncond. cal. | `absolute` | 5/6 | 66.0 yr | 38.9% | 18.2% | +20.7 pp | −5.0 pp | −2.8 |
| 48 | `041` | Kiedy luty schodzi, człek po wodzie brodzi. (*As February ends, one wades in water*) | uncond. cal. | `absolute` | 5/6 | 66.0 yr | 58.8% | 38.6% | +20.2 pp | +17.7 pp | +3.7 |
| 49 | `177` | Jaka pogoda w Siedmiu Braci Śpiących, taka przez siedem tygodni następujących. (*Seven Sleepers' weather persists for seven weeks*) | concordance | `quantile_wmo` | 5/6 | 66.0 yr | 69.4% | 50.0% | +19.4 pp | −0.5 pp | −1.5 |
| 50 | `649` | Na święty Ambroży poprawią się mrozy. (*On St. Ambrose's Day frosts intensify*) | uncond. cal. | `absolute` | 5/6 | 66.0 yr | 48.7% | 29.8% | +18.9 pp | −22.7 pp | −7.3 |
| 51 | `324` | Od świętej Łucji do Bożego Narodzenia dwanaście dni – jaki każdy dzień, taki miesiąc w nowym roku. (*Twelve days from St. Lucy to Christmas mirror next year's months*) | conditional | `quantile_wmo` | 5/6 | 34.5 yr | 84.1% | 68.5% | +15.6 pp | +36.4 pp | +13.6 |
| 52 | `531` | W dniu Wandy gdy słonko bezchmurnie zachodzi, święty Jan pogodą rolników nagrodzi. (*Clear sunset on Wanda's Day brings fair St. John's Day*) | conditional | `quantile_wmo` | 5/6 | 37.7 yr | 39.0% | 23.5% | +15.5 pp | −1.7 pp | −1.1 |
| 53 | `186` | Gdy w dzień świętej Magdaleny słońce świeci, piękna pogoda na żniwa przyleci. (*Sun on St. Magdalene brings fair harvest weather*) | conditional | `quantile_wmo` | 5/6 | 41.3 yr | 66.3% | 52.0% | +14.3 pp | +24.9 pp | +5.1 |
| 54 | `474` | Na św. Edwarda zimy pogarda. (*On St. Edward's Day winter is scorned*) | conditional | `absolute` | 5/6 | 50.5 yr | 99.6% | 90.9% | +8.7 pp | +0.9 pp | +0.0 |
| 55 | `456` | W dzień świętego Romana pogoda utytłana. (*On St. Roman's Day weather is muddy*) | conditional | `absolute` | 4/6 | 4.8 yr† | 48.6% | 4.0% | +44.6 pp | +24.7 pp | −7.4 |
| 56 | `466` | Gdy Franciszka z wichrem po polu hasa, może sypnąć śniegiem powyżej pasa. (*Windy St. Frances can bring waist-deep snow*) | conditional | `absolute` | 4/6 | 21.5 yr | 64.2% | 36.9% | +27.3 pp | +6.9 pp | +0.3 |
| 57 | `435` | Św. Agata w zimę bogata. (*St. Agatha is rich in winter*) | conditional | `absolute` | 4/6 | 22.5 yr | 81.8% | 55.3% | +26.5 pp | −11.9 pp | −1.4 |
| 58 | `111` | Na świętego Witalisa często jeszcze mróz naciska. (*On St. Vitalis frost still presses*) | conditional | `absolute` | 4/6 | 19.8 yr | 46.9% | 21.5% | +25.5 pp | −42.9 pp | −13.3 |
| 59 | `050` | Po świętej Dorocie wyschną chusty na płocie. (*After St. Dorothy cloths dry on the fence*) | uncond. cal. | `quantile_wmo` | 4/6 | 66.0 yr | 48.2% | 30.8% | +17.4 pp | +4.5 pp | +2.6 |
| 60 | `104` | Na świętego Rudolfa nie siej jeszcze ogórka, bo przymrozek zetnie z podwórka. (*Do not sow cucumbers on St. Rudolf's Day; frost will nip them*) | conditional | `absolute` | 4/6 | 36.7 yr | 74.7% | 58.1% | +16.6 pp | −17.1 pp | −7.0 |
| 61 | `349` | Gdy wiatr się kręci, deszcz się święci. (*Shifting wind foretells rain*) | short-term | `variability` | 4/6 | 4237.3 d | 32.5% | 30.7% | +1.8 pp | +0.1 pp | −0.1 |

*\*In rows `219`, `205`, and `190` (`delta_lt_0`), `Baseline = 0.0%` arises from an omitted reference window `other_sub` in the pre-date control check (Section 4.4); nominal lift is overstated even though post-maximum cooling occurs in 56.8–68.9% of years. †Small sample size (`N < 10` years) in rows `113` and `456`. Pairs mapped to identical algorithmic predicates by the parser: `353`/`680`, `337`/`342`, `054`/`451`.*

Outside Table 10, the Top 15 calendar-rule ranking by lift (`N_cond ≥ 10` years) contained one additional proverb reaching `FDR < 0.05` in fewer than four cities: `671` (*„W noc Sylwestrową łagodnie, będzie kilka dni pogodnie.”* — *Mild New Year's Eve brings several fair days*; `N = 12.7` yr, accuracy 66.5%, baseline 37.2%, lift +29.3 pp, Δ = −14.9 pp, 1/6 FDR).

### 3.7. Persistent myths and extreme multidecadal shifts

Ten conditional or correlation rules (`N_cond ≥ 10` years) performed substantially worse than their own baseline (Table 11). These include well-known winter-reversal sayings such as Candlemas (`047`, lift −21.6 pp), St. Valentine (`444`, −22.1 pp), Sts. Barbara and Nicholas (`321`, −19.4 pp), St. Clement (`304`, −18.7 pp), and December as the month of "greatest frosts" (`310`, 0.0% vs. 16.2% baseline). The two lowest-lift items (`056`, `055`) were parsed as `inverse` correlations (sign reversal across 24 February), explaining their 18.4% and 19.2% hit rates: late February and early March actually exhibit strong **positive autocorrelation**, confirmed by bidirectional rule `685` (76.3%, lift +25.8 pp, 6/6 FDR).

**Table 11.** Top 10 weather myths (lowest lift relative to local baseline; `kalibracja_i_wyniki.md`).

| # | ID | Polish proverb (*English gloss*) | Mode | Mean N | Acc. | Base. | Lift | Δ (pp) |
|---:|---|---|---|---:|---:|---:|---:|---:|
| 1 | `056` | Na święty Maciej lody łamie, a jak nie ma co łamać, to je sam zrobi. (*St. Matthias breaks ice or makes it himself*) | inverse | 66.0 | 18.4% | 48.5% | −30.1 pp | −1.5 |
| 2 | `055` | Święty Maciej zimę traci, albo ją bogaci. (*St. Matthias loses winter or enriches it*) | inverse | 66.0 | 19.2% | 48.6% | −29.4 pp | −3.0 |
| 3 | `453` | Przed Maciejem jak połamie lody, po Macieju szukaj pod lodem wody. (*Thaw before Matthias brings freeze after*) | conditional | 26.5 | 15.8% | 40.9% | −25.1 pp | −23.2 |
| 4 | `444` | Gdy na św. Walenty mróz, chowaj sanie, szykuj wóz. (*Frost on St. Valentine: stow sleighs, ready wagons*) | conditional | 39.8 | 18.5% | 40.7% | −22.1 pp | +11.9 |
| 5 | `047` | Gdy na Gromniczną z dachu ciecze, zima się jeszcze długo wlecze. (*Dripping eaves on Candlemas prolong winter*) | conditional | 25.8 | 16.5% | 38.1% | −21.6 pp | −7.8 |
| 6 | `321` | Święta Barbara mrozi, a święty Mikołaj lód wozi. (*St. Barbara freezes, St. Nicholas hauls ice*) | conditional | 40.2 | 24.5% | 43.9% | −19.4 pp | −21.0 |
| 7 | `304` | Święty Klemens zimę niesie. (*St. Clement brings winter*) | conditional | 35.0 | 11.6% | 30.3% | −18.7 pp | −3.3 |
| 8 | `631` | Od świętej Salomei zima jest w nadziei. (*From St. Salomea winter is in prospect*) | conditional | 38.5 | 4.0% | 22.0% | −17.9 pp | +4.2 |
| 9 | `437` | Po świętej Dorocie wyschną chusty na płocie, a jak nie wyschną, to człeka mrozy do chałupy wepchną. (*If cloths do not dry after St. Dorothy, frost drives one indoors*) | conditional | 27.7 | 0.9% | 17.9% | −17.0 pp | −2.0 |
| 10 | `310` | Grudzień najgorszy zaś, bo największych mrozów czas. (*December is worst, time of greatest frosts*) | conditional | 37.8 | 0.0% | 16.2% | −16.2 pp | +0.0 |

The steepest multidecadal declines between 1960–1992 and 1993–2025 (`N_cond ≥ 5` years in both halves; Table 12) occurred almost exclusively among **late spring frosts, winter freezes, and severe-winter forecasts** (e.g., `111` St. Vitalis −42.9 pp, `245` clear Michaelmas night −40.1 pp, `425` Candlemas–Matthias −36.3 pp, `015` Epiphany frost −27.1 pp). Conversely, all ten largest **increases** (+41.4 to +78.1 pp) belonged to proverbs predicting sunny, fair, or hot summers (`103` St. Justin +78.1 pp, `405` +58.6 pp, `134` +56.1 pp, `416` +54.8 pp, `160` +47.5 pp, `543` St. Margaret heat +41.4 pp).

**Table 12.** Proverbs showing the steepest accuracy declines (Top 15) and sharpest increases (Top 10) between 1960–1992 and 1993–2025 (`kalibracja_i_wyniki.md`).

| Rank | ID | Polish proverb (*English gloss*) | 1960–1992 | 1993–2025 | Δ (pp) | Trend (/dec.) |
|---|---|---|---:|---:|---:|---:|
| Loss 1 | `111` | Na świętego Witalisa często jeszcze mróz naciska. (*Frost still presses on St. Vitalis*) | 57.1% | 14.3% | −42.9 | −13.3 |
| Loss 2 | `533` | Jak się Janek rozczuli, a Magdalena go nie utuli, to będzie płakał do świętej Urszuli. (*Rain from St. John through St. Magdalene lasts to St. Ursula*) | 57.4% | 16.5% | −40.8 | −12.6 |
| Loss 3 | `245` | Gdy noc jasna na Michała, to nastąpi zima trwała. (*Clear Michaelmas night brings a lasting winter*) | 77.6% | 37.6% | −40.1 | −11.3 |
| Loss 4 | `280` | Czasem w listopad nie palisz i rąbala precz oddalisz, ale w grudniu musisz durniu. (*Mild November still requires heating in December*) | 65.8% | 28.7% | −37.1 | −10.7 |
| Loss 5 | `425` | Kiedy Gromniczna zimę traci, to święty Maciej ją wzbogaci. (*If Candlemas loses winter, St. Matthias restores it*) | 56.3% | 20.0% | −36.3 | −14.1 |
| Loss 6 | `203` | Gdy na świętego Dominika skwar dopieka, to zima mroźna i długa nas czeka. (*Heat on St. Dominic foretells a long, frosty winter*) | 83.0% | 53.0% | −30.0 | −6.6 |
| Loss 7 | `052` | Gdy na święty Walek deszcze, mrozy wrócą jeszcze. (*Rain on St. Valentine brings frost back*) | 49.9% | 20.2% | −29.8 | −8.8 |
| Loss 8 | `546` | Ciepły święty Jakub, zimne Boże Narodzenie. (*Warm St. James, cold Christmas*) | 72.4% | 43.5% | −28.8 | −9.2 |
| Loss 9 | `015` | Gdy w Trzech Króli mróz trzyma, będzie jeszcze długa zima. (*Frost on Epiphany means a long winter*) | 58.8% | 31.6% | −27.1 | −6.1 |
| Loss 10 | `626` | Jeśli mglisto na Marcina, będzie lekka zima, Marcinowa zaś pogoda mrozów zimie doda. (*Foggy Martinmas = mild winter; clear = frosty*) | 79.7% | 54.3% | −25.4 | −6.1 |
| Loss 11 | `161` | Gdy na świętego Alojzego deszcz pada, to zima będzie ostra i biała. (*Rain on St. Aloysius brings harsh, snowy winter*) | 77.7% | 52.5% | −25.1 | −6.8 |
| Loss 12 | `411` | Gdy na Małgorzaty mróz, jeszcze długo nie pojedzie wóz. (*Frost on St. Margaret delays wagons*) | 88.6% | 63.9% | −24.7 | −4.9 |
| Loss 13 | `642` | Jeżeli na świętego Andrzeja wiatr i mgła, to od Bożego Narodzenia będzie sroga zima. (*Wind and fog on St. Andrew bring harsh winter from Christmas*) | 83.2% | 58.6% | −24.5 | −6.5 |
| Loss 14 | `316` | Na Mikołaja wody, na Gody lody. (*Water on St. Nicholas, ice at Christmas*) | 68.0% | 43.5% | −24.5 | −6.2 |
| Loss 15 | `413` | Fabian i Sebastian gdy mróz dadzą, srogą zimę przyprowadzą. (*Frost on Sts. Fabian and Sebastian brings harsh winter*) | 88.1% | 63.9% | −24.2 | −4.6 |
| Gain 1 | `103` | Gdy na świętego Justyna pogoda, to na całe lato uroda. (*Fair weather on St. Justin brings a fine summer*) | 11.1% | 89.1% | +78.1 | +25.0 |
| Gain 2 | `405` | Gdy słońce przygrzewa na Jana Dobrego, spodziewać się można lata pogodnego. (*Warm sun on 10 January brings a fair summer*) | 10.3% | 68.9% | +58.6 | +16.8 |
| Gain 3 | `134` | Gdy na świętego Stanisława deszcz pada, ładne lato zapowiada. (*Rain on St. Stanislaus foretells a fine summer*) | 27.1% | 83.2% | +56.1 | +18.6 |
| Gain 4 | `416` | Gdy na Wincentego i Nawrócenie Pawła pogoda świeci, spodziewajcie się dobrego lata, dzieci. (*Fair Sts. Vincent and Paul foretell a good summer*) | 28.8% | 83.6% | +54.8 | +19.9 |
| Gain 5 | `160` | Gdy na świętego Wita słonko świeci, piękna pogoda na żniwa leci. (*Sun on St. Vitus brings fair harvest weather*) | 30.1% | 77.5% | +47.5 | +14.9 |
| Gain 6 | `139` | Na świętego Filipa Nereusza deszcz – pogodne żniwa wieszcz. (*Rain on St. Philip Neri foretells a fair harvest*) | 33.9% | 78.0% | +44.1 | +13.2 |
| Gain 7 | `162` | Gdy na świętego Alojzego słońce jasno świeci, ciepłe lato do nas leci. (*Bright sun on St. Aloysius brings a warm summer*) | 7.0% | 50.2% | +43.3 | +11.7 |
| Gain 8 | `018` | Na świętego Antoniego mróz srogi – w lecie upały i żniwa bez trwogi. (*Bitter frost on St. Anthony brings hot summer and safe harvest*) | 1.6% | 44.6% | +42.9 | +12.8 |
| Gain 9 | `152` | Na świętego Norberta, gdy słońce grzeje, lato pogodne się śmieje. (*Warm sun on St. Norbert brings a fair summer*) | 33.9% | 76.3% | +42.4 | +14.9 |
| Gain 10 | `543` | Ze świętą Małgorzatą upał przybiera, kanikułę otwiera. (*Heat intensifies on St. Margaret, opening the dog days*) | 54.5% | 96.0% | +41.4 | +14.7 |

### 3.8. Data-driven discovery of contemporary weather rules (1993–2025)

Across **47,011 rule–city tests** (`8,324` unique rules) in the 1993–2025 period, `9,596` pairs (20.4%) reached raw `p < 0.05`, `7,244` (15.4%) survived within-family `FDR_family < 0.05`, and **6,982 (14.9%)** survived global `FDR_global < 0.05` (`results/nowe_przyslowia_1993_2025.md`; Table 13). Skill separated sharply by timescale: **959** short-term synoptic rules (Family A; 639 in 6/6 cities) and **51** calendar turning-point rules (Family C; 9 in 6/6 cities) passed `FDR_global < 0.05` in ≥ 4/6 cities, whereas **zero** monthly-to-seasonal binary rules (Family B) passed `FDR_family < 0.05` (and 0 reached ≥ 4/6 cities under `FDR_global`). Detrended Spearman rank correlations in Family B confirmed weak, non-FDR-significant monthly persistence (strongest pairs: February `T_anom` → March `T_anom`, *r* = +0.448, 6/6 cities raw `p < 0.05`, `q_BH = 0.847`; July `Rsw_anom` → September `T_anom`, *r* = +0.397, 4/6 raw `p < 0.05`, `q_BH = 0.847`).

**Table 13.** Summary of the systematic 1993–2025 rule-discovery scan across three hypothesis families (`results/nowe_przyslowia_1993_2025.md`).

| Hypothesis family | Unique rules | Tests (× city) | Pairs `FDR_family < 0.05` | Pairs `FDR_global < 0.05` | Rules ≥ 4/6 (`FDR_global`) | Rules 6/6 (`FDR_global`) |
|---|---:|---:|---:|---:|---:|---:|
| **A. Short-term (1–7 days)** | 3,690 | 21,600 | 6,647 | 6,255 | 959 | 639 |
| **B. Monthly & seasonal lags** | 3,528 | 18,864 | 0 | 75\* | 0 | 0 |
| **C. Turning-point dates (365-day scan)** | 1,106 | 6,547 | 597 | 652 | 51 | 9 |
| **Total** | **8,324** | **47,011** | **7,244** | **6,982** | **1,010** | **648** |

*\*Isolated Family B pairs appear under `FDR_global` solely via pooling with 6,255 highly significant Family A signals; within Family B alone, `FDR_family < 0.05` yields 0 pairs.*

Filtering out redundant horizons and same-variable 1-day autocorrelations yielded **15 distinct, physically interpretable contemporary rules** meeting `FDR_global < 0.05` in ≥ 4/6 cities (13 in 6/6, 2 in 5/6; Table 14). The strongest cross-variable predictor was spring blizzard (`flag_zawierucha`) → 3-day frost (`85.5%` vs. `32.2%`, lift **+53.3 pp**, OR 13.18, 6/6 cities; confirmed within individual months: +54.7 pp in April and +19.9 pp in March). Seasonal wind-advection rules again proved exceptionally strong and stable: winter northeasterly wind → next-day cold anomaly (`87.4%`, lift +37.7 pp, 6/6; Δ Lift +3.0 pp vs. 1960–1992) and summer southeasterly wind → warm anomaly (`81.3%`, lift +31.4 pp, 6/6). Rapid 3-day temperature swings (`|ΔT| ≥ 6°C`), winter wet gloomy spells (`flag_plucha_szaruga` → warm anomaly, +36.4 pp, NAO+ signature), summer gales (`flag_wichura` → cold front cooling, +35.3 pp), summer radiation extremes (`Rsw < P10` → cold +32.6 pp; `Rsw > P90` → warm +30.6 pp), winter rime (`flag_szadz` → 3-day fog, +21.2 pp), and spring bright days (`Rsw > P90` → dry next day, +20.4 pp) all persisted across both 1993–2009 and 2010–2025 subperiods.

**Table 14.** Top 15 non-trivial contemporary predictive rules ("modern weather proverbs") discovered in 1993–2025 (≥ 4/6 cities `FDR_global < 0.05`; `results/nowe_przyslowia_1993_2025.csv`).

| # | Rule ID | Family | Modern proverb gloss (Polish formula in `nowe_przyslowia_1993_2025.md`) | Acc. 93–25 | Base. 93–25 | Lift 93–25 | OR (med.) | FDR cities | Lift 60–92 | Δ Lift |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | `A\|MAM\|flag_zawierucha\|przymrozek_3d` | A | Spring blizzard (`zawierucha`) → frost within +3 days | 85.5% | 32.2% | +53.3 pp | 13.18 | 6/6 | +42.9 pp | +10.4 pp |
| 2 | `A\|DJF\|wind=NE\|cold_p2_1d` | A | Winter NE wind → cold anomaly (+1 d) | 87.4% | 49.6% | +37.7 pp | 7.29 | 6/6 | +34.7 pp | +3.0 pp |
| 3 | `A\|DJF\|dT3<=-6C\|cold_p2_1d` | A | Winter 3-day drop ≥ 6°C → cold anomaly (+1 d) | 87.2% | 49.6% | +37.6 pp | 7.55 | 6/6 | +39.4 pp | −1.8 pp |
| 4 | `A\|JJA\|dT3>=+6C\|warm_p2_1d` | A | Summer 3-day rise ≥ 6°C → warm anomaly (+1 d) | 87.3% | 49.8% | +37.5 pp | 6.78 | 6/6 | +36.8 pp | +0.7 pp |
| 5 | `A\|DJF\|flag_plucha_szaruga\|warm_p2_1d` | A | Winter wet gloomy spell (`plucha_szaruga`) → warm anomaly (+1 d) | 86.8% | 50.4% | +36.4 pp | 7.30 | 6/6 | +30.2 pp | +6.1 pp |
| 6 | `A\|JJA\|flag_wichura\|cold_p2_1d` | A | Summer gale (`wichura`) → cold anomaly (+1 d) | 85.5% | 50.2% | +35.3 pp | 7.28 | 6/6 | +40.3 pp | −5.0 pp |
| 7 | `C\|02-12\|persist_T_hi->21dT_hi` | C | "New St. Matthias" (12 Feb): warm day → warm +21 days | 83.2% | 48.5% | +34.7 pp | 20.22 | 6/6 | +20.3 pp | +14.4 pp |
| 8 | `A\|JJA\|sw<P10_wmo\|cold_p2_1d` | A | Summer dark sky (`Rsw < P10`) → cold anomaly (+1 d) | 82.7% | 50.2% | +32.6 pp | 5.96 | 6/6 | +28.9 pp | +3.6 pp |
| 9 | `A\|JJA\|wind=SE\|warm_p2_1d` | A | Summer SE wind → warm anomaly (+1 d) | 81.3% | 49.8% | +31.4 pp | 5.41 | 6/6 | +34.3 pp | −2.9 pp |
| 10 | `A\|JJA\|sw>P90_wmo\|warm_p2_1d` | A | Summer bright sun (`Rsw > P90`) → warm anomaly (+1 d) | 80.4% | 49.8% | +30.6 pp | 5.87 | 6/6 | +35.1 pp | −4.5 pp |
| 11 | `C\|02-22\|maciej_T<=0->21dT<0` | C | 22 February `T_mean ≤ 0°C` → +21-day `T_mean < 0°C` | 55.8% | 30.3% | +25.5 pp | 34.21 | 6/6 | +12.0 pp | +13.5 pp |
| 12 | `A\|DJF\|flag_szadz\|fog_3d` | A | Winter rime (`szadz`) → fog within +3 days | 52.5% | 31.3% | +21.2 pp | 2.77 | 6/6 | +16.8 pp | +4.4 pp |
| 13 | `A\|MAM\|sw>P90_wmo\|dry_le05mm_1d` | A | Spring bright sun (`Rsw > P90`) → dry next day (≤ 0.5 mm) | 78.6% | 58.2% | +20.4 pp | 3.16 | 6/6 | +23.9 pp | −3.5 pp |
| 14 | `C\|09-18\|persist_T_hi->21dT_hi` | C | 18 September warm day → warm +21-day golden autumn | 78.1% | 48.5% | +29.6 pp | 20.22 | 5/6 | +10.5 pp | +19.2 pp |
| 15 | `C\|02-07\|maciej_T<=0->21dT<0` | C | 7 February `T_mean ≤ 0°C` → +21-day `T_mean < 0°C` | 78.7% | 53.0% | +25.7 pp | 9.95 | 5/6 | +18.4 pp | +7.3 pp |

In Family C, the 365-day scan revealed a **12-day earlier shift in Poland's late-winter turning point**: in 1993–2025, traditional St. Matthias' Day (24 February) dropped to `0/6` cities `FDR_global < 0.05` for the absolute freezing rule (`49.5%` accuracy) and `1/6` for relative persistence (`67.7%`), whereas **12 February** emerged as the strongest 21-day persistence point of the year (`83.2%`, lift **+34.7 pp**, 6/6 cities, Δ Lift +14.4 pp vs. 1960–1992), complemented by absolute freezing peaks on **7 February** (`78.7%`, 5/6) and **22 February** (`55.8%`, 6/6) and an autumn persistence peak on **18 September** (`78.1%`, lift +29.6 pp, 5/6, Δ Lift +19.2 pp).

This calendar migration mirrors statistically significant shifts in seasonal climatic thresholds (Table 15): thermal spring onset (`5d T_mean ≥ 5°C`) advanced by **−16.5 days** (24 March → 7 March, *p* = 1.21×10⁻⁹), last spring frost (`T_min ≤ 0°C`) advanced by **−10.0 days** (27 April → 17 April, *p* = 3.30×10⁻¹²), thermal summer onset advanced by **−5.5 days** (18 May → 12 May, *p* = 5.99×10⁻⁶), and thermal summer end extended by **+6.0 days** (19 September → 25 September, *p* = 2.47×10⁻³), while autumn frost and winter onset showed no significant change. Consequently, frost probability during the traditional mid-May "Ice Saints" (12–15 May) collapsed from `2.3%` in 1960–1992 to **`0.1%`** in 1993–2025, whereas mid-April (18–24 April, "new April gardeners") retained **`10.7%`** frost probability (down from `20.4%`), with the April cold singularity shifting from 27 April to 20 April.

**Table 15.** Multidecadal shifts in climatic threshold dates (six-city × 33-year medians, Mann–Whitney test) and late-spring frost probabilities (`results/nowe_przyslowia_1993_2025.md`).

| Climatic threshold / window | 1960–1992 | 1993–2025 | Shift / change | *p* (Mann–Whitney) |
|---|---:|---:|---:|---:|
| Thermal spring onset (`5d T_mean ≥ 5°C`) | 24 Mar (DOY 83.0) | 7 Mar (DOY 66.5) | −16.5 days | 1.21×10⁻⁹ |
| Last spring frost (`T_min ≤ 0°C`) | 27 Apr (DOY 117.0) | 17 Apr (DOY 107.0) | −10.0 days | 3.30×10⁻¹² |
| Thermal summer onset (`5d T_mean ≥ 15°C`) | 18 May (DOY 137.5) | 12 May (DOY 132.0) | −5.5 days | 5.99×10⁻⁶ |
| Last hot day (`T_max ≥ 25°C`) | 31 Aug (DOY 243.0) | 1 Sep (DOY 244.0) | +1.0 day | 9.27×10⁻³ |
| End of thermal summer (last `5d T_mean ≥ 15°C`) | 19 Sep (DOY 262.0) | 25 Sep (DOY 268.0) | +6.0 days | 2.47×10⁻³ |
| First autumn frost (`T_min ≤ 0°C`) | 28 Oct (DOY 301.0) | 27 Oct (DOY 300.5) | −0.5 days | 0.864 |
| Thermal winter onset (`5d T_mean ≤ 0°C`) | 26 Nov (DOY 330.0) | 27 Nov (DOY 331.0) | +1.0 day | 0.509 |
| Frost probability `P(T_min ≤ 0°C)`, 18–24 April | 20.4% | 10.7% | −9.7 pp | — |
| Frost probability `P(T_min ≤ 0°C)`, 12–15 May (Ice Saints) | 2.3% | 0.1% | −2.2 pp | — |

---

## 4. Discussion

### 4.1. Physical drivers of frost-proverb erosion

Winter and spring frost proverbs lose predictive accuracy because cold-season warming shifts daily temperature distributions across fixed phase-change thresholds (0°C freezing and −10°C severe frost). Between 1960–1992 and 1993–2025, ERA5 annual mean temperature across the six cities rose by +1.21°C, while winter (DJF) warmed by **+1.65°C** (reaching +1.97°C in Kraków). Frost days (`T_min ≤ 0°C`) declined by 9.3 (Wrocław) to 19.2 days year⁻¹ (Gdańsk), severe frost days (`T_min < −10°C`) dropped by 4.0 (Gdańsk) to 10.7 days year⁻¹ (Kraków; Suwałki fell from 27.1 to 18.6 days year⁻¹), and annual snowfall decreased by 4.9% (Lublin) to 21.3% (Kraków).

This shift erodes frost proverbs through two mechanisms. First, antecedent triggers become rarer (`N_cond` fell by −14.0% for `mroz` rules). Second, persistence of sub-zero anomalies weakens: even when 24 February records `T_mean ≤ 0°C`, the subsequent 21-day mean increasingly stays above freezing. Consequently, St. Matthias' accuracy dropped in all six cities (−18.4 to −33.3 pp), and southwestern Poland (Wrocław: DJF mean rising from −0.80°C to +0.76°C) showed the steepest thermal-group decline (−2.78 pp). These findings align with Central European evidence of weakening late-spring frost singularities such as the Ice Saints (Škvareninová et al., 2022) and reinforce statistical cautions against treating fixed calendar anomalies as stationary (Godfrey et al., 2002). Within the thermal domain, only rules expressing **relative autocorrelation** (`685` bidirectional 76.3%, `449` concordance 75.8%, both 6/6 FDR) or **climatologically assured seasonal transitions** (`058`, `065`, `067`, `078`, `082`, `135`) retained high skill.

### 4.2. Global brightening and the apparent surge of radiation proverbs

The +13.62 pp surge in radiation/sunshine proverbs between Period I and Period II (+16.21 pp across rolling windows from 1970–1989 to 2006–2025) does not indicate enhanced folk forecasting skill. It is an **artifact of radiative baseline non-stationarity** relative to WMO 1961–1990 normals. The 1961–1990 period coincided with peak European *global dimming* caused by high sulfate aerosol loading (Wild et al., 2005; Wild, 2009). Post-1989 desulfurization and more frequent summer anticyclonic blocking produced strong upward trends in Polish sunshine duration and surface solar radiation (Bartoszek et al., 2021; Matuszko et al., 2022). In our ERA5 data, April–August shortwave radiation increased by +9.2% (+1.52 MJ m⁻² d⁻¹) while cloud cover fell by 4.6 pp.

As a result, the fixed 1961–1990 `P75_doy` threshold is exceeded far more often after 1992 (`N_cond` +25.0%), inflating hit rates in both antecedent and summer consequent windows. Rule `103` (*St. Justin*) jumped from 11.1% to 89.1%, yet across the entire radiation subgroup only 5.3% of pairs passed `FDR < 0.05` (mean lift +2.30 pp). Evaluating sunshine or summer-heat proverbs against a static 1961–1990 baseline without accounting for brightening therefore risks mistaking background climate drift for conditional skill—and in our six-city aggregate (Table 5), this brightening effect completely masked the real decline of thermal proverbs.

### 4.3. Why wind-advection proverbs endure

Short-term wind-direction proverbs confirmed H3 because they encode direct **air-mass advection** controlled by fixed Eurasian–Atlantic geography, echoing classical European airflow-type climatology (Flohn and Hess, 1949; Lamb, 1950). Across 1960–2025 in ERA5, no wind-rose sector changed its frequency by more than 0.99 pp between Period I and Period II. Easterly flow (`345`, dry continental anticyclonic air) maintained stable skill for dry weather (51.5%, lift +7.3 pp, Δ = +2.3 pp, 6/6 FDR), southerly flow (`347`) predicted warming (53.3%, lift +3.4 pp, Δ = +1.1 pp, 6/6 FDR), and westerly flow (`344`) delivered Atlantic rain (33.3%, lift +2.6 pp, Δ = −1.8 pp, 6/6 FDR). Across all four short-term wind rules, 66-year drift was negligible (+0.36 pp; +0.08 pp decade⁻¹).

Seasonal wind rules (`years`, 13 rules) behaved differently: only 1.3% of pairs survived `FDR < 0.05`, confirming that single-date autumn wind direction holds negligible multi-month predictability. Large apparent increases in `239` (+28.6 pp) and `625` (+28.3 pp), which pair autumn southerly wind with mild winters (`T_mean > P50_wmo`), are secondary artifacts of winter warming rather than improved circulation teleconnections.

### 4.4. Limitations of ERA5 reanalysis and automated operationalization

1. **Reanalysis scale and parameterization.** ERA5 (~0.25° grid resolution via Open-Meteo) guarantees gap-free spatial homogeneity but smooths mesoscale and local effects: basin inversions (Kraków), sea breezes (Gdańsk), ground-level radiation frost (proxied here by 2-m temperature), and convective rainfall maxima. Thunderstorms, dew, hoarfrost, and fog relied on deterministic proxies rather than visual synoptic observations. Furthermore, pre-satellite ERA5 radiation and cloud fields (prior to 1979) carry higher uncertainty than recent decades (Hersbach et al., 2020), warranting future cross-validation against homogenized Polish actinometric station records (IMGW-PIB).
2. **Automated parsing edge cases.** Scaling to 501 rules introduced identifiable edge cases: (a) in three late-summer unconditional rules (`219`, `205`, `190`), the control-window call omitted the `other_sub` reference for `delta_lt_0`, yielding `Baseline = 0.0%` and overstating nominal lift (although post-maximum cooling occurs in 56.8–68.9% of years); (b) three directional rules (`193`, `260`, `506`) returned 0.0% due to a zero daily precipitation P25 threshold or full-month window mapping; (c) semantically close pairs (`353`/`680`, `337`/`342`, `054`/`451`) mapped to identical predicates; and (d) `287` (St. Martin) was parsed with a warm antecedent (`T_mean > P50`), while `055`/`056` were coded as inverse correlations.
3. **Multiple testing under spatial correlation.** Benjamini–Hochberg FDR control across 3,006 pairs assumes independence or positive dependence. Because the six Polish cities share synoptic regimes, city-level tests are spatially correlated; requiring `FDR < 0.05` in ≥ 4/6 cities serves as a robust geographic consistency filter rather than six independent replications. Two rules in Table 10 (`113`, `456`) also had small antecedent counts (`N < 10` years).
4. **Calendar heterogeneity.** The +10-day shift reflects the 1582 Gregorian reform (whereas 19th- and 20th-century offsets were +12 and +13 days). The modest net gain (+0.95 pp, spanning −13.9 to +14.7 pp) indicates that Polish weather lore blends sayings from multiple centuries and both western and eastern cultural traditions, precluding a single uniform calendar correction.

### 4.5. Implications for climate change communication and contemporary "weather lore"

Empirical testing of folk weather lore translates abstract global warming metrics into culturally resonant local evidence, paralleling international efforts to bridge traditional environmental knowledge and instrumental climate services (Orlove et al., 2000; Radeny et al., 2019; Ross et al., 2021). Contrasting the 18–33 pp erosion of St. Matthias' winter rule across Poland with the stability of easterly and westerly wind-advection rules clearly distinguishes **thermodynamic and radiative climate change** (fewer frosts, less snow, brighter summers relative to 1961–1990) from **stationary synoptic advection**. Demonstrating why sunshine proverbs appear to "work better today"—owing to post-1980s global brightening against a 1961–1990 dimming baseline rather than predictive power—also provides a concrete pedagogical example of how shifting baselines can mislead non-specialist audiences.

Our 1993–2025 discovery scan reinforces this message constructively. Rather than merely declaring folk meteorology obsolete, the data show *how* the calendar has shifted: thermal spring arrives 16.5 days earlier, the last frost retreats 10 days earlier (reducing mid-May Ice Saints frost risk to 0.1%, directly echoing Škvareninová et al., 2022), and the strongest late-winter persistence turning point has migrated 12 days earlier from 24 February to 12 February (+34.7 pp lift, 6/6 cities). At the same time, the complete absence of FDR-significant monthly-to-seasonal binary rules (0 of 3,528 candidates in Family B) confirms a hard physical boundary: reliable empirical weather rules in Poland operate at the 1–7 day synoptic scale (959 robust rules in Family A) and at 2–3 week transitional persistence windows, not across multi-month seasonal leaps.

---

## 5. Conclusions

1. **H1 is confirmed for thermal and frost proverbs:** Under +1.21°C annual warming (+1.65°C in DJF), thermal-rule accuracy declined in all six Polish cities (mean −0.91 pp; Wrocław −2.78 pp), frost/ground-frost rules declined by −2.72 pp (−0.67 pp decade⁻¹) alongside a −14.0% drop in frost-trigger frequency, and the St. Matthias benchmark fell by −18.4 to −33.3 pp.
2. **H2 receives mixed, rule-specific support:** A +10-day Julian shift raised mean accuracy across 19 flagged proverbs by +0.95 pp (+1.05 pp in 1960–1992 vs. +0.72 pp in 1993–2025), improving late-autumn and late-winter transition sayings (`287`, `065`, `650`, `215`) while degrading solstice-anchored rules (`320`, `187`).
3. **H3 is confirmed for short-term wind advection:** Daily wind-direction proverbs (`345`, `347`, `344`) retained `FDR < 0.05` in 6/6 cities with virtually zero multidecadal drift (Δ = +0.36 pp; +0.08 pp decade⁻¹), underpinned by stationary wind-rose frequencies (< 1.0 pp shift). Seasonal wind rules showed no meaningful predictive skill.
4. **Global brightening drives the radiation surge:** The +13.62 pp rise in sunshine proverbs (only 5.3% FDR < 0.05) reflects a +7.6% annual (+9.2% April–August) increase in ERA5 shortwave radiation and reduced cloudiness relative to the 1961–1990 WMO normal, masking winter-rule erosion in unstratified national averages.
5. **Core empirical signal:** Only 61 of 501 operational Polish proverbs (12.2%) achieved `FDR < 0.05` in ≥ 4/6 cities, while 399 (79.6%) showed no significant skill anywhere. Genuine meteorological value resides predominantly in short-term advective and cloud cues and in late-winter/early-spring thermal persistence.
6. **Contemporary rules and calendar migration (1993–2025):** A systematic scan of 47,011 candidate tests identified 959 robust short-term synoptic rules (led by spring blizzard → 3-day frost at +53.3 pp lift and winter NE wind → cold at +37.7 pp) and 51 turning-point rules—revealing a 12-day earlier "new St. Matthias" on 12 February (+34.7 pp lift, 6/6 cities), a −16.5-day advance in spring onset, a −10.0-day advance in last spring frost (mid-May Ice Saints frost falling to 0.1%), and zero FDR-significant monthly-to-seasonal binary rules.

---

## Statements and Declarations

- **Data Availability Statement:** Daily meteorological data are publicly accessible via the Open-Meteo Archive API (ERA5; https://open-meteo.com). The curated Polish proverb corpus, operational ontology (`METEO_ONTOLOGY`), backtest outputs (`wyniki_przyslowia_6_miast.csv`, `results/wyniki_polska.csv`, `results/nowe_przyslowia_1993_2025.csv`), publication figures, and full analysis code are publicly available at https://github.com/GrumpLab/polish-weather-proverbs (to be archived with a permanent Zenodo DOI upon acceptance).
- **Author Contributions (CRediT):** Radosław D. Ostrowski: Conceptualization, Methodology, Software, Validation, Formal Analysis, Investigation, Data Curation, Writing – Original Draft, Writing – Review & Editing, Visualization.
- **Conflict of Interest / Competing Interests:** The author declares no competing financial or non-financial interests.
- **Funding:** This research received no external funding.
- **Use of AI-Assisted Technologies:** AI-assisted tools were used for Python code drafting, statistical scripting support, and English language editing; the author verified all data, statistical outputs, citations, and conclusions and takes full responsibility for the content of the manuscript.

---

## References

- Bartoszek, K., Matuszko, D., & Węglarczyk, S. (2021). Trends in sunshine duration in Poland (1971–2018). *International Journal of Climatology*, 41(1), 73–91. https://doi.org/10.1002/joc.6609
- Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B (Methodological)*, 57(1), 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x
- Bissolli, P., & Schönwiese, C.-D. (1991). Kalendergebundene Witterungserscheinungen in neuem Licht [Calendar-bound weather phenomena in a new light]. *Naturwissenschaftliche Rundschau*, 44(5), 169–175.
- Brzozowski, F. K. (1896). *Przysłowia polskie* [Polish Proverbs]. Kraków: Drukarnia Aleksandra Słomskiego.
- Fisher, R. A. (1922). On the interpretation of χ² from contingency tables, and the calculation of *P*. *Journal of the Royal Statistical Society*, 85(1), 87–94. https://doi.org/10.1111/j.2397-2335.1922.tb00768.x
- Flohn, H., & Hess, P. (1949). Großwetter-Singularitäten im jährlichen Witterungsverlauf Mitteleuropas [Large-scale weather singularities in the annual weather course of Central Europe]. *Meteorologische Rundschau*, 2, 258–263.
- Godfrey, C. M., Wilks, D. S., & Schultz, D. M. (2002). Is the January Thaw a statistical phantom? *Bulletin of the American Meteorological Society*, 83(1), 53–62. https://doi.org/10.1175/1520-0477(2002)083<0053:ITJTAS>2.3.CO;2
- Hersbach, H., Bell, B., Berrisford, P., Hirahara, S., Horányi, A., Muñoz-Sabater, J., Nicolas, J., Peubey, C., Radu, R., Schepers, D., Simmons, A., Soci, C., Abdalla, S., Abellan, X., Balsamo, G., Bechtold, P., Biavati, G., Bidlot, J., Bonavita, M., ... Thépaut, J.-N. (2020). The ERA5 global reanalysis. *Quarterly Journal of the Royal Meteorological Society*, 146(730), 1999–2049. https://doi.org/10.1002/qj.3803
- Inwards, R. (1893/2014). *Weather Lore: A Collection of Proverbs, Sayings, and Rules Concerning the Weather*. Cambridge: Cambridge University Press (reprint of 1893 ed.). https://doi.org/10.1017/CBO9781139923552
- Kolberg, O. (1885). *Lud. Jego zwyczaje, sposób życia, mowa, podania, przysłowia, obrzędy, gusła, zabawy, pieśni, muzyka i tańce. Seria XVIII: Kieleckie, cz. I* [The Folk: Customs, Way of Life, Language, Legends, Proverbs... Series XVIII: Kieleckie, Part I]. Kraków: Drukarnia Uniwersytetu Jagiellońskiego (National Library of Poland / Polona: https://polona.pl/preview/1d2e0d59-0ab6-4671-8674-b413dd929b4d).
- Lamb, H. H. (1950). Types and spells of weather around the year in the British Isles: Annual trends, seasonal structure of the year, singularities. *Quarterly Journal of the Royal Meteorological Society*, 76(330), 393–438. https://doi.org/10.1002/qj.49707633005
- Matczak, P., Graczyk, D., Choryński, A., Pińskwar, I., & Takacs, V. (2020). Temperature forecast accuracies of Polish proverbs. *Weather, Climate, and Society*, 12(3), 405–419. https://doi.org/10.1175/WCAS-D-19-0086.1
- Matuszko, D., Bartoszek, K., & Soroka, J. (2022). Relationships between sunshine duration and air temperature in Poland. *Geographia Polonica*, 95(3), 275–290. https://doi.org/10.7163/GPol.0236
- Orlove, B. S., Chiang, J. C. H., & Cane, M. A. (2000). Forecasting Andean rainfall and crop yield from the influence of El Niño on Pleiades visibility. *Nature*, 403, 68–71. https://doi.org/10.1038/47456
- Radeny, M., Desalegn, A., Mubiru, D., Kyazze, F., Mahoo, H., Recha, J., Kimeli, P., & Solomon, D. (2019). Indigenous knowledge for seasonal weather and climate forecasting across East Africa. *Climatic Change*, 156(4), 509–526. https://doi.org/10.1007/s10584-019-02476-9
- Ross, A. J., Grow, R. C., Hayhurst, L. D., MacLeod, H. A., McKee, G. I., Stratton, K. W., Wegher, M. E., & Rennie, M. D. (2021). Broadscale assessment of groundhog (*Marmota monax*) predictions of spring onset no better than chance. *Weather, Climate, and Society*, 13(3), 503–510. https://doi.org/10.1175/WCAS-D-20-0171.1
- Škvareninová, J., Lukasová, V., Borsányi, P., Kvas, A., Vido, J., Štefková, J., & Škvarenina, J. (2022). The effect of climate change on spring frosts and flowering of *Crataegus laevigata* – The indicator of the validity of the weather lore about "The Ice Saints". *Ecological Indicators*, 145, 109688. https://doi.org/10.1016/j.ecolind.2022.109688
- Wild, M. (2009). Global dimming and brightening: A review. *Journal of Geophysical Research: Atmospheres*, 114, D00D16. https://doi.org/10.1029/2008JD011470
- Wild, M., Gilgen, H., Roesch, A., Ohmura, A., Long, C. N., Dutton, E. G., Forgan, B., Kallis, A., Russak, V., & Tsvetkov, A. (2005). From dimming to brightening: Decadal changes in solar radiation at Earth's surface. *Science*, 308(5723), 847–850. https://doi.org/10.1126/science.1103215
- World Meteorological Organization. (2017). *WMO Guidelines on the Calculation of Climate Normals* (WMO-No. 1203). Geneva: WMO.
- Zippenfenig, P. (2023). *Open-Meteo.com Weather API* [Software]. Zenodo. https://doi.org/10.5281/zenodo.7970649

---

## Figures and Captions (Figures 1–4)

All four publication figures with English labels (300 DPI PNG, vector PDF with embedded TrueType fonts, and SVG) are located in `figures/` relative to this manuscript (`paper/figures/`; see `paper/figures/README_figures_en.md`). Polish-labelled equivalents are stored in `../figures/`.

- **Figure 1** (`figures/fig1_rolling_20y_devaluation.{png,pdf,svg}`). Twenty-year rolling-window predictive accuracy of Polish weather proverbs (1960–2025, 1-year step, 47 overlapping windows from 1960–1979 to 2006–2025). Shaded bands indicate ±1 standard error of the mean (SE) across proverb–city pairs in each window. Overall mean accuracy rises from 41.0% (1960–1979) to 43.9% (2006–2025; Δ = +2.92 pp; n = 2,563–2,617 pairs/window), driven by radiation rules (`shortwave_radiation_sum`, cloudiness, and `pogodnie`/`pochmurno` ontology flags; 35.2% → 50.8%, Δ = +15.60 pp; n = 400–408) and directional wind rules (34.9% → 38.3%, Δ = +3.36 pp; n = 94–101), while thermal rules decline from 46.7% to 43.7% (Δ = −3.02 pp; n = 616–671). The vertical dashed line marks the 1993–2012 window, from which all subsequent windows lie wholly within Period II (1993–2025).

- **Figure 2** (`figures/fig2_regional_6_cities.{png,pdf,svg}`). Regional comparison across six Polish cities (1960–2025). (a) St. Matthias' Day (24 February) calibration comparing Period I (1960–1992, blue circles) and Period II (1993–2025, rust circles), full-period accuracy (black diamonds), local baseline (vertical ticks), and the Matczak et al. (2020) northeastern benchmark (~83%, green dashed line; Suwałki = 83.3%, N = 42). Accuracy declines in all six cities (−18.4 to −33.3 pp). (b) Mean lift over baseline (pp, ±1 SE) for calendar rules with N ≥ 10 years (n = 408–415 rules/city). (c) Mean accuracy shift Δ (1993–2025 minus 1960–1992, pp ±1 SE) for all calendar rules (bars; +1.60 to +3.58 pp) versus thermal-only rules (orange squares; declining in all six cities, steepest in Wrocław at −2.8 pp).

- **Figure 3** (`figures/fig3_fdr_spatial_consistency.{png,pdf,svg}`). Statistical significance after Benjamini–Hochberg FDR correction (q < 0.05) across all 3,006 proverb–city pairs (408 significant, 13.6%). (a) Distribution of the number of cities reaching q < 0.05 per proverb (N = 501; 399 rules at 0/6), with an inset zooming into 1/6–6/6 (n = 102; 42 rules reach 6/6). (b) Top 15 nationwide rules (6/6 cities FDR < 0.05) ranked by mean lift (pp), coloured by rule mode (accuracy and baseline shown in parentheses). (c) Corresponding multidecadal accuracy shift Δ (1993–2025 minus 1960–1992, pp) for the same 15 rules.

- **Figure 4** (`figures/fig4_julian_vs_gregorian.{png,pdf,svg}`). Effect of a +10-day Julian calendar shift relative to Gregorian dates for all 19 historical proverbs flagged as `kalendarz_julianski = True` (six-city means). Bars display `Julian (+10 d) − Gregorian` accuracy difference (pp) in Period I (1960–1992, panel a; mean +1.05 pp) and the full period (1960–2025, panel b; mean +0.95 pp), with rounded `Greg.% → Jul.%` values in parentheses. Reference cases are highlighted: St. Martin (`287`), St. Gregory (`065`), St. Bartholomew (`215`), and St. Clement (`304`) improve under the +10-day shift, whereas St. Barbara (`320`) declines sharply (−15.3 pp and −13.9 pp).
