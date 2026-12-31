# Nowe przysłowia pogodowe (1993–2025): systematyczne odkrycie telekoneksji i reguł predykcyjnych

Raport wygenerowany przez [`engine/6_discover_new_proverbs.py`](../engine/6_discover_new_proverbs.py) na podstawie `meteo_6_miast_1960_2025.parquet` (144 642 rekordy dobowe, ERA5/Open-Meteo, 6 miast: Suwałki, Warszawa, Gdańsk, Wrocław, Kraków, Lublin) oraz `data/normy_wmo_1961_1990.parquet`.

## 1. Podsumowanie skanu statystycznego i kontrola wielokrotnego testowania

- **Łącznie przetestowanych hipotez (reguła × miasto) w okresie 1993–2025:** **`47,011`** (`8,324` unikalnych reguł).
- **Istotne surowo (`p < 0,05`, test dokładny Fishera jednostronny):** `9,596` (`20.4%`).
- **Po korekcie Benjamini-Hochberga wewnątrz rodziny (`FDR_rodzina < 0,05`):** **`7,244`** (`15.4%`).
- **Po rygorystycznej globalnej korekcie Benjamini-Hochberga (`FDR_global < 0,05`):** **`6,982`** (`14.9%`).

| Rodzina reguł | Liczba reguł | Testy (× miasto) | Pary FDR_rodzina<0,05 | Pary FDR_global<0,05 | Reguły ≥4/6 miast (FDR_global<0,05) | Reguły 6/6 miast (FDR_global<0,05) |
|---|---:|---:|---:|---:|---:|---:|
| **A. Krótkoterminowe (1–7 dni)** | 3,690 | 21,600 | 6,647 | 6,255 | **959** | **639** |
| **B. Miesięczne i sezonowe** | 3,528 | 18,864 | 0 | 75 | **0** | **0** |
| **C. Daty przełomowe (skan 365 dni)** | 1,106 | 6,547 | 597 | 652 | **51** | **9** |

> **Zabezpieczenia przed artefaktami:** (1) `Baseline` i test Fishera w okresie 1993–2025 wyznaczane są wyłącznie wewnątrz 1993–2025 (chroni przed pozornym zyskiem z samego ocieplenia +1,21°C lub wzrostu promieniowania krótkofalowego +7,6% względem normy 1961–1990). (2) Reguły krótkoterminowe są stratyfikowane po porach roku z sezonową medianą anomalii (brak mieszania zimy z latem). (3) Wszystkie prognozy dotyczą ściśle przyszłego okna (`t+1..t+k`), bez przecieku dnia `t`. (4) Dla reguł miesięcznych przeprowadzono dodatkowo kontrolę korelacji Spearmana po usunięciu trendu liniowego.

## 2. Top 15 współczesnych przysłów pogodowych (1993–2025, ≥4/6 miast FDR_global < 0,05)

Wybrano 15 najsilniejszych, rozłącznych (bez dublowania horyzontów 1d/3d/7d ani sąsiednich dni z tego samego klastra) i nietrywialnych (wykluczono prostą 1-dniową autokorelację tej samej zmiennej) reguł spełniających **globalną korektę Benjamini-Hochberga `FDR < 0,05` w co najmniej 4 z 6 miast**.

| # | ID reguły | Rodzina | Nowoczesne przysłowie | Skut. 93–25 | Baseline 93–25 | Lift 93–25 | OR (med.) | Miasta FDR<0,05 | Lift 60–92 | Δ Lift |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | `A|MAM|flag_zawierucha|przymrozek_3d` | A (krótkoterm.) | *„Gdy wiosną zawierucha dmucha, przez trzy dni przymrozek po niej czuwa.”* | **85.5%** | 32.2% | **+53.3 pp** | 13.18 | **6/6** | +42.9 pp | +10.4 pp |
| 2 | `A|DJF|wind=NE|cold_p2_1d` | A (krótkoterm.) | *„Gdy zimą wiatr z północnego wschodu ciągnie, chłodna anomalia wnet Polskę zagarnie.”* | **87.4%** | 49.6% | **+37.7 pp** | 7.29 | **6/6** | +34.7 pp | +3.0 pp |
| 3 | `A|DJF|dT3<=-6C|cold_p2_1d` | A (krótkoterm.) | *„Gdy w trzy zimowe dni sześć stopni ucieknie, chłód nazajutrz jeszcze nie zmięknie.”* | **87.2%** | 49.6% | **+37.6 pp** | 7.55 | **6/6** | +39.4 pp | -1.8 pp |
| 4 | `A|JJA|dT3>=+6C|warm_p2_1d` | A (krótkoterm.) | *„Gdy latem w trzy dni sześć stopni przybędzie, nazajutrz upał jeszcze nie odejdzie.”* | **87.3%** | 49.8% | **+37.5 pp** | 6.78 | **6/6** | +36.8 pp | +0.7 pp |
| 5 | `A|DJF|flag_plucha_szaruga|warm_p2_1d` | A (krótkoterm.) | *„Gdy zimą plucha i szaruga rządzi, mróz następnego dnia błądzi.”* | **86.8%** | 50.4% | **+36.4 pp** | 7.30 | **6/6** | +30.2 pp | +6.1 pp |
| 6 | `A|JJA|flag_wichura|cold_p2_1d` | A (krótkoterm.) | *„Letnia wichura upał przerywa — nazajutrz w kraju znacznie chłodniej bywa.”* | **85.5%** | 50.2% | **+35.3 pp** | 7.28 | **6/6** | +40.3 pp | -5.0 pp |
| 7 | `C|02-12|persist_T_hi->21dT_hi` | C (data) | *„Nowy Maciej dwunastego: jak w lutym dwunastego ciepło, trzy tygodnie przedwiośnie się wlekło.”* | **83.2%** | 48.5% | **+34.7 pp** | 20.22 | **6/6** | +20.3 pp | +14.4 pp |
| 8 | `A|JJA|sw<P10_wmo|cold_p2_1d` | A (krótkoterm.) | *„Gdy latem niebo ciemne i słońca brakuje, nazajutrz chłód się w kraju rozgościć próbuje.”* | **82.7%** | 50.2% | **+32.6 pp** | 5.96 | **6/6** | +28.9 pp | +3.6 pp |
| 9 | `A|JJA|wind=SE|warm_p2_1d` | A (krótkoterm.) | *„Gdy latem z południowego wschodu powieje, upał się nazajutrz rozleje.”* | **81.3%** | 49.8% | **+31.4 pp** | 5.41 | **6/6** | +34.3 pp | -2.9 pp |
| 10 | `A|JJA|sw>P90_wmo|warm_p2_1d` | A (krótkoterm.) | *„Gdy latem słońce ponad normę praży, nazajutrz też gorący dzień się przydarzy.”* | **80.4%** | 49.8% | **+30.6 pp** | 5.87 | **6/6** | +35.1 pp | -4.5 pp |
| 11 | `C|02-22|maciej_T<=0->21dT<0` | C (data) | *„Jeśli dwudziestego drugiego lutego mróz trzyma, w marcu jeszcze wróci zima.”* | **55.8%** | 30.3% | **+25.5 pp** | 34.21 | **6/6** | +12.0 pp | +13.5 pp |
| 12 | `A|DJF|flag_szadz|fog_3d` | A (krótkoterm.) | *„Gdy zimą szadź gałęzie bieli, w trzy dni mgła się znów ośmieli.”* | **52.5%** | 31.3% | **+21.2 pp** | 2.77 | **6/6** | +16.8 pp | +4.4 pp |
| 13 | `A|MAM|sw>P90_wmo|dry_le05mm_1d` | A (krótkoterm.) | *„Gdy wiosną słońce ponad miarę grzeje, i jutro deszcz z nieba nie poleje.”* | **78.6%** | 58.2% | **+20.4 pp** | 3.16 | **6/6** | +23.9 pp | -3.5 pp |
| 14 | `C|09-18|persist_T_hi->21dT_hi` | C (data) | *„Jaki osiemnasty września, takie trzy tygodnie złotej jesieni.”* | **78.1%** | 48.5% | **+29.6 pp** | 20.22 | **5/6** | +10.5 pp | +19.2 pp |
| 15 | `C|02-07|maciej_T<=0->21dT<0` | C (data) | *„Jeśli siódmego lutego mróz trzyma, do końca miesiąca nie odpuści zima.”* | **78.7%** | 53.0% | **+25.7 pp** | 9.95 | **5/6** | +18.4 pp | +7.3 pp |

### 2.1. Uzasadnienie statystyczne i mechanizm fizyczny (Top 15)

**1. *„Gdy wiosną zawierucha dmucha, przez trzy dni przymrozek po niej czuwa.”*** (`A|MAM|flag_zawierucha|przymrozek_3d`)
- **Operacjonalizacja:** [wiosna (MAM)] flaga zawierucha → przymrozek (Tmin ≤ 0 < Tmax) (+3d) | **Śr. N_warunek:** `105.0` (dni/miasto).
- **1993–2025:** skuteczność **`85.5%`** vs baseline `32.2%` (**Lift `+53.3` pp**, OR med. `13.18`, `p_med = 3.43e-29`, `q_global_med = 1.80e-27`, **`6/6` miast** z `FDR_global < 0,05`).
- **Porównanie z 1960–1992 i stabilność:** 1960–1992 skuteczność `80.1%` (Lift `+42.9` pp, `Δ Lift = +10.4` pp, istotne w `6/6` miast); podokresy współczesne: 1993–2009 `+55.0 pp`, 2010–2025 `+50.1 pp`.
- **Miasta (1993–2025):** Gdańsk: 74.6% (Lift +46.2 pp, q=3.60e-27); Kraków: 92.1% (Lift +58.9 pp, q=1.72e-30); Lublin: 82.4% (Lift +50.8 pp, q=8.04e-27); Suwałki: 90.3% (Lift +50.1 pp, q=1.64e-33); Warszawa: 81.7% (Lift +49.5 pp, q=8.69e-22); Wrocław: 92.1% (Lift +64.3 pp, q=3.52e-31).
- **Mechanizm:** Po wiosennej zamieci śnieżnej z porywami ≥50 km/h spływ arktycznego powietrza i rozpogodzenie w wyżu uruchamiają silną radiację nocną.

**2. *„Gdy zimą wiatr z północnego wschodu ciągnie, chłodna anomalia wnet Polskę zagarnie.”*** (`A|DJF|wind=NE|cold_p2_1d`)
- **Operacjonalizacja:** [zima (DJF)] wiatr północno-wschodni (NE) → anomalia T ≤ mediana (+1d) | **Śr. N_warunek:** `155.5` (dni/miasto).
- **1993–2025:** skuteczność **`87.4%`** vs baseline `49.6%` (**Lift `+37.7` pp**, OR med. `7.29`, `p_med = 5.38e-25`, `q_global_med = 2.31e-23`, **`6/6` miast** z `FDR_global < 0,05`).
- **Porównanie z 1960–1992 i stabilność:** 1960–1992 skuteczność `84.6%` (Lift `+34.7` pp, `Δ Lift = +3.0` pp, istotne w `6/6` miast); podokresy współczesne: 1993–2009 `+41.2 pp`, 2010–2025 `+35.8 pp`.
- **Miasta (1993–2025):** Gdańsk: 85.9% (Lift +36.4 pp, q=4.09e-17); Kraków: 81.6% (Lift +31.9 pp, q=1.51e-23); Lublin: 87.7% (Lift +38.2 pp, q=3.11e-23); Suwałki: 90.5% (Lift +40.9 pp, q=7.09e-24); Warszawa: 85.5% (Lift +35.9 pp, q=7.92e-21); Wrocław: 92.9% (Lift +43.1 pp, q=7.70e-25).
- **Mechanizm:** Napływ kontynentalnego powietrza polarnego lub arktycznego z sektora NE blokuje cyrkulację strefową i utrzymuje ujemną anomalię temperatury.

**3. *„Gdy w trzy zimowe dni sześć stopni ucieknie, chłód nazajutrz jeszcze nie zmięknie.”*** (`A|DJF|dT3<=-6C|cold_p2_1d`)
- **Operacjonalizacja:** [zima (DJF)] spadek Tmean ≥6°C (3d) → anomalia T ≤ mediana (+1d) | **Śr. N_warunek:** `237.2` (dni/miasto).
- **1993–2025:** skuteczność **`87.2%`** vs baseline `49.6%` (**Lift `+37.6` pp**, OR med. `7.55`, `p_med = 7.64e-37`, `q_global_med = 5.50e-35`, **`6/6` miast** z `FDR_global < 0,05`).
- **Porównanie z 1960–1992 i stabilność:** 1960–1992 skuteczność `89.3%` (Lift `+39.4` pp, `Δ Lift = -1.8` pp, istotne w `6/6` miast); podokresy współczesne: 1993–2009 `+38.9 pp`, 2010–2025 `+34.4 pp`.
- **Miasta (1993–2025):** Gdańsk: 92.2% (Lift +42.6 pp, q=1.08e-34); Kraków: 86.0% (Lift +36.3 pp, q=1.01e-38); Lublin: 87.0% (Lift +37.5 pp, q=2.15e-36); Suwałki: 90.5% (Lift +40.9 pp, q=1.21e-43); Warszawa: 85.3% (Lift +35.7 pp, q=2.52e-32); Wrocław: 82.2% (Lift +32.4 pp, q=1.42e-24).
- **Mechanizm:** Silny 3-dobowy spadek temperatury oznacza wtargnięcie świeżej zimnej masy powietrza o wysokiej trwałości w horyzoncie 24–72 h.

**4. *„Gdy latem w trzy dni sześć stopni przybędzie, nazajutrz upał jeszcze nie odejdzie.”*** (`A|JJA|dT3>=+6C|warm_p2_1d`)
- **Operacjonalizacja:** [lato (JJA)] wzrost Tmean ≥6°C (3d) → anomalia T > mediana (+1d) | **Śr. N_warunek:** `102.8` (dni/miasto).
- **1993–2025:** skuteczność **`87.3%`** vs baseline `49.8%` (**Lift `+37.5` pp**, OR med. `6.78`, `p_med = 2.01e-15`, `q_global_med = 5.06e-14`, **`6/6` miast** z `FDR_global < 0,05`).
- **Porównanie z 1960–1992 i stabilność:** 1960–1992 skuteczność `86.9%` (Lift `+36.8` pp, `Δ Lift = +0.7` pp, istotne w `6/6` miast); podokresy współczesne: 1993–2009 `+37.6 pp`, 2010–2025 `+37.1 pp`.
- **Miasta (1993–2025):** Gdańsk: 94.0% (Lift +44.2 pp, q=6.14e-14); Kraków: 82.0% (Lift +32.1 pp, q=1.91e-11); Lublin: 86.5% (Lift +36.6 pp, q=3.99e-14); Suwałki: 88.8% (Lift +38.9 pp, q=2.08e-12); Warszawa: 86.3% (Lift +36.5 pp, q=9.35e-17); Wrocław: 86.3% (Lift +36.5 pp, q=1.09e-17).
- **Mechanizm:** Szybki trzydniowy skok temperatury latem sygnalizuje rozbudowę grzbietu wyżowego i fale gorąca o silnej inercji.

**5. *„Gdy zimą plucha i szaruga rządzi, mróz następnego dnia błądzi.”*** (`A|DJF|flag_plucha_szaruga|warm_p2_1d`)
- **Operacjonalizacja:** [zima (DJF)] flaga plucha_szaruga → anomalia T > mediana (+1d) | **Śr. N_warunek:** `73.2` (dni/miasto).
- **1993–2025:** skuteczność **`86.8%`** vs baseline `50.4%` (**Lift `+36.4` pp**, OR med. `7.30`, `p_med = 4.19e-10`, `q_global_med = 7.04e-09`, **`6/6` miast** z `FDR_global < 0,05`).
- **Porównanie z 1960–1992 i stabilność:** 1960–1992 skuteczność `80.3%` (Lift `+30.2` pp, `Δ Lift = +6.1` pp, istotne w `6/6` miast); podokresy współczesne: 1993–2009 `+38.9 pp`, 2010–2025 `+32.7 pp`.
- **Miasta (1993–2025):** Gdańsk: 87.3% (Lift +36.9 pp, q=6.69e-10); Kraków: 83.3% (Lift +33.0 pp, q=1.34e-08); Lublin: 90.1% (Lift +39.6 pp, q=3.32e-13); Suwałki: 88.2% (Lift +37.8 pp, q=1.47e-07); Warszawa: 90.5% (Lift +40.2 pp, q=2.07e-12); Wrocław: 81.0% (Lift +30.7 pp, q=5.41e-08).
- **Mechanizm:** Trzydniowa deszczowa szaruga z niskim promieniowaniem to podpis aktywnej cyrkulacji zachodniej (NAO+), która tłumi mrozy.

**6. *„Letnia wichura upał przerywa — nazajutrz w kraju znacznie chłodniej bywa.”*** (`A|JJA|flag_wichura|cold_p2_1d`)
- **Operacjonalizacja:** [lato (JJA)] flaga wichura → anomalia T ≤ mediana (+1d) | **Śr. N_warunek:** `78.2` (dni/miasto).
- **1993–2025:** skuteczność **`85.5%`** vs baseline `50.2%` (**Lift `+35.3` pp**, OR med. `7.28`, `p_med = 2.62e-11`, `q_global_med = 4.81e-10`, **`6/6` miast** z `FDR_global < 0,05`).
- **Porównanie z 1960–1992 i stabilność:** 1960–1992 skuteczność `90.2%` (Lift `+40.3` pp, `Δ Lift = -5.0` pp, istotne w `6/6` miast); podokresy współczesne: 1993–2009 `+39.6 pp`, 2010–2025 `+34.0 pp`.
- **Miasta (1993–2025):** Gdańsk: 83.3% (Lift +33.1 pp, q=1.41e-12); Kraków: 72.2% (Lift +22.1 pp, q=6.23e-03); Lublin: 86.3% (Lift +36.2 pp, q=9.60e-10); Suwałki: 88.9% (Lift +38.7 pp, q=7.32e-14); Warszawa: 93.4% (Lift +43.2 pp, q=4.66e-15); Wrocław: 88.7% (Lift +38.5 pp, q=1.86e-09).
- **Mechanizm:** Silne letnie porywy (≥60 km/h) towarzyszą przejściu chłodnego frontu atlantyckiego, przynosząc gwałtowny spadek anomalii temperatury.

**7. *„Nowy Maciej dwunastego: jak w lutym dwunastego ciepło, trzy tygodnie przedwiośnie się wlekło.”*** (`C|02-12|persist_T_hi->21dT_hi`)
- **Operacjonalizacja:** Data 12.02: T_anom > med → średnia +21 dni > med | **Śr. N_warunek:** `15.8` (lata/miasto).
- **1993–2025:** skuteczność **`83.2%`** vs baseline `48.5%` (**Lift `+34.7` pp**, OR med. `20.22`, `p_med = 3.41e-04`, `q_global_med = 3.06e-03`, **`6/6` miast** z `FDR_global < 0,05`).
- **Porównanie z 1960–1992 i stabilność:** 1960–1992 skuteczność `68.8%` (Lift `+20.3` pp, `Δ Lift = +14.4` pp, istotne w `2/6` miast); podokresy współczesne: 1993–2009 `+33.9 pp`, 2010–2025 `+31.2 pp`.
- **Miasta (1993–2025):** Gdańsk: 81.2% (Lift +32.8 pp, q=3.06e-03); Kraków: 81.2% (Lift +32.8 pp, q=3.06e-03); Lublin: 81.2% (Lift +32.8 pp, q=3.06e-03); Suwałki: 81.2% (Lift +32.8 pp, q=3.06e-03); Warszawa: 86.7% (Lift +38.2 pp, q=7.56e-04); Wrocław: 87.5% (Lift +39.0 pp, q=1.57e-04).
- **Mechanizm:** Przesunięcie punktu przełomowego z tradycyjnego 24.02 (św. Macieja) o 12 dni wcześniej, na 12.02 (ok. św. Scholastyki / Benedykta): najsilniejsza w roku blokada reżimu termicznego na kolejne 21 dni.

**8. *„Gdy latem niebo ciemne i słońca brakuje, nazajutrz chłód się w kraju rozgościć próbuje.”*** (`A|JJA|sw<P10_wmo|cold_p2_1d`)
- **Operacjonalizacja:** [lato (JJA)] Rsw < P10 WMO → anomalia T ≤ mediana (+1d) | **Śr. N_warunek:** `214.8` (dni/miasto).
- **1993–2025:** skuteczność **`82.7%`** vs baseline `50.2%` (**Lift `+32.6` pp**, OR med. `5.96`, `p_med = 7.16e-22`, `q_global_med = 2.56e-20`, **`6/6` miast** z `FDR_global < 0,05`).
- **Porównanie z 1960–1992 i stabilność:** 1960–1992 skuteczność `78.8%` (Lift `+28.9` pp, `Δ Lift = +3.6` pp, istotne w `6/6` miast); podokresy współczesne: 1993–2009 `+28.4 pp`, 2010–2025 `+37.4 pp`.
- **Miasta (1993–2025):** Gdańsk: 75.8% (Lift +25.6 pp, q=3.69e-16); Kraków: 86.8% (Lift +36.6 pp, q=2.58e-28); Lublin: 87.2% (Lift +37.2 pp, q=1.07e-32); Suwałki: 78.0% (Lift +27.8 pp, q=3.02e-16); Warszawa: 81.2% (Lift +30.9 pp, q=5.11e-20); Wrocław: 87.4% (Lift +37.1 pp, q=2.48e-28).
- **Mechanizm:** Skrajnie niskie promieniowanie krótkofalowe latem (Rsw < P10 WMO) oznacza zwartą pokrywę chmur frontalnych i brak nagrzewania powierzchni, utrzymując chłodną anomalię kolejnego dnia (efekt silniejszy o +3,7 pp niż w latach 1960–1992).

**9. *„Gdy latem z południowego wschodu powieje, upał się nazajutrz rozleje.”*** (`A|JJA|wind=SE|warm_p2_1d`)
- **Operacjonalizacja:** [lato (JJA)] wiatr południowo-wschodni (SE) → anomalia T > mediana (+1d) | **Śr. N_warunek:** `276.7` (dni/miasto).
- **1993–2025:** skuteczność **`81.3%`** vs baseline `49.8%` (**Lift `+31.4` pp**, OR med. `5.41`, `p_med = 1.13e-27`, `q_global_med = 5.45e-26`, **`6/6` miast** z `FDR_global < 0,05`).
- **Porównanie z 1960–1992 i stabilność:** 1960–1992 skuteczność `84.4%` (Lift `+34.3` pp, `Δ Lift = -2.9` pp, istotne w `6/6` miast); podokresy współczesne: 1993–2009 `+31.2 pp`, 2010–2025 `+32.8 pp`.
- **Miasta (1993–2025):** Gdańsk: 83.4% (Lift +33.6 pp, q=1.09e-25); Kraków: 77.2% (Lift +27.3 pp, q=2.20e-15); Lublin: 84.5% (Lift +34.6 pp, q=5.47e-39); Suwałki: 78.0% (Lift +28.2 pp, q=4.54e-24); Warszawa: 81.6% (Lift +31.8 pp, q=1.36e-32); Wrocław: 82.9% (Lift +33.1 pp, q=5.36e-36).
- **Mechanizm:** Sektor SE w lecie transportuje nagrzane powietrze zwrotnikowe lub kontynentalne znad Bałkanów i Ukrainy — efekt odwrotny niż zimą.

**10. *„Gdy latem słońce ponad normę praży, nazajutrz też gorący dzień się przydarzy.”*** (`A|JJA|sw>P90_wmo|warm_p2_1d`)
- **Operacjonalizacja:** [lato (JJA)] Rsw > P90 WMO → anomalia T > mediana (+1d) | **Śr. N_warunek:** `634.7` (dni/miasto).
- **1993–2025:** skuteczność **`80.4%`** vs baseline `49.8%` (**Lift `+30.6` pp**, OR med. `5.87`, `p_med = 5.94e-72`, `q_global_med = 1.24e-69`, **`6/6` miast** z `FDR_global < 0,05`).
- **Porównanie z 1960–1992 i stabilność:** 1960–1992 skuteczność `85.2%` (Lift `+35.1` pp, `Δ Lift = -4.5` pp, istotne w `6/6` miast); podokresy współczesne: 1993–2009 `+35.3 pp`, 2010–2025 `+26.4 pp`.
- **Miasta (1993–2025):** Gdańsk: 82.2% (Lift +32.4 pp, q=3.86e-64); Kraków: 79.2% (Lift +29.3 pp, q=1.76e-70); Lublin: 80.3% (Lift +30.4 pp, q=9.14e-72); Suwałki: 78.3% (Lift +28.5 pp, q=7.91e-59); Warszawa: 81.1% (Lift +31.3 pp, q=2.31e-69); Wrocław: 81.6% (Lift +31.8 pp, q=6.22e-78).
- **Mechanizm:** Skrajnie wysokie promieniowanie krótkofalowe latem (Rsw > P90 WMO) świadczy o silnej blokadzie wyżowej z bezchmurnym niebem i wysokim dopływem energii, która podtrzymuje dodatnią anomalię termiczną kolejnej doby (6/6 miast FDR < 0,05).

**11. *„Jeśli dwudziestego drugiego lutego mróz trzyma, w marcu jeszcze wróci zima.”*** (`C|02-22|maciej_T<=0->21dT<0`)
- **Operacjonalizacja:** Data 22.02: Tmean ≤ 0°C → średnia +21 dni < 0°C | **Śr. N_warunek:** `16.7` (lata/miasto).
- **1993–2025:** skuteczność **`55.8%`** vs baseline `30.3%` (**Lift `+25.5` pp**, OR med. `34.21`, `p_med = 1.88e-03`, `q_global_med = 1.47e-02`, **`6/6` miast** z `FDR_global < 0,05`).
- **Porównanie z 1960–1992 i stabilność:** 1960–1992 skuteczność `64.0%` (Lift `+12.0` pp, `Δ Lift = +13.5` pp, istotne w `2/6` miast); podokresy współczesne: 1993–2009 `+18.6 pp`, 2010–2025 `+34.5 pp`.
- **Miasta (1993–2025):** Gdańsk: 52.9% (Lift +25.7 pp, q=5.46e-03); Kraków: 53.3% (Lift +26.1 pp, q=2.40e-02); Lublin: 61.1% (Lift +27.8 pp, q=1.58e-03); Suwałki: 66.7% (Lift +18.2 pp, q=4.83e-02); Warszawa: 58.8% (Lift +28.5 pp, q=1.99e-03); Wrocław: 41.7% (Lift +26.5 pp, q=2.55e-02).
- **Mechanizm:** Przesunięty o 2 dni wariant absolutnego progu św. Macieja (Tmean ≤ 0°C → 21d Tmean < 0°C), choć w ocieplonym klimacie znacznie słabszy niż dawniej.

**12. *„Gdy zimą szadź gałęzie bieli, w trzy dni mgła się znów ośmieli.”*** (`A|DJF|flag_szadz|fog_3d`)
- **Operacjonalizacja:** [zima (DJF)] flaga szadz → mgła (+3d) | **Śr. N_warunek:** `243.3` (dni/miasto).
- **1993–2025:** skuteczność **`52.5%`** vs baseline `31.3%` (**Lift `+21.2` pp**, OR med. `2.77`, `p_med = 2.36e-11`, `q_global_med = 4.36e-10`, **`6/6` miast** z `FDR_global < 0,05`).
- **Porównanie z 1960–1992 i stabilność:** 1960–1992 skuteczność `49.3%` (Lift `+16.8` pp, `Δ Lift = +4.4` pp, istotne w `6/6` miast); podokresy współczesne: 1993–2009 `+20.2 pp`, 2010–2025 `+22.9 pp`.
- **Miasta (1993–2025):** Gdańsk: 36.5% (Lift +14.7 pp, q=4.33e-04); Kraków: 58.1% (Lift +25.4 pp, q=7.43e-21); Lublin: 50.5% (Lift +15.9 pp, q=9.36e-08); Suwałki: 62.5% (Lift +24.3 pp, q=1.59e-18); Warszawa: 54.1% (Lift +20.2 pp, q=8.71e-10); Wrocław: 53.1% (Lift +26.4 pp, q=1.33e-14).
- **Mechanizm:** Szadź powstaje w płytkiej, wilgotnej warstwie inwersyjnej przy słabym wietrze — w zimowym wyżu sprzyja to nawrotom mgieł (nawet w samej DJF).

**13. *„Gdy wiosną słońce ponad miarę grzeje, i jutro deszcz z nieba nie poleje.”*** (`A|MAM|sw>P90_wmo|dry_le05mm_1d`)
- **Operacjonalizacja:** [wiosna (MAM)] Rsw > P90 WMO → sucho (≤0,5 mm) (+1d) | **Śr. N_warunek:** `558.2` (dni/miasto).
- **1993–2025:** skuteczność **`78.6%`** vs baseline `58.2%` (**Lift `+20.4` pp**, OR med. `3.16`, `p_med = 3.02e-27`, `q_global_med = 1.42e-25`, **`6/6` miast** z `FDR_global < 0,05`).
- **Porównanie z 1960–1992 i stabilność:** 1960–1992 skuteczność `78.1%` (Lift `+23.9` pp, `Δ Lift = -3.5` pp, istotne w `6/6` miast); podokresy współczesne: 1993–2009 `+22.4 pp`, 2010–2025 `+18.7 pp`.
- **Miasta (1993–2025):** Gdańsk: 82.7% (Lift +22.3 pp, q=3.34e-36); Kraków: 75.9% (Lift +22.4 pp, q=7.70e-29); Lublin: 77.3% (Lift +20.0 pp, q=2.84e-25); Suwałki: 78.8% (Lift +18.4 pp, q=1.77e-22); Warszawa: 80.1% (Lift +21.1 pp, q=5.44e-31); Wrocław: 76.9% (Lift +18.2 pp, q=4.61e-22).
- **Mechanizm:** Wiosenne dni z promieniowaniem krótkofalowym powyżej P90 WMO wskazują na silną blokadę wyżową, która skutecznie tłumi opady w kolejnej dobie (6/6 miast FDR < 0,05).

**14. *„Jaki osiemnasty września, takie trzy tygodnie złotej jesieni.”*** (`C|09-18|persist_T_hi->21dT_hi`)
- **Operacjonalizacja:** Data 18.09: T_anom > med → średnia +21 dni > med | **Śr. N_warunek:** `16.0` (lata/miasto).
- **1993–2025:** skuteczność **`78.1%`** vs baseline `48.5%` (**Lift `+29.6` pp**, OR med. `20.22`, `p_med = 3.41e-04`, `q_global_med = 3.06e-03`, **`5/6` miast** z `FDR_global < 0,05`).
- **Porównanie z 1960–1992 i stabilność:** 1960–1992 skuteczność `59.0%` (Lift `+10.5` pp, `Δ Lift = +19.2` pp, istotne w `0/6` miast); podokresy współczesne: 1993–2009 `+22.3 pp`, 2010–2025 `+32.7 pp`.
- **Miasta (1993–2025):** Gdańsk: 75.0% (Lift +26.5 pp, q=2.87e-02); Kraków: 81.2% (Lift +32.8 pp, q=3.06e-03); Lublin: 81.2% (Lift +32.8 pp, q=3.06e-03); Suwałki: 81.2% (Lift +32.8 pp, q=3.06e-03); Warszawa: 81.2% (Lift +32.8 pp, q=3.06e-03); Wrocław: 68.8% (Lift +20.3 pp, q=1.42e-01).
- **Mechanizm:** Silny jesienny punkt trwałości reżimu termicznego (ok. św. Stanisława Kostki): wysoka temperatura 18.09 wiąże się z ciepłym przełomem września i października.

**15. *„Jeśli siódmego lutego mróz trzyma, do końca miesiąca nie odpuści zima.”*** (`C|02-07|maciej_T<=0->21dT<0`)
- **Operacjonalizacja:** Data 07.02: Tmean ≤ 0°C → średnia +21 dni < 0°C | **Śr. N_warunek:** `16.5` (lata/miasto).
- **1993–2025:** skuteczność **`78.7%`** vs baseline `53.0%` (**Lift `+25.7` pp**, OR med. `9.95`, `p_med = 4.17e-03`, `q_global_med = 2.98e-02`, **`5/6` miast** z `FDR_global < 0,05`).
- **Porównanie z 1960–1992 i stabilność:** 1960–1992 skuteczność `87.6%` (Lift `+18.4` pp, `Δ Lift = +7.3` pp, istotne w `2/6` miast); podokresy współczesne: 1993–2009 `+36.9 pp`, 2010–2025 `+19.0 pp`.
- **Miasta (1993–2025):** Gdańsk: 84.6% (Lift +36.1 pp, q=9.11e-03); Kraków: 68.8% (Lift +17.2 pp, q=2.69e-01); Lublin: 82.4% (Lift +24.8 pp, q=2.87e-02); Suwałki: 80.0% (Lift +19.4 pp, q=4.50e-02); Warszawa: 83.3% (Lift +28.8 pp, q=3.34e-03); Wrocław: 73.3% (Lift +27.9 pp, q=3.09e-02).
- **Mechanizm:** Wczesnolutowy odpowiednik absolutnego warunku św. Macieja (Tmean ≤ 0°C → średnia +21 dni < 0°C): w latach 1993–2025 daje 78,7% skuteczności (+25,7 pp ponad bazę 53,0%, 5/6 miast FDR < 0,05; +7,3 pp wyższy Lift niż w 1960–1992).

## 3. Rodzina A — reguły krótkoterminowe (przegląd dodatkowy)

### 3.1. Najsilniejsze reguły kierunku wiatru (8 sektorów, 1993–2025 vs 1960–1992)

| ID reguły | Opis | Skut. 93–25 | Base 93–25 | Lift 93–25 | Lift 60–92 | Δ Lift | Miasta FDR<0,05 |
|---|---|---:|---:|---:|---:|---:|---:|
| `A|DJF|wind=NE|cold_p2_1d` | [zima (DJF)] wiatr północno-wschodni (NE) → anomalia T ≤ mediana (+1d) | 87.4% | 49.6% | **+37.7 pp** | +34.7 pp | +3.0 pp | 6/6 |
| `A|DJF|wind=NE|cold_p2_3d` | [zima (DJF)] wiatr północno-wschodni (NE) → anomalia T ≤ mediana (+3d) | 86.1% | 49.7% | **+36.3 pp** | +33.6 pp | +2.7 pp | 6/6 |
| `A|DJF|wind=E|cold_p2_1d` | [zima (DJF)] wiatr wschodni (E) → anomalia T ≤ mediana (+1d) | 85.4% | 49.6% | **+35.8 pp** | +30.6 pp | +5.2 pp | 6/6 |
| `A|DJF|wind=N|cold_p2_1d` | [zima (DJF)] wiatr północny (N) → anomalia T ≤ mediana (+1d) | 85.0% | 49.6% | **+35.4 pp** | +32.5 pp | +2.9 pp | 6/6 |
| `A|DJF|wind=E|cold_p2_3d` | [zima (DJF)] wiatr wschodni (E) → anomalia T ≤ mediana (+3d) | 84.3% | 49.7% | **+34.6 pp** | +29.5 pp | +5.1 pp | 6/6 |
| `A|DJF|wind=NE|cold_p2_7d` | [zima (DJF)] wiatr północno-wschodni (NE) → anomalia T ≤ mediana (+7d) | 82.2% | 50.2% | **+31.9 pp** | +31.5 pp | +0.4 pp | 6/6 |
| `A|JJA|wind=SE|warm_p2_1d` | [lato (JJA)] wiatr południowo-wschodni (SE) → anomalia T > mediana (+1d) | 81.3% | 49.8% | **+31.4 pp** | +34.3 pp | -2.9 pp | 6/6 |
| `A|DJF|wind=E|cold_p2_7d` | [zima (DJF)] wiatr wschodni (E) → anomalia T ≤ mediana (+7d) | 81.6% | 50.2% | **+31.4 pp** | +26.7 pp | +4.7 pp | 6/6 |
| `A|DJF|wind=N|cold_p2_3d` | [zima (DJF)] wiatr północny (N) → anomalia T ≤ mediana (+3d) | 81.1% | 49.7% | **+31.3 pp** | +30.0 pp | +1.4 pp | 6/6 |
| `A|JJA|wind=E|warm_p2_1d` | [lato (JJA)] wiatr wschodni (E) → anomalia T > mediana (+1d) | 78.7% | 49.8% | **+28.9 pp** | +29.3 pp | -0.4 pp | 6/6 |
| `A|SON|wind=NW|cold_p2_1d` | [jesień (SON)] wiatr północno-zachodni (NW) → anomalia T ≤ mediana (+1d) | 77.7% | 49.9% | **+27.8 pp** | +28.3 pp | -0.5 pp | 6/6 |
| `A|MAM|wind=SE|warm_p2_1d` | [wiosna (MAM)] wiatr południowo-wschodni (SE) → anomalia T > mediana (+1d) | 77.2% | 49.8% | **+27.5 pp** | +26.5 pp | +1.0 pp | 6/6 |
| `A|JJA|wind=E|warm_p2_3d` | [lato (JJA)] wiatr wschodni (E) → anomalia T > mediana (+3d) | 77.4% | 50.0% | **+27.4 pp** | +26.8 pp | +0.6 pp | 6/6 |
| `A|DJF|wind=N|cold_p2_7d` | [zima (DJF)] wiatr północny (N) → anomalia T ≤ mediana (+7d) | 77.1% | 50.2% | **+26.9 pp** | +27.1 pp | -0.1 pp | 6/6 |
| `A|MAM|wind=S|warm_p2_1d` | [wiosna (MAM)] wiatr południowy (S) → anomalia T > mediana (+1d) | 75.3% | 49.8% | **+25.5 pp** | +24.1 pp | +1.3 pp | 6/6 |

### 3.2. Wykluczone z Top 15: silna autokorelacja tej samej zmiennej (dla przejrzystości)

| ID reguły | Opis | Skut. 93–25 | Base 93–25 | Lift 93–25 | Lift 60–92 |
|---|---|---:|---:|---:|---:|
| `A|SON|flag_przymrozek|przymrozek_3d` | [jesień (SON)] flaga przymrozek → przymrozek (Tmin ≤ 0 < Tmax) (+3d) | 78.4% | 19.6% | +58.8 pp | +53.9 pp |
| `A|SON|flag_przymrozek|przymrozek_7d` | [jesień (SON)] flaga przymrozek → przymrozek (Tmin ≤ 0 < Tmax) (+7d) | 87.2% | 30.1% | +57.1 pp | +52.9 pp |
| `A|ALL|flag_przymrozek|przymrozek_7d` | [cały rok] flaga przymrozek → przymrozek (Tmin ≤ 0 < Tmax) (+7d) | 91.2% | 39.2% | +52.0 pp | +50.0 pp |
| `A|ALL|flag_przymrozek|przymrozek_3d` | [cały rok] flaga przymrozek → przymrozek (Tmin ≤ 0 < Tmax) (+3d) | 80.8% | 29.0% | +51.8 pp | +50.6 pp |
| `A|SON|flag_przymrozek|przymrozek_1d` | [jesień (SON)] flaga przymrozek → przymrozek (Tmin ≤ 0 < Tmax) (+1d) | 61.8% | 11.3% | +50.5 pp | +47.6 pp |
| `A|MAM|flag_przymrozek|przymrozek_3d` | [wiosna (MAM)] flaga przymrozek → przymrozek (Tmin ≤ 0 < Tmax) (+3d) | 80.8% | 32.2% | +48.6 pp | +43.4 pp |
| `A|MAM|flag_przymrozek|przymrozek_1d` | [wiosna (MAM)] flaga przymrozek → przymrozek (Tmin ≤ 0 < Tmax) (+1d) | 70.5% | 22.0% | +48.5 pp | +43.2 pp |
| `A|ALL|flag_przymrozek|przymrozek_1d` | [cały rok] flaga przymrozek → przymrozek (Tmin ≤ 0 < Tmax) (+1d) | 64.8% | 18.1% | +46.7 pp | +44.8 pp |

## 4. Rodzina B — reguły miesięczne i sezonowe (M → M+1, M+2, pora roku)

**Kluczowy wynik ujemny (dyscyplina statystyczna):** po korekcie Benjamini-Hochberga liczba reguł miesięcznych i sezonowych osiągających `≥4/6 miast FDR < 0,05` wynosi **`0`** (globalnie) oraz **`0`** (w obrębie samej rodziny B). Uwaga metodologiczna: w pojedynczych parach (np. `M07:Rsw → M09:T`) kolumna `FDR_global` wykazuje `3/6` miast wyłącznie przez efekt skali globalnej procedury BH — 6 255 bardzo silnych sygnałów z rodziny A podnosi próg odcięcia `p` dla całego połączonego zbioru, podczas gdy miarodajny test wewnątrz samej rodziny B (`FDR_rodzina < 0,05`) daje **`0` par**. Przy `N = 33` latach na miasto (1993–2025) moc jednostronnego testu Fishera jest zbyt niska, by po tysiącach porównań wyłowić pewne reguły binarne `M → M+1/pora` bez ryzyka fałszywych odkryć — dlatego **żadna reguła miesięczna nie została sztucznie wprowadzona do Top 15**. Poniżej zestawiono najsilniejsze kandydatki wg surowego `p < 0,05` oraz kontrolę ciągłą Spearmana **po usunięciu trendu liniowego**.

### 4.1. Najsilniejsze kandydatki binarne (surowe `p < 0,05`, `FDR_rodzina`: 0 istotnych par)

| ID reguły | Opis | Skut. 93–25 | Base 93–25 | Lift 93–25 | Lift 60–92 | p_med | Miasta p<0,05 | Miasta FDR_rodzina<0,05 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `B|M07->M09|Rsw_anom<=med|T_anom<=med` | Lipiec (bardziej pochmurny niż mediana) → wrzesień (anomalia T ≤ mediana) | 72.5% | 51.5% | +21.0 pp | +11.2 pp | 0.0156 | 5/6 | 0/6 |
| `B|M07->M09|Rsw_anom>med|T_anom>med` | Lipiec (słoneczniejszy niż mediana) → wrzesień (anomalia T > mediana) | 70.8% | 48.5% | +22.3 pp | +11.9 pp | 0.0156 | 5/6 | 0/6 |
| `B|M02->M03|T_bot33|T_anom<=med` | Luty (najchłodniejszy tercyl) → marzec (anomalia T ≤ mediana) | 80.3% | 51.5% | +28.8 pp | +31.8 pp | 0.0167 | 5/6 | 0/6 |
| `B|M06->SON|Rsw_bot33|Rsw_anom<=med` | Czerwiec (najciemniejszy tercyl) → jesień (SON) (Rsw ≤ mediana) | 80.3% | 51.5% | +28.8 pp | +10.6 pp | 0.0167 | 4/6 | 0/6 |
| `B|M01->M03|P_anom<=med|T_anom<=med` | Styczeń (suchszy niż mediana) → marzec (anomalia T ≤ mediana) | 68.0% | 51.5% | +16.5 pp | -4.5 pp | 0.0272 | 4/6 | 0/6 |
| `B|M01->M03|P_anom>med|T_anom>med` | Styczeń (wilgotniejszy niż mediana) → marzec (anomalia T > mediana) | 66.2% | 48.5% | +17.8 pp | -4.7 pp | 0.0272 | 4/6 | 0/6 |
| `B|M12->M01|wiatr_dom=SW|T_anom>med` | Grudzień (wiatr dom. południowo-zachodni (SW)) → styczeń (anomalia T > mediana) | 60.5% | 46.9% | +13.6 pp | +10.9 pp | 0.0428 | 3/6 | 0/6 |
| `B|M09->DJF|Rsw_anom>med|P_anom>med` | Wrzesień (słoneczniejszy niż mediana) → zima (DJF) (opad > mediana) | 64.4% | 50.0% | +14.4 pp | +10.8 pp | 0.0469 | 3/6 | 0/6 |
| `B|M09->DJF|Rsw_anom<=med|P_anom<=med` | Wrzesień (bardziej pochmurny niż mediana) → zima (DJF) (opad ≤ mediana) | 62.7% | 50.0% | +12.7 pp | +10.0 pp | 0.0469 | 3/6 | 0/6 |
| `B|M02->M03|T_bot33|P_anom<=med` | Luty (najchłodniejszy tercyl) → marzec (opad ≤ mediana) | 74.2% | 51.5% | +22.7 pp | +9.1 pp | 0.0519 | 3/6 | 0/6 |
| `B|M09->M10|T_bot33|P_anom<=med` | Wrzesień (najchłodniejszy tercyl) → październik (opad ≤ mediana) | 74.2% | 51.5% | +22.7 pp | +3.0 pp | 0.0519 | 3/6 | 0/6 |
| `B|M06->M08|T_bot33|T_anom<=med` | Czerwiec (najchłodniejszy tercyl) → sierpień (anomalia T ≤ mediana) | 71.2% | 51.5% | +19.7 pp | -5.1 pp | 0.0519 | 3/6 | 0/6 |

### 4.2. Kontrola ciągła: najsilniejsze korelacje Spearmana po liniowym detrendowaniu (1993–2025 vs 1960–1992)

| Para (M → cel) | Śr. r (93–25, detrend.) | p_med (93–25) | q_BH (p_med) | Miasta p<0,05 | Śr. r (60–92, detrend.) |
|---|---:|---:|---:|---:|---:|
| `M02:T_anom → M03:T_anom` | **+0.448** | 0.0130 | 0.847 | 6/6 | +0.571 |
| `M07:Rsw_anom → M09:T_anom` | **+0.397** | 0.0241 | 0.847 | 4/6 | +0.308 |
| `M09:Rsw_anom → DJF:P_anom` | **+0.338** | 0.0255 | 0.847 | 4/6 | +0.292 |
| `M07:T_anom → M09:T_anom` | **+0.366** | 0.0377 | 0.847 | 4/6 | +0.378 |
| `M02:Rsw_anom → M03:P_anom` | **-0.319** | 0.0465 | 0.847 | 4/6 | -0.196 |
| `M07:Rsw_anom → SON:T_anom` | **+0.366** | 0.0371 | 0.847 | 3/6 | +0.202 |
| `M02:Rsw_anom → M03:Rsw_anom` | **+0.318** | 0.0614 | 0.847 | 3/6 | +0.038 |
| `M06:Rsw_anom → SON:Rsw_anom` | **+0.303** | 0.0731 | 0.847 | 3/6 | +0.121 |
| `M12:Rsw_anom → M02:P_anom` | **+0.294** | 0.0969 | 0.847 | 3/6 | +0.071 |
| `M02:T_anom → M03:P_anom` | **+0.288** | 0.1166 | 0.847 | 3/6 | +0.148 |
| `M09:T_anom → M10:P_anom` | **+0.331** | 0.0807 | 0.847 | 2/6 | -0.034 |
| `M12:T_anom → M01:T_anom` | **+0.318** | 0.0813 | 0.847 | 2/6 | +0.316 |

## 5. Rodzina C — współczesne „daty przełomowe” (nowy św. Maciej i nowi Zimni Ogrodnicy)

### 5.1. Przesunięcie św. Macieja: profil lutego (warunek dnia `d` → kolejne 21 dni)

| Data | Typ reguły | Skut. 93–25 | Base 93–25 | Lift 93–25 | Miasta FDR<0,05 | Skut. 60–92 | Lift 60–92 | Δ Lift |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **07.02** | `persist_T_hi→21dT_hi` | 72.7% | 48.5% | **+24.2 pp** | 4/6 | 76.9% | +28.4 pp | -4.2 pp |
| **10.02** | `persist_T_hi→21dT_hi` | 78.1% | 48.5% | **+29.6 pp** | 6/6 | 69.4% | +21.0 pp | +8.7 pp |
| **11.02** | `persist_T_hi→21dT_hi` | 80.2% | 48.5% | **+31.7 pp** | 6/6 | 69.5% | +21.0 pp | +10.7 pp |
| **12.02** | `persist_T_hi→21dT_hi` | 83.2% | 48.5% | **+34.7 pp** | 6/6 | 68.8% | +20.3 pp | +14.4 pp |
| **13.02** | `persist_T_hi→21dT_hi` | 79.2% | 48.5% | **+30.7 pp** | 6/6 | 70.8% | +22.3 pp | +8.3 pp |
| **14.02** | `persist_T_hi→21dT_hi` | 76.0% | 48.5% | **+27.6 pp** | 4/6 | 71.6% | +23.1 pp | +4.4 pp |
| **21.02** | `persist_T_hi→21dT_hi` | 78.1% | 48.5% | **+29.6 pp** | 5/6 | 65.0% | +16.5 pp | +13.1 pp |
| **22.02** | `persist_T_hi→21dT_hi` | 71.9% | 48.5% | **+23.4 pp** | 3/6 | 63.5% | +15.1 pp | +8.3 pp |
| **24.02** | `persist_T_hi→21dT_hi` | 67.7% | 48.5% | **+19.2 pp** | 1/6 | 78.1% | +29.6 pp | -10.4 pp |
| **26.02** | `persist_T_hi→21dT_hi` | 68.4% | 48.5% | **+19.9 pp** | 1/6 | 80.2% | +31.7 pp | -11.8 pp |
| **07.02** | `maciej_T<=0→21dT<0` | 78.7% | 53.0% | **+25.7 pp** | 5/6 | 87.6% | +18.4 pp | +7.3 pp |
| **10.02** | `maciej_T<=0→21dT<0` | 70.6% | 47.5% | **+23.1 pp** | 4/6 | 81.6% | +13.4 pp | +9.7 pp |
| **11.02** | `maciej_T<=0→21dT<0` | 70.6% | 45.5% | **+25.1 pp** | 4/6 | 81.4% | +14.2 pp | +10.9 pp |
| **12.02** | `maciej_T<=0→21dT<0` | 65.7% | 42.9% | **+22.8 pp** | 4/6 | 85.0% | +17.8 pp | +5.0 pp |
| **13.02** | `maciej_T<=0→21dT<0` | 67.8% | 40.9% | **+26.8 pp** | 4/6 | 85.9% | +19.3 pp | +7.6 pp |
| **14.02** | `maciej_T<=0→21dT<0` | 60.6% | 38.4% | **+22.2 pp** | 3/6 | 83.5% | +17.4 pp | +4.8 pp |
| **21.02** | `maciej_T<=0→21dT<0` | 58.5% | 31.3% | **+27.2 pp** | 5/6 | 62.6% | +10.5 pp | +16.7 pp |
| **22.02** | `maciej_T<=0→21dT<0` | 55.8% | 30.3% | **+25.5 pp** | 6/6 | 64.0% | +12.0 pp | +13.5 pp |
| **24.02** | `maciej_T<=0→21dT<0` | 49.5% | 29.3% | **+20.2 pp** | 0/6 | 73.7% | +23.7 pp | -3.4 pp |
| **26.02** | `maciej_T<=0→21dT<0` | 47.9% | 25.8% | **+22.1 pp** | 0/6 | 65.4% | +17.5 pp | +4.6 pp |

### 5.2. Przesunięcia klimatycznych dat progowych (mediana z 6 miast × 33 lata)

| Zjawisko progowe | Mediana 1960–1992 | Mediana 1993–2025 | Przesunięcie (dni) | p (Mann-Whitney) |
|---|---:|---:|---:|---:|
| **Początek termicznej wiosny (5d Tmean ≥ 5°C)** | 24.03 (DOY 83.0) | **07.03** (DOY 66.5) | **-16.5 dni** | 1.21e-09 |
| **Ostatni przymrozek wiosenny (Tmin ≤ 0°C)** | 27.04 (DOY 117.0) | **17.04** (DOY 107.0) | **-10.0 dni** | 3.30e-12 |
| **Początek termicznego lata (5d Tmean ≥ 15°C)** | 18.05 (DOY 137.5) | **12.05** (DOY 132.0) | **-5.5 dni** | 5.99e-06 |
| **Ostatni dzień gorący (Tmax ≥ 25°C)** | 31.08 (DOY 243.0) | **01.09** (DOY 244.0) | **+1.0 dni** | 9.27e-03 |
| **Koniec termicznego lata (ostatnie 5d Tmean ≥ 15°C)** | 19.09 (DOY 262.0) | **25.09** (DOY 268.0) | **+6.0 dni** | 2.47e-03 |
| **Pierwszy przymrozek jesienny (Tmin ≤ 0°C)** | 28.10 (DOY 301.0) | **27.10** (DOY 300.5) | **-0.5 dni** | 8.64e-01 |
| **Początek termicznej zimy (5d Tmean ≤ 0°C)** | 26.11 (DOY 330.0) | **27.11** (DOY 331.0) | **+1.0 dni** | 5.09e-01 |

### 5.3. Osobliwości kalendarzowe (odchylenie średniej Tmean od gładkiej krzywej ±15 dni)

| Okno kalendarzowe | Okres | Data szczytu | Odchylenie od krzywej | Tmean (°C) | P(Tmin ≤ 0°C) |
|---|---|---:|---:|---:|---:|
| Dołek zimowy (I) | 1960–1992 | **10.01** | -1.84°C | -4.92°C | 83.8% |
| Dołek kwietniowy (IV) | 1960–1992 | **27.04** | -0.89°C | 8.27°C | 19.2% |
| Dołek majowy / Ogrodnicy (V) | 1960–1992 | **25.05** | -0.83°C | 13.14°C | 0.0% |
| Dołek czerwcowy (VI) | 1960–1992 | **17.06** | -0.62°C | 15.69°C | 0.0% |
| Ciepłe babie lato (IX–XI) | 1960–1992 | **08.10** | +1.49°C | 11.72°C | 1.0% |
| Dołek zimowy (I) | 1993–2025 | **23.01** | -1.76°C | -2.99°C | 80.3% |
| Dołek kwietniowy (IV) | 1993–2025 | **20.04** | -0.80°C | 8.55°C | 14.6% |
| Dołek majowy / Ogrodnicy (V) | 1993–2025 | **16.05** | -0.88°C | 12.78°C | 0.0% |
| Dołek czerwcowy (VI) | 1993–2025 | **17.06** | -0.87°C | 16.64°C | 0.0% |
| Ciepłe babie lato (IX–XI) | 1993–2025 | **12.09** | +0.88°C | 15.93°C | 0.0% |

### 5.4. Los „Zimnych Ogrodników” (12–15.05) vs połowa kwietnia (18–24.04)

| Okno | P(Tmin ≤ 0°C) 1960–1992 | P(Tmin ≤ 0°C) 1993–2025 | Tmean 1960–1992 | Tmean 1993–2025 |
|---|---:|---:|---:|---:|
| 18–24.04 („nowi kwietniowi ogrodnicy”) | 20.4% | **10.7%** | 8.05°C | 9.46°C |
| 25–30.04 | 15.3% | **3.9%** | 8.65°C | 11.69°C |
| 01–07.05 | 5.8% | **2.1%** | 10.98°C | 12.02°C |
| 12–15.05 (tradycyjni Zimni Ogrodnicy) | 2.3% | **0.1%** | 12.90°C | 13.08°C |

## 6. Kontrola wewnętrzna (sub-sezonowa dla reguł granicznych)

Aby wykluczyć pozorny efekt przejścia z marca do maja wewnątrz wiosny (`MAM`) lub z kwietnia do lipca wewnątrz `ALL`, poniżej podano Lift reguł `flag_zawierucha → przymrozek (+3d)` oraz `flag_posucha → pogodnie (+1d)` w rozbiciu na pojedyncze miesiące (1993–2025, 6 miast):

| Reguła kontrolna | Miesiąc | Śr. N_warunek/miasto | Skuteczność | Baseline | Lift |
|---|---|---:|---:|---:|---:|
| `flag_zawierucha → przymrozek (+3d)` | Marzec | 73.3 | 88.5% | 68.6% | **+19.9 pp** |
| `flag_zawierucha → przymrozek (+3d)` | Kwiecień | 30.3 | 81.2% | 26.5% | **+54.7 pp** |
| `flag_posucha → pogodnie (+1d)` | Czerwiec | 16.0 | 60.2% | 34.4% | **+25.7 pp** |
| `flag_posucha → pogodnie (+1d)` | Lipiec | 10.8 | 61.7% | 41.7% | **+20.1 pp** |
| `flag_posucha → pogodnie (+1d)` | Sierpień | 25.0 | 63.8% | 41.6% | **+22.2 pp** |

## 7. Założenia metodologiczne i ograniczenia

1. **Rozdział okresów:** 1993–2025 (33 lata współczesne) vs 1960–1992 (33 lata referencyjne), spójnie z `engine/3_backtest_engine.py`.
2. **Korekta wielokrotnego testowania:** zastosowano dokładny test Fishera (`alternative='greater'`) i korektę Benjamini-Hochberga zarówno w ramach rodziny (`p_value_fdr_family`), jak i globalnie (`p_value_fdr_global`). Do Top 15 dopuszczono wyłącznie reguły spełniające `FDR_global < 0,05` w `≥4/6` miast.
3. **Korelacja przestrzenna miast:** 6 miast Polski leży w jednym regionie synoptycznym, więc nie sumowano ich w jedną sztucznie dużą próbę (`N × 6`). Zamiast tego raportowano liczbę miast niezależnie przekraczających próg `FDR < 0,05`.
4. **Brak sztucznych efektów trendu:** w rodzinach A i B progi binarne wyznaczono względem mediany/tercyli własnego okresu, a dla rodziny B podano dodatkowo korelację Spearmana po liniowym usunięciu trendu. Efekt europejskiego pojaśnienia (wzrost `shortwave_radiation_sum` z 10,20 do 10,98 MJ/m² między okresami) nie zawyża więc sztucznie zysku Lift.
5. **Plik CSV (`results/nowe_przyslowia_1993_2025.csv`):** zawiera wszystkie wybrane reguły Top 15 oraz pełen ranking kandydatów istotnych ogólnopolsko (≥4/6 miast FDR_global < 0,05) i top 30 kandydatów z rodziny B do dalszej eksploracji (kolumna `w_top15`).
