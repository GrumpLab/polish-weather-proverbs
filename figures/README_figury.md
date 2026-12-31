# Wykresy publikacyjne — opisy i podpisy (captions)

Wszystkie ryciny wygenerował skrypt [5_plot_figures.py](../engine/5_plot_figures.py) na podstawie `data/backtest_results.parquet`, `data/rolling_20y_results.parquet`, `data/calibration_summary.json`, `wyniki_przyslowia_6_miast.csv` i `kalibracja_i_wyniki.md`. Każda rycina istnieje w dwóch formatach: rastrowym **PNG (300 DPI)** oraz wektorowym **PDF** (osadzone czcionki TrueType, `pdf.fonttype = 42`).

Dane wejściowe obejmują dobową reanalizę **ERA5 / Open-Meteo (1960–2025)** dla 6 miast (Suwałki, Warszawa, Gdańsk, Wrocław, Kraków, Lublin) oraz lokalne normy percentylowe **WMO 1961–1990**.

---

## Rycina 1. `fig1_rolling_20y_dewaluacja.{png,pdf}`

**Podpis (PL):**  
*Dynamika sprawdzalności polskich przysłów pogodowych w 20-letnich oknach kroczących (1960–2025, krok 1 rok, 47 okien od 1960–1979 do 2006–2025). Linie przedstawiają średnią skuteczność po wszystkich parach (przysłowie × miasto) z niepustą estymatą w danym oknie, a półprzezroczyste pasy odpowiadają ±1 błędowi standardowemu średniej (SE). Porównano cztery grupy: ogół reguł (n = 2563–2617 par/okno), reguły termiczne (`temperatura`, `mroz`, `przymrozek`, `odwilz`; n = 616–671), reguły kierunku wiatru (`warunek_operator = directional`; n = 94–101) oraz reguły radiacyjne (`naslonecznienie`, `zachmurzenie` lub ontologia `pogodnie`/`pochmurno`, oparte m.in. na zmiennej `shortwave_radiation_sum`; n = 400–408). Średnia skuteczność wszystkich reguł wzrosła z 41,0% (1960–1979) do 43,9% (2006–2025; Δ = +2,92 pp), ale odpowiada za to wzrost grupy radiacyjnej z 35,2% do 50,8% (Δ = +15,60 pp) oraz niewielki wzrost w grupie wiatrowej z 34,9% do 38,3% (Δ = +3,36 pp). Reguły termiczne wykazały w tym samym czasie spadek z 46,7% do 43,7% (Δ = −3,02 pp). Pionowa linia przerywana wyznacza okno 1993–2012, od którego kolejne okna mieszczą się w całości w Okresie II (1993–2025).*

**Caption (EN):**  
*Twenty-year rolling-window predictive accuracy of Polish weather proverbs (1960–2025, 1-year step, 47 windows). Shaded bands show ±1 SE across proverb–city pairs in each window. Overall mean accuracy rises from 41.0% (1960–1979) to 43.9% (2006–2025; Δ = +2.92 pp), driven by radiative rules (`shortwave_radiation_sum`/cloudiness, 35.2%→50.8%, Δ = +15.60 pp) and directional wind rules (34.9%→38.3%, Δ = +3.36 pp), while thermal rules decline from 46.7% to 43.7% (Δ = −3.02 pp).*

**Uwaga metodologiczna:** Definicje grup odpowiadają sekcji 4–5 w `kalibracja_i_wyniki.md` (z dołączeniem `ontology_warunek` z `data/backtest_results.parquet`). W grupie radiacyjnej 2 reguły krótkoterminowe (`337`, `342`, jednostka `dni`) zwiększają próbę z 388–396 do 400–408 par/okno; nie zmienia to kierunku ani rzędu wielkości trendu (bez reguł dniowych: 35,0%→51,1%, +16,15 pp).

---

## Rycina 2. `fig2_regional_6_cities.{png,pdf}`

**Podpis (PL):**  
*Porównanie regionalne 6 miast Polski na danych 1960–2025. **Panel A:** Kalibracja reguły św. Macieja (24.02: średnia dobowa temperatura ≤ 0 °C → średnia temperatura w kolejnych 21 dniach < 0 °C) między Okresem I (1960–1992, niebieskie punkty) a Okresem II (1993–2025, ceglaste punkty). Czarne romby oznaczają wynik łączny 1960–2025, pionowe kreski lokalny baseline (1960–2025), a zielona linia przerywana poziom benchmarku prof. P. Matczaka (2020) dla północnego wschodu (~83%). W Suwałkach osiągnięto 83,3% (N = 42), a w każdym z 6 miast trafność spadła między Okresem I i II: od −18,4 pp w Warszawie (68,4%→50,0%) do −33,3 pp w Gdańsku (75,0%→41,7%). **Panel B:** Średni zysk informacyjny ponad losowość (Lift, pp ±1 SE) dla reguł kalendarzowych z N ≥ 10 lat (n = 408–415 przysłów na miasto). Najwyższy Lift zachował się w Gdańsku (+3,72 pp) i we Wrocławiu (+3,63 pp), najniższy w Suwałkach (+3,08 pp). **Panel C:** Średnia zmiana sprawdzalności Δ (1993–2025 minus 1960–1992, pp ±1 SE) dla wszystkich reguł kalendarzowych (słupki) zestawiona ze zmianą Δ wyłącznie w grupie termicznej (pomarańczowe kwadraty). Mimo dodatniej średniej ogólnej (+1,60 pp we Wrocławiu do +3,58 pp w Lublinie), napędzanej przez reguły radiacyjne, same reguły termiczne spadły w każdym z 6 miast (najsilniej we Wrocławiu: −2,8 pp).*

**Caption (EN):**  
*Regional comparison across six Polish cities (1960–2025). (A) St. Matthias (24 Feb) calibration comparing 1960–1992 vs 1993–2025, overall accuracy (diamonds), local baseline (ticks), and Matczak (2020) benchmark (~83%, Suwałki = 83.3%, N = 42). Accuracy drops in every city (−18.4 to −33.3 pp). (B) Mean Lift over baseline (pp, ±1 SE) for calendar rules with N ≥ 10 years. (C) Mean accuracy shift Δ (1993–2025 minus 1960–1992, pp ±1 SE) for all calendar rules (bars) versus thermal-only rules (squares, declining in all six cities, steepest in Wrocław at −2.8 pp).*

---

## Rycina 3. `fig3_fdr_spatial_consistency.{png,pdf}`

**Podpis (PL):**  
*Rozkład istotności statystycznej po korekcie wielokrotnego testowania Benjamini-Hochberga (FDR, q < 0,05) obejmującej wszystkie 3 006 par (501 reguł operacyjnych × 6 miast; istotnych 408 par, czyli 13,6%). **Panel A:** Liczba miast, w których dana reguła osiągnęła q < 0,05 (skala od 0/6 do 6/6). W 399 przypadkach (79,6%) reguła nie była istotna w żadnym mieście; wstawka powiększa przedział 1/6–6/6 (102 reguły), w którym 42 przysłowia (8,4% bazy) osiągnęły istotność jednocześnie we wszystkich 6 miastach. **Panel B:** Top 15 reguł ogólnopolskich (6/6 miast z q < 0,05) uszeregowanych według średniego Lift ponad baseline (pp). Kolory oznaczają tryb reguły (`kalendarzowa_bezwarunkowa`, `warunkowa`, `korelacja_zgodnosci`, `krotkoterminowa`). W nawiasach podano średnią skuteczność i baseline. **Panel C:** Odpowiadająca zmiana skuteczności Δ (1993–2025 minus 1960–1992, pp) dla tych samych 15 reguł.*

**Caption (EN):**  
*Benjamini–Hochberg FDR significance (q < 0.05) across 3,006 proverb–city pairs (408 significant, 13.6%). (A) Distribution of the number of cities reaching q < 0.05 per proverb (N = 501), with an inset zooming into 1/6–6/6 (n = 102; 42 proverbs reach 6/6). (B) Top 15 nationwide rules (6/6 cities FDR < 0.05) ranked by mean Lift (pp), colored by rule mode. (C) Corresponding accuracy change Δ (1993–2025 minus 1960–1992, pp).*

**Uwaga metodologiczna:** Reguły `219`, `205` i `190` mają średni baseline równy 0,0% w całym zbiorze 6 miast (bardzo niski odsetek dni spełniających progową anomalię przed datą reguły), co mechanicznie zawyża wskaźnik Lift mimo umiarkowanej skuteczności bezwzględnej (56,8–68,9%).

### Pełne brzmienie przysłów w Panelu B (Top 15 z 6/6 miast FDR < 0,05)

| ID | Pełny tekst przysłowia | Tryb | Skuteczność | Baseline | Lift | Δ (pp) |
|---|---|---|---:|---:|---:|---:|
| `219` | Na świętego Augustyna odchodzą już upały, a chłody się zaczynają. | `kalendarzowa_bezwarunkowa` | 68,9% | 0,0% | +68,9 pp | +3,5 |
| `058` | A po lutym marzec spieszy, koniec zimy wszystkich cieszy. | `kalendarzowa_bezwarunkowa` | 100,0% | 37,1% | +62,9 pp | +0,0 |
| `205` | Na Przemienienie Pańskie woda już chłodna i noc coraz zimniejsza. | `kalendarzowa_bezwarunkowa` | 62,1% | 0,0% | +62,1 pp | −5,0 |
| `190` | Od świętej Anki zimne wieczory i ranki. | `kalendarzowa_bezwarunkowa` | 56,8% | 0,0% | +56,8 pp | +6,6 |
| `442` | Scholastyka – mróz utyka, zanim Walenty nam zaświeci, obaczymy, mróz kark skręci. | `warunkowa` | 89,0% | 43,9% | +45,1 pp | +2,8 |
| `441` | Na św. Jacenty łamią się pod lodem pręty. | `warunkowa` | 81,0% | 39,6% | +41,4 pp | +0,1 |
| `655` | Gdy w grudniu śnieg pada, drugi rok taki sam zapowiada. | `warunkowa` | 100,0% | 59,6% | +40,4 pp | +0,0 |
| `445` | W świętego Konrada zima nie rada. | `warunkowa` | 84,7% | 46,2% | +38,5 pp | +15,6 |
| `135` | Przed Pankracym nie ma lata, po Bonifacym mróz odlata. | `kalendarzowa_bezwarunkowa` | 98,5% | 60,6% | +37,9 pp | +3,0 |
| `067` | Na świętego Kazimierza zima do morza zmierza. | `kalendarzowa_bezwarunkowa` | 74,7% | 42,4% | +32,3 pp | +19,2 |
| `065` | Na świętego Grzegorza idzie zima do morza. | `kalendarzowa_bezwarunkowa` | 87,1% | 56,3% | +30,8 pp | +9,6 |
| `657` | Pogoda na Wigilię Narodzenia, do Nowego Roku się nie zmienia. | `korelacja_zgodnosci` | 79,3% | 50,0% | +29,3 pp | −1,0 |
| `330` | Na świętego Szczepana bywa czasem zima przełamana. | `warunkowa` | 76,9% | 48,5% | +28,4 pp | +16,0 |
| `094` | Kwiecień-plecień – bo przeplata trochę zimy, trochę lata. | `warunkowa` | 100,0% | 72,2% | +27,8 pp | +0,0 |
| `352` | Gdy deszcz bąble na wodzie robi, długo padać będzie. | `krotkoterminowa` | 57,2% | 30,7% | +26,5 pp | −3,5 |

---

## Rycina 4. `fig4_julian_vs_gregorian.{png,pdf}`

**Podpis (PL):**  
*Efekt przesunięcia daty o +10 dni (wariant kalendarza juliańskiego względem gregoriańskiego) dla wszystkich 19 przysłów oznaczonych flagą `kalendarz_julianski = True` (średnia po 6 miastach). Słupki pokazują różnicę skuteczności `Jul. (+10 dni) − Greg.` w punktach procentowych w Okresie I (1960–1992, panel A; średnia +1,05 pp) oraz w całym okresie 1960–2025 (panel B; średnia +0,95 pp). W nawiasach podano zaokrąglone wartości wyjściowe `Greg.%→Jul.%`. Kolor i podświetlenie wierszy wyróżniają pięć przypadków referencyjnych: św. Marcina (`287`: +6,6 pp w 1960–1992 i +14,7 pp w 1960–2025), św. Grzegorza (`065`: +15,7 pp i +10,1 pp), św. Bartłomieja (`215`: +10,6 pp i +8,1 pp) oraz św. Klemensa (`304`: +9,5 pp i +4,4 pp), które zyskują na przesunięciu, w kontrze do św. Barbary (`320`: −15,3 pp i −13,9 pp), dla której wariant juliański pogarsza sprawdzalność.*

**Caption (EN):**  
*Effect of a +10-day Julian calendar shift versus Gregorian dates for all 19 historical proverbs flagged as `kalendarz_julianski = True` (six-city mean). Bars show `Julian − Gregorian` accuracy difference (pp) in 1960–1992 (A, mean +1.05 pp) and 1960–2025 (B, mean +0.95 pp); parentheses show rounded `Greg.%→Jul.%` values. Reference cases are highlighted: St. Martin (`287`), St. Gregory (`065`), St. Bartholomew (`215`), and St. Clement (`304`) improve, whereas St. Barbara (`320`) declines strongly under the +10-day shift.*

### Pełne brzmienie przysłów w Rycinie 4 (kolejność jak na osi Y, malejąco wg Δ 1960–2025)

| ID | Pełny tekst przysłowia | Greg. (60–92) | Jul. (60–92) | Δ (60–92) | Greg. (60–25) | Jul. (60–25) | Δ (60–25) |
|---|---|---:|---:|---:|---:|---:|---:|
| `287` | Święty Marcin na białym koniu jedzie. | 24,5% | 31,1% | +6,6 pp | 12,6% | 27,2% | +14,7 pp |
| `065` | Na świętego Grzegorza idzie zima do morza. | 82,3% | 98,0% | +15,7 pp | 87,1% | 97,2% | +10,1 pp |
| `650` | Po świętej Łucji pogoda na koniec grudnia śnieg poda. | 12,6% | 21,0% | +8,5 pp | 10,9% | 19,4% | +8,6 pp |
| `215` | Jaki Bartłomiej, taka cała jesień. | 41,4% | 52,0% | +10,6 pp | 48,2% | 56,3% | +8,1 pp |
| `055` | Święty Maciej zimę traci, albo ją bogaci. | 20,7% | 20,7% | −0,0 pp | 19,2% | 25,3% | +6,1 pp |
| `304` | Święty Klemens zimę niesie. | 13,3% | 22,8% | +9,5 pp | 11,6% | 16,0% | +4,4 pp |
| `099` | Na świętego Izydora często bywa chłodna pora. | 72,0% | 72,5% | +0,5 pp | 77,1% | 80,3% | +3,2 pp |
| `271` | Na świętego Szymona i Judy spodziewaj się śniegu i grudy. | 1,1% | 5,1% | +4,0 pp | 0,8% | 2,3% | +1,4 pp |
| `173` | Jak w dzień Matki Boskiej Jagodnej deszcz pada, to przez cały lipiec słota nie ustaje. | 24,3% | 27,9% | +3,7 pp | 27,8% | 28,2% | +0,4 pp |
| `107` | Święty Jerzy z pola śnieg bierzy. | 97,2% | 99,0% | +1,8 pp | 98,7% | 99,0% | +0,3 pp |
| `307` | Gdy święty Andrzej ze śniegiem przybieży, sto dni śnieg na polu leży. | 100,0% | 100,0% | +0,0 pp | 100,0% | 100,0% | +0,0 pp |
| `017` | Na świętego Hilarego mróz, szykuj chłopie sanie, nie wóz. | 100,0% | 100,0% | +0,0 pp | 100,0% | 99,6% | −0,4 pp |
| `243` | Gdy na świętego Michała wiatr od wschodu wieje, to zima będzie ostra i mroźna. | 14,0% | 10,7% | −3,3 pp | 6,8% | 5,3% | −1,5 pp |
| `174` | Gdy w Nawiedzenie Panny deszcz z nieba popłynie, przez czterdzieści dni słota ziemi nie ominie. | 24,8% | 27,4% | +2,6 pp | 27,2% | 24,1% | −3,1 pp |
| `183` | Gdy na świętego Eliasza zagrzmi, to przez całe lato burze będą biły. | 89,4% | 82,4% | −7,0 pp | 89,2% | 85,9% | −3,3 pp |
| `322` | Na świętego Mikołaja rozbestwia się zima cała. | 8,7% | 2,2% | −6,5 pp | 5,5% | 1,4% | −4,1 pp |
| `049` | Na świętą Agatę wysuszy na płocie szmatę. | 62,1% | 61,8% | −0,2 pp | 64,6% | 60,4% | −4,1 pp |
| `187` | Jaki Jakub przed południem, taka zima przed Godami; jaki po południu, taka po Godach. | 57,6% | 46,5% | −11,1 pp | 57,9% | 49,2% | −8,7 pp |
| `320` | Święta Barbara po lodzie, Boże Narodzenie po wodzie. | 41,3% | 26,0% | −15,3 pp | 44,5% | 30,6% | −13,9 pp |
