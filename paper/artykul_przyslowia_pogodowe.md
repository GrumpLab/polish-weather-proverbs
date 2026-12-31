# Empiryczna weryfikacja polskich przysłów pogodowych w latach 1960–2025: erozja sygnału mrozowego, efekt pojaśnienia i stabilność adwekcji wiatrowej

**Tytuł angielski:** *Empirical Verification of Polish Weather Proverbs (1960–2025): Frost Signal Erosion, Global Brightening Artifacts, and Robustness of Wind Advection Rules*

**Autor:** mgr Radosław D. Ostrowski  
**Afiliacja / nota biograficzna:** Rektor Seminarium Duchownego Kościoła Starokatolickiego Obrządku Wschodniego i Zachodniego w Bułgarii; absolwent Wydziału Dziennikarstwa i Nauk Politycznych Uniwersytetu Warszawskiego  
**Profil redakcyjny:** *Przegląd Geofizyczny* / *International Journal of Climatology* (szkic gotowy do redakcji)  
**Data wersji:** grudzień 2026

---

## Streszczenie

Polskie przysłowia pogodowe są przedinstrumentalnym zapisem warunkowych reguł synoptycznych i fenologicznych. W pracy zweryfikowano 501 operacyjnych reguł wyodrębnionych z korpusu 688 unikalnych przysłów na dobowych szeregach reanalizy ERA5 (Open-Meteo Archive API, 1960–2025, 144 642 rekordy, brak luk) dla sześciu miast położonych wzdłuż gradientu kontynentalizmu (Suwałki, Lublin, Kraków, Warszawa, Wrocław, Gdańsk). Archaiczne pojęcia ludowe sformalizowano w ontologii `METEO_ONTOLOGY` (10 definicji logicznych), a określenia względne odniesiono do lokalnych percentyli normy WMO 1961–1990 (kołowe okno ±3 dni wokół dnia roku). Istotność każdego z 3 006 testów (przysłowie × miasto) oceniono jednostronnym dokładnym testem Fishera lub testem dwumianowym z korektą Benjamini–Hochberga (FDR).

Skuteczność wzorcowej reguły św. Macieja (24 II) w Suwałkach wyniosła 83,3% (N = 42, *baseline* 60,6%, Lift +22,7 pp), odtwarzając wynik benchmarkowy Matczaka i in. (2020), lecz spadła w każdym z sześciu miast między okresami 1960–1992 i 1993–2025 (od −18,4 pp w Warszawie i −19,4 pp w Suwałkach do −33,3 pp w Gdańsku). Korektę FDR < 0,05 przetrwało 408 par (13,6%); 61 przysłów osiągnęło istotność w co najmniej czterech z sześciu miast (42 w 6/6). W warunkach wzrostu średniej temperatury rocznej ERA5 o +1,21°C (zima DJF: +1,65°C) skuteczność reguł termicznych obniżyła się z 44,35% do 43,45% (Δ = −0,91 pp; ujemna w każdym mieście, najsilniej we Wrocławiu: −2,78 pp), a podgrupy mrozowo-przymrozkowej z 48,98% do 46,26% (Δ = −2,72 pp; −0,67 pp/dek.). Równocześnie reguły radiacyjne odnotowały pozorny skok z 34,84% do 48,46% (Δ = +13,62 pp; +3,97 pp/dek., lecz tylko 5,3% FDR < 0,05), napędzany pojaśnieniem słonecznym (*global brightening*: wzrost promieniowania krótkofalowego o +7,6% rocznie i +9,2% w sezonie IV–VIII względem okresu 1961–1990). Krótkoterminowe reguły kierunku wiatru (wschodni, południowy, zachodni) utrzymały istotność w 6/6 miast i niemal zerowy dryf (Δ = +0,36 pp; +0,08 pp/dek.; 75,0% FDR < 0,05) dzięki stacjonarności rozkładu sektorów wiatru (zmiany < 1,0 pp). Przesunięcie juliańskie (+10 dni) podniosło średnią sprawdzalność 19 oznaczonych przysłów o +0,95 pp (w latach 1960–1992 o +1,05 pp), przy silnym zróżnicowaniu między regułami. Uzupełniający, systematyczny skan danych z lat 1993–2025 (47 011 testów dla 8 324 reguł) wykazał 959 istotnych krótkoterminowych reguł synoptycznych (≥ 4/6 miast FDR_global < 0,05) i 51 reguł dat przełomowych — w tym „nowego św. Macieja” przesuniętego o 12 dni wcześniej, na 12 lutego (Lift +34,7 pp, 6/6 miast), przy przyspieszeniu termicznej wiosny o −16,5 dnia i ostatniego przymrozku o −10,0 dni — oraz zero istotnych binarnych reguł miesięczno-sezonowych.

**Słowa kluczowe:** paremiologia meteorologiczna, przysłowia pogodowe, ERA5, zmiany klimatu, *global brightening*, róża wiatrów, kalendarz juliański, Polska

---

## Abstract

Polish weather proverbs encode pre-instrumental conditional rules linking calendar dates or local weather indicators to subsequent atmospheric conditions. We systematically tested 501 operational rules extracted from a deduplicated corpus of 688 Polish proverbs using daily ERA5 reanalysis series (Open-Meteo Archive API, 1960–2025; 144,642 city-day records with zero missing values) across six cities spanning Poland's continentality gradient (Suwałki, Lublin, Kraków, Warszawa, Wrocław, Gdańsk). Archaic folk descriptors were formalized into a reproducible `METEO_ONTOLOGY` of ten Boolean indicators, while relative adjectives were benchmarked against local WMO 1961–1990 percentile normals (circular ±3-day window around day of year). Statistical significance across 3,006 proverb–city pairs was assessed using one-sided Fisher's exact or binomial tests with Benjamini–Hochberg false discovery rate (FDR) control.

The calibration benchmark rule for St. Matthias' Day (24 February) reached 83.3% accuracy in Suwałki (N = 42, baseline 60.6%, lift +22.7 pp), matching Matczak et al. (2020), yet declined between 1960–1992 and 1993–2025 in all six cities (from −18.4 pp in Warszawa and −19.4 pp in Suwałki to −33.3 pp in Gdańsk). Overall, 408 pairs (13.6%) survived FDR < 0.05, and 61 proverbs were significant in at least four of six cities (42 in all six). Alongside ERA5 warming of +1.21°C annually (+1.65°C in DJF), thermal proverbs declined from 44.35% to 43.45% (Δ = −0.91 pp; negative in every city, steepest in Wrocław at −2.78 pp), and frost/ground-frost rules declined from 48.98% to 46.26% (Δ = −2.72 pp; −0.67 pp/decade). Conversely, radiation/sunshine rules jumped from 34.84% to 48.46% (Δ = +13.62 pp; +3.97 pp/decade; only 5.3% FDR < 0.05), driven by European global brightening (+7.6% annual and +9.2% April–August shortwave radiation increase relative to the 1961–1990 baseline). Short-term wind-direction rules (easterly, southerly, westerly) remained significant in 6/6 cities with virtually zero drift (Δ = +0.36 pp; +0.08 pp/decade; 75.0% FDR < 0.05), reflecting stationary wind-sector frequencies (< 1.0 pp shifts). Applying a +10-day Julian calendar shift to 19 historically flagged proverbs improved mean accuracy by +0.95 pp overall (+1.05 pp in 1960–1992), with marked rule-to-rule divergence.

**Keywords:** weather lore, weather proverbs, ERA5 reanalysis, climate change, global brightening, wind advection, Julian calendar, Poland

---

## 1. Wstęp

Przysłowia pogodowe stanowią przedinstrumentalny zapis reguł warunkowych (*jeśli zjawisko A w oknie czasowym t₁, to zjawisko B w oknie t₂*) utrwalonych w pamięci rolniczej na długo przed uruchomieniem regularnych sieci pomiarowych. Część z nich koduje rzeczywiste związki synoptyczne lub bezwładność termiczną pór przejściowych, część zaś przenosi lokalne reguły na inny klimat albo odzwierciedla wyłącznie przesunięcia sezonowe i błędy poznawcze (tzw. efekt potwierdzenia). Oddzielenie sygnału fizycznego od przypadku wymaga rygorystycznej operacjonalizacji archaicznego języka, porównania skuteczności z lokalnym poziomem odniesienia (*baseline*) oraz kontroli wielokrotnego testowania.

Pierwszą szeroko cytowaną ocenę ilościową polskich przysłów temperaturowych przedstawił zespół Matczaka i in. (2020) na łamach *Weather, Climate, and Society*, analizując wieloletnie serie obserwacyjne w Polsce i krajach ościennych. Autorzy wykazali niską przeciętną sprawdzalność przysłów kalendarzowych (ok. 25%), wyraźny spadek trafności w drugiej połowie 60-letniego okresu obserwacji oraz wyższą skuteczność reguł zimowych w północno-wschodniej Polsce (m.in. ok. 83% dla św. Macieja w Suwałkach i ok. 66% dla reguły 17 marca). Wyniki te sugerowały wschodnie pochodzenie części korpusu oraz dewaluację dawnej wiedzy klimatycznej pod wpływem współczesnego ocieplenia. Wcześniejsza literatura nie objęła jednak jednocześnie szerokiego zbioru ponad pół tysiąca reguł (w tym wiatrowych, opadowych, radiacyjnych i krótkoterminowych), formalnej ontologii pojęć ludowych, norm percentylowych WMO ani rygorystycznej korekty Benjamini–Hochberga (FDR) na jednolitym zbiorze danych do 2025 roku.

Niniejsze badanie rozszerza wcześniejsze ujęcie na sześć miast reprezentujących pełny gradient kontynentalizmu Polski i testuje trzy hipotezy badawcze:

- **H1 (erozja w ociepleniu):** sprawdzalność przysłów kalendarzowych opartych na temperaturze, a w szczególności na mrozie i przymrozkach, maleje między okresami 1960–1992 i 1993–2025 wskutek ocieplenia zim i spadku częstości spełnienia warunku wyjściowego.
- **H2 (efekt juliański):** część tradycyjnych przysłów imieninowych wykazuje wyższą sprawdzalność po przesunięciu daty o +10 dni (korekta reformy gregoriańskiej z 1582 r.), zwłaszcza w chłodniejszym okresie referencyjnym 1960–1992.
- **H3 (odporność cyrkulacji wiatrowej):** reguły oparte na kierunku wiatru (róża wiatrów) zachowują stabilniejszą skuteczność w wieloleciu niż reguły termiczne, ponieważ adwekcyjny związek między kierunkiem napływu mas powietrza a zachmurzeniem, temperaturą i opadem wynika z niezmiennej geografii kontynentu.

Dodatkowo sprawdzono zachowanie podgrupy radiacyjnej (przysłów o słońcu i pogodnym niebie) w kontekście europejskiego pojaśnienia słonecznego (*global brightening*) po latach 80. XX wieku (Wild i in., 2005; Wild, 2009; Bartoszek i in., 2021) oraz przeprowadzono systematyczny skan danych z lat 1993–2025 (47 011 testów) w celu odkrycia współczesnych, empirycznych reguł pogodowych i przesuniętych dat przełomowych.

---

## 2. Dane i Metody

### 2.1. Obszar badań i charakterystyka sześciu miast

Wybrano sześć miast rozmieszczonych wzdłuż polskiego gradientu kontynentalizmu oraz osi północ–południe (tab. 1). Najwyższą roczną amplitudę średniej temperatury powietrza w okresie normy WMO 1961–1990 osiągają Suwałki (22,18 K) i Lublin (22,04 K), najniższą zaś Gdańsk (19,33 K) i Wrocław (20,27 K).

**Tabela 1.** Lokalizacja i podstawowa charakterystyka klimatyczna sześciu analizowanych miast w reanalizie ERA5 (norma WMO 1961–1990 oraz zmiana między okresami 1960–1992 i 1993–2025).

| Miasto | Region | Współrzędne | T śr. (1961–1990) | T sty. / lip. | Amplituda | Opad roczny | Prom. SW śr. | ΔT rok | ΔT DJF | ΔSW rok |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Suwałki** | północny wschód | 54,11°N, 22,93°E | 6,39°C | −5,26 / 16,92°C | 22,18 K | 678 mm | 9,68 MJ m⁻² d⁻¹ | +1,15 K | +1,61 K | +8,1% |
| **Lublin** | wschód | 51,25°N, 22,57°E | 7,76°C | −4,05 / 17,98°C | 22,04 K | 724 mm | 10,29 MJ m⁻² d⁻¹ | +1,13 K | +1,59 K | +8,5% |
| **Kraków** | południe | 50,06°N, 19,95°E | 7,78°C | −4,01 / 17,70°C | 21,71 K | 796 mm | 10,43 MJ m⁻² d⁻¹ | +1,38 K | +1,97 K | +7,5% |
| **Warszawa** | centrum | 52,23°N, 21,01°E | 7,95°C | −3,49 / 18,04°C | 21,53 K | 674 mm | 10,03 MJ m⁻² d⁻¹ | +1,18 K | +1,60 K | +8,1% |
| **Wrocław** | południowy zachód | 51,11°N, 17,04°E | 8,65°C | −2,05 / 18,22°C | 20,27 K | 691 mm | 10,33 MJ m⁻² d⁻¹ | +1,19 K | +1,55 K | +7,9% |
| **Gdańsk** | wybrzeże | 54,35°N, 18,65°E | 7,82°C | −1,97 / 17,36°C | 19,33 K | 619 mm | 10,26 MJ m⁻² d⁻¹ | +1,21 K | +1,55 K | +5,5% |

*Źródło: obliczenia własne na zbiorze `meteo_6_miast_1960_2025.parquet` (Open-Meteo ERA5).*

### 2.2. Dane meteorologiczne ERA5 i normy referencyjne WMO 1961–1990

Dobowe szeregi meteorologiczne za okres od 1 stycznia 1960 r. do 31 grudnia 2025 r. (66 lat, 24 107 dni na miasto, łącznie 144 642 wiersze bez brakujących wartości) pobrano z Open-Meteo Archive API (Zippenfenig, 2023), udostępniającego globalną reanalizę ERA5 (Hersbach i in., 2020) w strefie czasowej `Europe/Warsaw`. Zastosowano 14 zmiennych dobowych: średnią, minimalną i maksymalną temperaturę powietrza na 2 m (`temperature_2m_mean`, `temperature_2m_min`, `temperature_2m_max`), sumy opadu ogólnego, deszczu i śniegu (`precipitation_sum`, `rain_sum`, `snowfall_sum`), maksymalną prędkość i porywy wiatru na 10 m (`wind_speed_10m_max`, `wind_gusts_10m_max`), dominujący azymut wiatru (`wind_direction_10m_dominant`), dobową sumę promieniowania krótkofalowego (`shortwave_radiation_sum`), usłonecznienie (`sunshine_duration`), średnie zachmurzenie (`cloud_cover_mean`), średnią wilgotność względną (`relative_humidity_2m_mean`) oraz maksymalną głębokość pokrywy śnieżnej (`snow_depth_max`).

Dla każdego miasta i dnia roku (DOY 1–366) wyznaczono lokalne normy referencyjne WMO 1961–1990 (średnia, odchylenie standardowe oraz percentyle P10, P25, P50, P75 i P90) w kołowym oknie ±3 dni wokół DOY (WMO, 2017; ok. 210 obserwacji na DOY). Zbudowano też pomocnicze wskaźniki dobowe: amplitudę dobową temperatury, 7-dniowe odchylenie standardowe `temperature_2m_mean`, 14-dniową sumę opadu oraz zastępcze flagi zjawisk (burza, mgła, rosa, szron).

### 2.3. Korpus przysłów i ekstrakcja reguł (688 → 501)

Korpus źródłowy (`data/przyslowia.json`) zgromadził 688 unikalnych polskich przysłów pogodowych (0 błędów schematu i 0 duplikatów po walidacji). Zbiór pochodził z materiałów archiwalnych i plików źródłowych z 2015 r. (272 rekordy), uzupełnień leksykalnych (263), serwisu `pl.wikiquote.org` (122), zdigitalizowanych źródeł historycznych z `archive.org` i Polony (19, w tym Brzozowski, 1896 oraz Kolberg, 1885), `pl.wiktionary.org` (11) i `pl.wikipedia.org` (1).

Z 688 przysłów zakwalifikowano do testów **501 reguł operacyjnych (72,8%)**, a **187 (27,2%)** odrzucono jako nieoperacyjne (`weryfikowalne_statystycznie = false`). Odrzucone pozycje objęły wszystkie 86 przysłów fenologicznych oraz 48 miesięcznych, 41 dziennych i 12 krótkoterminowych, którym brakowało mierzalnego warunku lub prognozy meteorologicznej (np. przysłowia wyłącznie plonowe lub metaforyczne). Wśród 501 reguł operacyjnych znalazło się 346 reguł dnia kalendarzowego (`kalendarzowe_dzien`), 130 reguł miesięcznych (`kalendarzowe_miesiac`) oraz 25 reguł zjawisk krótkoterminowych (`zjawisko_krotkoterminowe`).

Parser (`engine/2_parse_proverbs.py`) przypisał każdemu przysłowiu tryb ewaluacji (`rule_mode`): warunkowy (402 reguły), korelacji zgodności (46), kalendarzowy bezwarunkowy (27), krótkoterminowy na pełnym szeregu dobowym (22), korelacji odwrotnej (3) i dwustronny (1). Łącznie 479 reguł operuje na jednostce próbkowania „lata” (maksymalnie N = 66 lat na miasto), a 22 reguły krótkoterminowe na jednostce „dni”. Operatory warunku rozłożyły się następująco: progi absolutne `absolute` — 254, kwantylowe WMO `quantile_wmo` — 224, kierunkowe wiatru `directional` — 17 oraz zmienności `variability` — 6 (dla prognozy odpowiednio: `quantile_wmo` — 276, `absolute` — 219, `variability` — 6).

### 2.4. Formalna operacjonalizacja archaizmów (`METEO_ONTOLOGY`)

Aby usunąć subiektywną interpretację dawnych określeń pogodowych, sformułowano deterministyczną tabelę `METEO_ONTOLOGY` przekładającą 10 archaicznych kategorii na flagi logiczne (`True`/`False`) obliczane na danych dziennych ERA5 i progach WMO 1961–1990 (tab. 2).

**Tabela 2.** Pełna tabela operacjonalizacji archaizmów meteorologicznych (`METEO_ONTOLOGY`, na podstawie `tabela_operacjonalizacji.md`).

| Klucz ontologii | Pojęcie meteorologiczne | Przykładowe archaizmy / frazy w przysłowiach | Typ operatora | Definicja formalna (Open-Meteo / WMO 1961–1990) | Zmienne wejściowe |
|---|---|---|---|---|---|
| `pogoda_w_kratke` | Pogoda w kratkę / marcowa zmienność | w garncu, w kratkę, na przemian, przeplatana, zmienna aura | `variability` | `rolling_7d_std(temperature_2m_mean) > P75_doy OR (temperature_2m_max - temperature_2m_min) > P75_doy` | `temperature_2m_mean`, `temperature_2m_max`, `temperature_2m_min`, normy WMO DOY (P75) |
| `szadz` | Szadź / okiść / szron mroźny | szadź, okiść, sadź, oszronione drzewa | `absolute` | `(temperature_2m_mean < 0) AND (temperature_2m_mean > -10) AND (relative_humidity_2m_mean > 85) AND (wind_speed_10m_max < 15)` | `temperature_2m_mean`, `relative_humidity_2m_mean`, `wind_speed_10m_max` |
| `plucha_szaruga` | Plucha / szaruga / słota | plucha, szaruga, słota, chlapa, niepogoda wielodniowa | `absolute` | `rolling_3d_min(rain_sum > 1.0) == True AND (shortwave_radiation_sum < P25_doy)` | `rain_sum`, `shortwave_radiation_sum`, normy WMO DOY (P25) |
| `wichura` | Wichura / nawałnica wiatrowa | wichura, wicher, zawierucha wietrzna, huragan | `absolute` | `(wind_gusts_10m_max >= 60) OR (wind_speed_10m_max > P95_all)` | `wind_gusts_10m_max`, `wind_speed_10m_max`, P95_all (1961–1990) |
| `zawierucha` | Zawierucha / zamieć śnieżna | zawierucha, zamieć, zawieja, zadymka | `absolute` | `(wind_gusts_10m_max >= 50) AND (snowfall_sum > 0)` | `wind_gusts_10m_max`, `snowfall_sum` |
| `przymrozek` | Przymrozek (radiacyjny / wiosenny / jesienny) | przymrozek, zimni ogrodnicy, zimna Zośka, nocny chłód | `absolute` | `(temperature_2m_min <= 0) AND (temperature_2m_max > 0)` | `temperature_2m_min`, `temperature_2m_max` |
| `tegi_mroz` | Tęgi mróz / trzaskający mróz | tęgi mróz, ostry mróz, silny mróz, siarczysty mróz, kożuch/sanie | `absolute` | `(temperature_2m_min < -10)` | `temperature_2m_min` |
| `posucha` | Posucha / susza wegetacyjna | posucha, susza, spieka, brak deszczu w polu (sezon IV–IX) | `absolute` | `rolling_14d_sum(precipitation_sum) < 2.0 (w sezonie IV-IX)` | `precipitation_sum` (suma krocząca 14-dniowa), miesiąc (IV–IX) |
| `pogodnie` | Pogodnie / słonecznie / jasno | pogodnie, słonecznie, jasny dzień, słońce świeci | `quantile_wmo` | `(shortwave_radiation_sum > P75_doy)` | `shortwave_radiation_sum`, normy WMO DOY (P75) |
| `pochmurno` | Pochmurno / mglisto / bezsłonecznie | pochmurno, chmurno, bez słońca, zasnute niebo | `quantile_wmo` | `(shortwave_radiation_sum < P25_doy)` | `shortwave_radiation_sum`, normy WMO DOY (P25) |

*Uwaga: prędkość i porywy wiatru wyrażono w km h⁻¹, opad w mm d⁻¹, temperaturę w °C, wilgotność w %. W 501 regułach flagi ontologiczne wystąpiły w warunku m.in. jako `pogodnie` (61 razy), `plucha_szaruga` (15), `przymrozek` (13), `pochmurno` (7), `pogoda_w_kratke` (5), `tegi_mroz` (2), `szadz` (2) i `wichura` (1).*

Dodatkowe zasady operacjonalizacji w silniku obejmują:
1. **Różę wiatrów (8 sektorów):** azymut `wind_direction_10m_dominant` (0–360°) przypisano do sektorów `N, NE, E, SE, S, SW, W, NW` o szerokości 45° (sektor `N`: ≥ 337,5° lub < 22,5°). Dla reguł kierunkowych przyjęto tolerancję ±1 sąsiedniego sektora (np. wiatr wschodni `E` obejmuje `NE, E, SE`), a warunek wielodniowy uznawano za spełniony przy udziale ≥ 40% dni w dozwolonych sektorach.
2. **Progi kwantylowe WMO (1961–1990):** określenia względne (*ciepły*, *chłodny*, *mokry*, *suchy*) oceniano względem lokalnych percentyli P10, P25, P50, P75 i P90 wyznaczonych osobno dla każdego miasta.
3. **Elastyczne okno kalendarzowe (±3 dni):** dla jednodniowych dat imieninowych zastosowano okno ±3 dni wokół daty nominalnej (w kalibracji testowano daty dokładne).

### 2.5. Kalibracja, podział okresów, okna kroczące i testy statystyczne

Silnik zweryfikowano na dwóch benchmarkach z badania Matczaka i in. (2020):
- **Św. Maciej (24 II):** warunek `T_mean(24 II) ≤ 0°C` („lodu nie stopi”) oraz prognoza średniej `T_mean < 0°C` w kolejnych 21 dniach („chuchali w zimne ręce”).
- **Św. Zbigniew i Patryk / św. Gertruda (17 III):** reguła bezwarunkowa dodatniej średniej temperatury powietrza (`T_mean > 0°C`) w oknie +7 i +14 dni po 17 marca, zestawiona z okresem kontrolnym 7 dni przed 17 marca.

Dla oceny niestacjonarności klimatu szereg 1960–2025 podzielono na dwa równe 33-letnie podokresy: **Okres I (1960–1992)** i **Okres II (1993–2025)**. Miarą zmiany była różnica skuteczności $\Delta = \text{Acc}_{1993\text{–}2025} - \text{Acc}_{1960\text{–}1992}$ (w punktach procentowych, pp). Równolegle obliczono skuteczność w **20-letnich oknach kroczących** (od 1960–1979 do 2006–2025; 47 okien z krokiem 1 roku, próg minimum 3 wystąpienia warunku na okno) i wyznaczono liniowy trend nachylenia metodą najmniejszych kwadratów (pp/dekadę, dla reguł mających ≥ 10 niepustych okien).

Dla 19 przysłów oznaczonych w metadanych jako wywodzące się z tradycji przedgregoriańskiej (`kalendarz_julianski = True`) powtórzono backtest z przesunięciem okna warunku i prognozy o **+10 dni** (efekt juliański).

Dla każdej pary (przysłowie × miasto) obliczono skuteczność warunkową, poziom bazowy (*baseline*, tzn. bezwarunkową częstość spełnienia prognozy; dla reguł bezwarunkowych częstość w 30-dniowym oknie poprzedzającym) oraz zysk informacyjny $\text{Lift} = \text{Skuteczność} - \text{Baseline}$ (pp). Istotność statystyczną testowano jednostronnym dokładnym testem Fishera (Fisher, 1922; `alternative="greater"`) dla reguł warunkowych i krótkoterminowych albo jednostronnym testem dwumianowym dla reguł zgodności, odwrotnych, dwustronnych i bezwarunkowych. Uzyskane 3 006 wartości *p* skorygowano procedurą Benjamini–Hochberga (Benjamini i Hochberg, 1995), przyjmując próg istotności `FDR < 0,05` (`q < 0,05`). Analizę podgrupową ograniczono do par z co najmniej 10 wystąpieniami warunku (`N_warunek ≥ 10`).

### 2.6. Systematyczne odkrywanie współczesnych reguł predykcyjnych (1993–2025)

Aby zidentyfikować reguły działające we współczesnym klimacie (1993–2025) bez artefaktu przesunięcia względem normy 1961–1990, wykonano systematyczny skan (`engine/6_discover_new_proverbs.py`) w trzech rodzinach hipotez (8 324 unikalne reguły; 47 011 testów reguła × miasto):
- **Rodzina A (krótkoterminowe, 1–7 dni):** 8 sektorów wiatru, skoki `ΔT` (1 i 3 dni), opad, skrajne promieniowanie krótkofalowe (`P10`/`P90`) i 10 flag `METEO_ONTOLOGY` prognozujące ściśle przyszłe okna (`t+1..t+k`), stratyfikowane po porach roku z progami medianowymi wyznaczonymi wewnątrz 1993–2025 (3 690 reguł; 21 600 testów).
- **Rodzina B (miesięczne i sezonowe):** miesięczne anomalie `T_mean`, opadu, promieniowania i dominującego wiatru w miesiącu *M* prognozujące `M+1`, `M+2` lub kolejną porę roku (3 528 reguł; 18 864 testy), wraz z kontrolną korelacją Spearmana po liniowym usunięciu trendu.
- **Rodzina C (daty przełomowe — skan 365 dni):** wyszukiwanie dat najsilniejszej 21-dniowej trwałości i progu mrozowego typu św. Macieja (1 106 reguł; 6 547 testów) oraz testy Manna–Whitneya dla przesunięć klimatycznych dat progowych (początek termicznej wiosny, lata i zimy, ostatni i pierwszy przymrozek) i osobliwości kalendarzowych (odchylenie od gładkiej krzywej ±15 dni).

Dla wszystkich reguł zastosowano jednostronny dokładny test Fishera oraz korektę Benjamini–Hochberga zarówno wewnątrz rodziny (`FDR_rodzina`), jak i globalnie (`FDR_global`), weryfikując stabilność w 1960–1992 oraz podokresach 1993–2009 vs 2010–2025. Z listy Top 15 wykluczono trywialne 1-dniowe autokorelacje tej samej zmiennej.

---

## 3. Wyniki

### 3.1. Kalibracja na benchmarku Matczaka i in. (2020)

Dla reguły św. Macieja (24 II) silnik osiągnął w Suwałkach skuteczność **83,3%** (35/42 lata, *baseline* 60,6%, Lift +22,7 pp), co odpowiada wartości benchmarkowej ~83% (tab. 3; ryc. 2A). W pozostałych pięciu miastach skuteczność mieściła się między 44,4% (Wrocław) a 67,9% (Kraków), przy zbliżonym zysku ponad losowość (+21,6 do +30,0 pp). Między okresami 1960–1992 i 1993–2025 sprawdzalność św. Macieja spadła w **każdym z sześciu miast**: najsilniej w Gdańsku (−33,3 pp, z 75,0% do 41,7%) i Lublinie (−27,5 pp), a w Suwałkach o −19,4 pp (z 91,7% do 72,2%).

**Tabela 3.** Kalibracja reguły św. Macieja (24 II, `T_mean ≤ 0°C` → +21 dni `T_mean < 0°C`) na sześciu miastach Polski w latach 1960–2025 (`data/calibration_summary.json`).

| Miasto | Region | N_warunek | N_sukces | Skuteczność | Baseline | Lift | 1960–1992 | 1993–2025 | Δ (pp) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Suwałki** | północny wschód | 42 | 35 | 83,3% | 60,6% | +22,7 pp | 91,7% | 72,2% | −19,4 |
| **Kraków** | południe | 28 | 19 | 67,9% | 37,9% | +30,0 pp | 80,0% | 53,8% | −26,2 |
| **Gdańsk** | wybrzeże | 32 | 20 | 62,5% | 37,9% | +24,6 pp | 75,0% | 41,7% | −33,3 |
| **Lublin** | wschód | 32 | 20 | 62,5% | 40,9% | +21,6 pp | 73,7% | 46,2% | −27,5 |
| **Warszawa** | centrum | 31 | 19 | 61,3% | 39,4% | +21,9 pp | 68,4% | 50,0% | −18,4 |
| **Wrocław** | południowy zachód | 27 | 12 | 44,4% | 21,2% | +23,2 pp | 53,3% | 33,3% | −20,0 |

Dla daty 17 marca (św. Zbigniew i Patryk / św. Gertruda) skuteczność okna +7 dni wyniosła w Suwałkach **65,2%** (*baseline* 53,0%, tab. 4), blisko wartości ~66% z literatury. W miastach cieplejszych odnotowano od 75,8% (Gdańsk) do 86,4% (Wrocław), a w oknie +14 dni od 72,7% (Suwałki) do 97,0% (Wrocław). Ponieważ jest to reguła ocieplenia wiosennego, ocieplenie klimatu podniosło jej trafność w latach 1993–2025 w każdym mieście (od +3,0 pp w Krakowie do +18,1 pp w Gdańsku).

**Tabela 4.** Kalibracja reguły 17 marca (św. Zbigniew i Patryk / św. Gertruda; `T_mean > 0°C` w oknie +7 i +14 dni).

| Miasto | Region | Skuteczność (+7 d) | Skuteczność (+14 d) | Baseline (−7 d) | 1960–1992 (+7 d) | 1993–2025 (+7 d) |
|---|---|---:|---:|---:|---:|---:|
| **Suwałki** | północny wschód | 65,2% | 72,7% | 53,0% | 63,6% | 66,7% |
| **Gdańsk** | wybrzeże | 75,8% | 86,4% | 69,7% | 66,7% | 84,8% |
| **Warszawa** | centrum | 78,8% | 92,4% | 71,2% | 72,7% | 84,8% |
| **Lublin** | wschód | 78,8% | 84,8% | 65,2% | 75,8% | 81,8% |
| **Kraków** | południe | 80,3% | 92,4% | 74,2% | 78,8% | 81,8% |
| **Wrocław** | południowy zachód | 86,4% | 97,0% | 77,3% | 81,8% | 90,9% |

### 3.2. Obraz ogólny i walidacja przestrzenna w sześciu miastach

W pełnej macierzy 3 006 par (501 reguł × 6 miast) średnia skuteczność wyniosła 40,40% przy średnim *baseline* 36,78% (Lift +3,47 pp). Przed korektą istotnych statystycznie (`p < 0,05`) było **562 pary (18,7%)**, a po korekcie Benjamini–Hochberga (`FDR < 0,05`) przetrwało **408 par (13,6%)**. Rozkład liczby miast z `q < 0,05` na jedno przysłowie był silnie spolaryzowany (ryc. 3A): **399 przysłów (79,6%)** nie osiągnęło istotności w żadnym mieście (0/6), **24** w 1/6, **7** w 2/6, **10** w 3/6, **7** w 4/6, **12** w 5/6 i **42** we wszystkich sześciu miastach (6/6). Łącznie **61 przysłów (12,2%)** spełniło kryterium istotności przestrzennej w co najmniej 4/6 miast.

Tabela 5 i ryc. 2B–C zestawiają wyniki reguł kalendarzowych (`jednostka_N = lata`, `N_warunek ≥ 10`, łącznie 2 473 pary) dla sześciu miast. Odsetek par istotnych `FDR < 0,05` okazał się wyrównany w całym kraju (12,7% w Krakowie do 13,0% w Warszawie; dla wszystkich 501 reguł łącznie z krótkoterminowymi od 13,2% we Wrocławiu do 14,0% w Suwałkach i Warszawie).

**Tabela 5.** Walidacja przestrzenna reguł kalendarzowych (`N_warunek ≥ 10` lat) w sześciu miastach Polski (`kalibracja_i_wyniki.md`).

| Miasto | Region | N przysłów | Śr. skuteczność | Śr. Baseline | Śr. Lift | p < 0,05 | FDR < 0,05 | 1960–1992 | 1993–2025 | Δ ogółem | Trend 20-letni |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Wrocław** | południowy zachód | 410 | 40,48% | 36,85% | +3,63 pp | 17,1% | 12,9% | 39,42% | 41,02% | +1,60 pp | +0,46 pp/dek. |
| **Suwałki** | północny wschód | 410 | 42,41% | 39,33% | +3,08 pp | 18,5% | 12,9% | 41,01% | 43,58% | +2,57 pp | +0,58 pp/dek. |
| **Warszawa** | centrum | 415 | 42,23% | 38,65% | +3,58 pp | 19,3% | 13,0% | 40,71% | 43,50% | +2,79 pp | +0,90 pp/dek. |
| **Gdańsk** | wybrzeże | 415 | 41,33% | 37,61% | +3,72 pp | 18,8% | 12,8% | 39,75% | 42,75% | +3,00 pp | +0,73 pp/dek. |
| **Kraków** | południe | 408 | 41,72% | 38,27% | +3,45 pp | 18,6% | 12,7% | 39,73% | 43,27% | +3,54 pp | +0,89 pp/dek. |
| **Lublin** | wschód | 415 | 42,29% | 38,95% | +3,34 pp | 18,8% | 12,8% | 40,25% | 43,84% | +3,58 pp | +1,03 pp/dek. |

Średnia zmiana Δ dla *wszystkich* reguł kalendarzowych była dodatnia w każdym mieście (najniższa we Wrocławiu: +1,60 pp, najwyższa w Lublinie: +3,58 pp). Pozorna sprzeczność z hipotezą H1 znika po rozbiciu na grupy fizyczne (sekcja 3.3): wynik zagregowany sumuje bowiem **spadającą** skuteczność reguł termicznych (ujemną we wszystkich sześciu miastach, najsilniej we Wrocławiu: −2,78 pp) z silnym **wzrostem** reguł radiacyjnych (+12,03 pp w Gdańsku do +16,67 pp w Lublinie). Najwyższy średni Lift zachował się w Gdańsku (+3,72 pp), a najniższy w Suwałkach (+3,08 pp), co wynika z wyższego poziomu bazowego na północnym wschodzie (39,33%).

### 3.3. Porównanie podgrup fizycznych: wiatr, temperatura, opady i promieniowanie

Rozbicie zbioru na cztery główne grupy fizyczne ujawnia ostro przeciwstawne trajektorie klimatyczne (tab. 6).

**Tabela 6.** Porównanie podgrup fizycznych przysłów (pary z `N_warunek ≥ 10`; dla termicznych, opadowych i radiacyjnych ograniczono się do reguł kalendarzowych `lata`, dla wiatrowych osobno wydzielono podzbiory `dni` i `lata`).

| Grupa reguł | Liczba par | Śr. skuteczność | Śr. Baseline | Śr. Lift | FDR < 0,05 | 1960–1992 | 1993–2025 | Δ (pp) | Trend 20-letni |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Kierunek wiatru (`directional`, ogółem)** | 99 | 36,45% | 35,22% | +1,23 pp | 19,2% | 35,12% | 38,22% | +3,10 pp | +0,73 pp/dek. |
| — w tym krótkoterminowe (`dni`, 4 reguły) | 24 | 46,13% | 43,45% | +2,67 pp | 75,0% | 45,95% | 46,31% | +0,36 pp | +0,08 pp/dek. |
| — w tym sezonowe (`lata`, 13 reguł) | 75 | 33,35% | 32,58% | +0,77 pp | 1,3% | 31,65% | 35,63% | +3,98 pp | +0,94 pp/dek. |
| **Termiczne (`temperatura/mroz/przymrozek/odwilz`)** | 665 | 43,82% | 38,99% | +4,83 pp | 24,4% | 44,35% | 43,45% | −0,91 pp | −0,15 pp/dek. |
| — w tym mróz i przymrozek (`mroz`, `przymrozek`) | 276 | 47,83% | 41,95% | +5,88 pp | — | 48,98% | 46,26% | −2,72 pp | −0,67 pp/dek. |
| — w tym wyłącznie mróz (`mroz`) | 241 | 44,89% | 40,69% | +4,20 pp | — | 45,94% | 44,19% | −1,75 pp | −0,28 pp/dek. |
| **Opadowe i śnieżne (`opady/pokrywa`)** | 607 | 32,66% | 31,95% | +0,71 pp | 3,3% | 32,24% | 32,86% | +0,63 pp | +0,01 pp/dek. |
| **Radiacyjne (`shortwave_radiation_sum` / słońce)** | 396 | 42,58% | 40,28% | +2,30 pp | 5,3% | 34,84% | 48,46% | +13,62 pp | +3,97 pp/dek. |

*Uwaga: obliczenia podgrup pochodzą z `wyniki_przyslowia_6_miast.csv` zgodnie z definicjami z `engine/4_export_results.py`.*

**Reguły termiczne** osiągnęły najwyższy średni Lift (+4,83 pp) i najwyższy odsetek par istotnych `FDR < 0,05` (24,4%), ale jako jedyna główna grupa zanotowały ujemny bilans w czasie (Δ = −0,91 pp). Spadek wystąpił we wszystkich sześciu miastach: Gdańsk −0,32 pp, Lublin −0,39 pp, Suwałki −0,57 pp, Warszawa −0,63 pp, Kraków −0,83 pp i Wrocław −2,78 pp. W podzbiorze mrozowo-przymrozkowym erozja sięgnęła −2,72 pp (−0,67 pp/dek.), a średnia liczba lat spełniających warunek dla reguł mrozowych (`mroz`) zmalała z 19,81 do 17,04 roku na miasto (−14,0%).

**Reguły opadowe i śnieżne** okazały się najsłabszym predyktorem: średni Lift wyniósł tylko +0,71 pp, istotność `FDR < 0,05` osiągnęło 3,3% par, a trend 20-letni był zerowy (+0,01 pp/dek.).

**Reguły radiacyjne** zanotowały największy skok w czasie (+13,62 pp; od +12,03 pp w Gdańsku do +16,67 pp w Lublinie; trend +3,97 pp/dek.), jednak tylko 5,3% par przetrwało korektę FDR. W danych ERA5 między 1960–1992 a 1993–2025 średnie dobowe promieniowanie krótkofalowe wzrosło z 10,20 do 10,98 MJ m⁻² d⁻¹ (+7,6% rocznie), a w ciepłej połowie roku (IV–VIII) z 16,51 do 18,03 MJ m⁻² d⁻¹ (+9,2%; w lecie JJA +9,6%). Średnie zachmurzenie spadło z 70,3% do 66,8% (w IV–VIII z 62,9% do 58,3%). Skutkiem było zwiększenie częstości spełnienia warunku dla reguł radiacyjnych o +25,0% (z 15,14 do 18,93 roku na miasto).

**Reguły kierunku wiatru** (tab. 7) wymagają wyraźnego rozdzielenia na krótkoterminowe (`dni`) i sezonowe (`lata`). Trzy z czterech reguł krótkoterminowych (`345`, `347`, `344`) osiągnęły istotność `FDR < 0,05` w 6/6 miast przy znikomej zmianie w czasie (cały podzbiór `dni`: Δ = +0,36 pp, trend +0,08 pp/dek., 75,0% FDR). Reguła wiatru północnego (`346`) miała ujemny Lift (−2,7 pp). W grupie sezonowej tylko jedna para (`239`, św. Mateusz) osiągnęła `FDR < 0,05` w 1/6 miast; duże wzrosty dla `239` (+28,6 pp), `625` (+28,3 pp) i `519` (+27,1 pp) wynikały z ocieplenia zim i wiosen w okresie prognozy, a nie ze zmiany fizyki wiatru. Jednocześnie w danych ERA5 częstość wszystkich ośmiu sektorów wiatru między 1960–1992 i 1993–2025 przesunęła się o mniej niż 1,0 pp (największe zmiany: SW −0,99 pp, W +0,86 pp, NE +0,62 pp, S −0,48 pp, E +0,30 pp, SE −0,26 pp, N −0,14 pp, NW +0,08 pp).

**Tabela 7.** Szczegółowe wyniki wszystkich 17 reguł kierunku wiatru (`directional`, średnie dla 6 miast; `wyniki_polska.csv`).

| ID | Przysłowie | Jedn. N | Śr. N | Skuteczność | Baseline | Lift | 1960–1992 | 1993–2025 | Δ (pp) | FDR < 0,05 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `334` | Gdy w noc sylwestrową mróz i wiatr ze wschodu, w styczniu nie zabraknie śniegu i chłodu. | lata | 17 | 86,2% | 70,0% | +16,2 pp | 86,3% | 85,9% | −0,4 | 0/6 |
| `345` | Wiatr wschodni przynosi pogodę i suszę. | dni | 6712 | 51,5% | 44,2% | +7,3 pp | 50,3% | 52,6% | +2,3 | 6/6 |
| `239` | Kiedy na świętego Mateusza wiatr z południa wieje, łagodną zimę daje. | lata | 35 | 61,9% | 55,9% | +6,0 pp | 48,8% | 77,4% | +28,6 | 1/6 |
| `347` | Wiatr południowy ciepło i deszcz zapowiada. | dni | 9480 | 53,3% | 49,9% | +3,4 pp | 52,8% | 53,9% | +1,1 | 6/6 |
| `344` | Wiatr zachodni deszcz przynosi. | dni | 12804 | 33,3% | 30,7% | +2,6 pp | 34,2% | 32,4% | −1,8 | 6/6 |
| `561` | Gdy w sierpniu z północy dmucha, następuje zwykle posucha. | lata | 16 | 8,4% | 7,1% | +1,4 pp | 9,4% | 7,5% | −1,9 | 0/6 |
| `625` | Jeśli na Marcina wiatr z południa wieje, lekkiej zimy daje nadzieję. | lata | 48 | 56,9% | 55,9% | +1,0 pp | 43,7% | 72,0% | +28,3 | 0/6 |
| `193` | Gdy na świętego Ignacego wiatr od wschodu wieje, suchy sierpień zajaśnieje. | lata | 22 | 0,0% | 0,0% | +0,0 pp | 0,0% | 0,0% | +0,0 | 0/6 |
| `260` | Gdy na świętego Franciszka wiatr z północy wieje, wkrótce zima nadejdzie. | lata | 13 | 0,0% | 0,0% | +0,0 pp | 0,0% | 0,0% | +0,0 | 0/6 |
| `506` | Póki w maju wiatr z północy, ma się u nas zimno w nocy. | lata | 32 | 0,0% | 0,0% | +0,0 pp | 0,0% | 0,0% | +0,0 | 0/6 |
| `432` | Chmury w lutym ku północy, to są ciepła prorocy. | lata | 63 | 71,0% | 71,2% | −0,2 pp | 70,1% | 72,0% | +1,8 | 0/6 |
| `243` | Gdy na świętego Michała wiatr od wschodu wieje, to zima będzie ostra i mroźna. | lata | 23 | 6,8% | 7,9% | −1,1 pp | 14,0% | 0,0% | −14,0 | 0/6 |
| `346` | Wiatr północny chłód i pogodę sprowadza. | dni | 6682 | 46,4% | 49,1% | −2,7 pp | 46,5% | 46,3% | −0,2 | 0/6 |
| `600` | Gdy w Michała wiatr od wschodu lub północy, w zimie mrozy wielkiej mocy. | lata | 41 | 4,6% | 7,9% | −3,4 pp | 8,1% | 0,0% | −8,1 | 0/6 |
| `235` | Gdy na Podwyższenie Krzyża wiatr od północy wieje, to zima wcześnie zawieje. | lata | 16 | 12,9% | 16,9% | −4,0 pp | 18,1% | 9,2% | −8,9 | 0/6 |
| `220` | Kiedy w sierpniu z północy wiatr wieje, to zwykle pogodę niesie. | lata | 16 | 61,7% | 65,7% | −4,0 pp | 60,3% | 65,8% | +5,5 | 0/6 |
| `519` | Gdy wiatr w maju z południa wieje, wkrótce deszcz poleje. | lata | 14 | 68,4% | 72,7% | −4,4 pp | 53,6% | 80,6% | +27,1 | 0/6 |

*Uwaga do wierszy z 0,0%: w `193` próg P25 dobowego opadu w sierpniu wyniósł 0,0 mm (warunek `< 0,0` niemożliwy do spełnienia), a w `506` parser przypisał cały maj z 3-dniową prognozą na początek czerwca.*

### 3.4. Dynamika w 20-letnich oknach kroczących (1960–2025)

Przebieg średniej skuteczności w 20-letnich oknach kroczących tłumaczy kształt U w zbiorze ogólnym (tab. 8; ryc. 1). Wskaźnik dla wszystkich reguł spadł z 41,02% (1960–1979) do minimum 39,08% (1970–1989), a następnie wzrósł do 43,94% (2006–2025; Δ = +2,92 pp). Reguły termiczne zeszły trwale z 46,69% (1960–1979) do poziomu 42,89–43,67% po 1989 roku (Δ = −3,02 pp). Reguły wiatrowe wahały się w wąskim pasmie 34,82–39,03% (Δ = +3,36 pp). Tymczasem reguły radiacyjne wzrosły nieprzerwanie z minimum 33,02% (1970–1989) do **49,23%** (2006–2025, tj. +16,21 pp dla parametrów `naslonecznienie`/`zachmurzenie` w tab. 8; na ryc. 1 z dołączeniem flag ontologicznych `pogodnie`/`pochmurno`: z 35,2% do 50,8%, Δ = +15,60 pp), ściśle podążając za europejskim cyklem przyciemnienia i pojaśnienia słonecznego.

**Tabela 8.** Średnia skuteczność (%) w wybranych 20-letnich oknach kroczących (`data/rolling_20y_results.parquet`).

| Okno 20-letnie | Wszystkie reguły | Termiczne | Kierunek wiatru | Opadowe i śnieżne | Radiacyjne |
|---|---:|---:|---:|---:|---:|
| 1960–1979 | 41,02% | 46,69% | 34,90% | 34,86% | 34,68% |
| 1965–1984 | 39,71% | 45,85% | 35,50% | 33,41% | 33,12% |
| 1970–1989 | 39,08% | 43,49% | 36,32% | 33,61% | 33,02% |
| 1975–1994 | 39,23% | 43,06% | 34,82% | 32,51% | 35,58% |
| 1980–1999 | 39,73% | 43,32% | 38,01% | 32,21% | 37,23% |
| 1985–2004 | 39,81% | 43,06% | 38,72% | 31,11% | 39,05% |
| 1990–2009 | 40,43% | 42,89% | 37,37% | 32,29% | 41,36% |
| 1995–2014 | 41,60% | 43,43% | 39,03% | 33,71% | 42,93% |
| 2000–2019 | 42,58% | 43,08% | 36,65% | 35,20% | 45,94% |
| 2006–2025 | 43,94% | 43,67% | 38,27% | 36,17% | 49,23% |

### 3.5. Wariant kalendarza juliańskiego (+10 dni)

Dla 19 przysłów ze wskazaniem na kalendarz juliański średnia skuteczność gregoriańska w latach 1960–2025 wyniosła **46,82%**, a juliańska (+10 dni) **47,77%** (różnica +0,95 pp; poprawa w 10 regułach, pogorszenie w 8, remis w 1; tab. 9; ryc. 4). Zgodnie z hipotezą H2 zysk był nieco wyższy w Okresie I 1960–1992 (+1,05 pp; 46,70% vs 47,75%; ryc. 4A) niż w Okresie II 1993–2025 (+0,72 pp; 47,24% vs 47,96%; w Okresie II przewagę juliańską utrzymało 8 z 19 reguł wobec 10 w Okresie I).

Najsilniejszy efekt dodatni wystąpił dla przysłów późnojesiennych i przedwiosennych: `287` („Święty Marcin na białym koniu jedzie”, +14,7 pp), `065` („Na świętego Grzegorza idzie zima do morza”, +10,1 pp, w 1960–1992 +15,7 pp), `650` („Po świętej Łucji pogoda na koniec grudnia śnieg poda”, +8,6 pp) i `215` („Jaki Bartłomiej, taka cała jesień”, +8,1 pp). Odwrotny efekt pojawił się przy regule `320` („Święta Barbara po lodzie, Boże Narodzenie po wodzie”, −13,9 pp) i `187` („Jaki Jakub...”, −8,7 pp), ponieważ przesunięcie o +10 dni skraca lub przesuwa okno względem przesilenia zimowego.

**Tabela 9.** Porównanie skuteczności gregoriańskiej i juliańskiej (+10 dni) dla 19 przysłów oznaczonych w metadanych (`wyniki_polska.csv`).

| ID | Przysłowie | Greg. (60–25) | Jul. +10d (60–25) | Δ ogółem | Greg. (60–92) | Jul. (60–92) | Δ (60–92) | Δ (93–25) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `287` | Święty Marcin na białym koniu jedzie. | 12,6% | 27,2% | +14,7 pp | 24,5% | 31,1% | +6,6 pp | +18,9 pp |
| `065` | Na świętego Grzegorza idzie zima do morza. | 87,1% | 97,2% | +10,1 pp | 82,3% | 98,0% | +15,7 pp | +4,5 pp |
| `650` | Po świętej Łucji pogoda na koniec grudnia śnieg poda. | 10,9% | 19,4% | +8,6 pp | 12,6% | 21,0% | +8,5 pp | +9,5 pp |
| `215` | Jaki Bartłomiej, taka cała jesień. | 48,2% | 56,3% | +8,1 pp | 41,4% | 52,0% | +10,6 pp | +5,6 pp |
| `055` | Święty Maciej zimę traci, albo ją bogaci. | 19,2% | 25,3% | +6,1 pp | 20,7% | 20,7% | −0,0 pp | +12,1 pp |
| `304` | Święty Klemens zimę niesie. | 11,6% | 16,0% | +4,4 pp | 13,3% | 22,8% | +9,5 pp | −0,3 pp |
| `099` | Na świętego Izydora często bywa chłodna pora. | 77,1% | 80,3% | +3,2 pp | 72,0% | 72,5% | +0,5 pp | +3,4 pp |
| `271` | Na świętego Szymona i Judy spodziewaj się śniegu i grudy. | 0,8% | 2,3% | +1,4 pp | 1,1% | 5,1% | +4,0 pp | −0,6 pp |
| `173` | Jak w dzień Matki Boskiej Jagodnej deszcz pada, to przez cały lipiec słota nie ustaje. | 27,8% | 28,2% | +0,4 pp | 24,3% | 27,9% | +3,7 pp | −2,9 pp |
| `107` | Święty Jerzy z pola śnieg bierzy. | 98,7% | 99,0% | +0,3 pp | 97,2% | 99,0% | +1,8 pp | −1,0 pp |
| `307` | Gdy święty Andrzej ze śniegiem przybieży, sto dni śnieg na polu leży. | 100,0% | 100,0% | +0,0 pp | 100,0% | 100,0% | +0,0 pp | +0,0 pp |
| `017` | Na świętego Hilarego mróz, szykuj chłopie sanie, nie wóz. | 100,0% | 99,6% | −0,4 pp | 100,0% | 100,0% | +0,0 pp | −1,0 pp |
| `243` | Gdy na świętego Michała wiatr od wschodu wieje, to zima będzie ostra i mroźna. | 6,8% | 5,3% | −1,5 pp | 14,0% | 10,7% | −3,3 pp | +1,0 pp |
| `174` | Gdy w Nawiedzenie Panny deszcz z nieba popłynie, przez czterdzieści dni słota ziemi nie ominie. | 27,2% | 24,1% | −3,1 pp | 24,8% | 27,4% | +2,6 pp | −8,9 pp |
| `183` | Gdy na świętego Eliasza zagrzmi, to przez całe lato burze będą biły. | 89,2% | 85,9% | −3,3 pp | 89,4% | 82,4% | −7,0 pp | +1,4 pp |
| `322` | Na świętego Mikołaja rozbestwia się zima cała. | 5,5% | 1,4% | −4,1 pp | 8,7% | 2,2% | −6,5 pp | −2,2 pp |
| `049` | Na świętą Agatę wysuszy na płocie szmatę. | 64,6% | 60,4% | −4,1 pp | 62,1% | 61,8% | −0,2 pp | −8,7 pp |
| `187` | Jaki Jakub przed południem, taka zima przed Godami; jaki po południu, taka po Godach. | 57,9% | 49,2% | −8,7 pp | 57,6% | 46,5% | −11,1 pp | −6,3 pp |
| `320` | Święta Barbara po lodzie, Boże Narodzenie po wodzie. | 44,5% | 30,6% | −13,9 pp | 41,3% | 26,0% | −15,3 pp | −10,7 pp |

### 3.6. Główna tabela reguł istotnych statystycznie (FDR < 0,05 w ≥ 4/6 miast)

Wszystkie **61 przysłów** istotnych po korekcie Benjamini–Hochberga w co najmniej czterech z sześciu miast (42 w 6/6, 12 w 5/6 i 7 w 4/6) miało dodatni Lift (+0,3 do +95,2 pp; tab. 10; Top 15 reguł ogólnopolskich 6/6 oraz ich zmianę Δ przedstawiono na ryc. 3B–C). W grupie tej znalazło się 48 reguł kalendarzowych (`lata`) i 13 krótkoterminowych (`dni`), z podziałem na tryby: warunkowy (27), kalendarzowy bezwarunkowy (14), krótkoterminowy (13), korelacji zgodności (6) i dwustronny (1). Najliczniejsze operatory warunku to `absolute` (32), `quantile_wmo` (24), `directional` (3) i `variability` (2).

**Tabela 10.** Kompletna lista 61 polskich przysłów pogodowych osiągających istotność statystyczną po korekcie Benjamini–Hochberga (`FDR < 0,05`) w ≥ 4/6 miastach Polski (1960–2025; `results/wyniki_polska.csv`).

| # | ID | Przysłowie | Tryb | Operator | Miasta FDR | Śr. N | Skut. | Base. | Lift | Δ (pp) | Trend (/dek.) |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `219` | Na świętego Augustyna odchodzą już upały, a chłody się zaczynają. | kalendarzowa_bezwarunkowa | `quantile_wmo` | 6/6 | 66,0 lata | 68,9% | 0,0%\* | +68,9 pp | +3,5 pp | +3,4 |
| 2 | `058` | A po lutym marzec spieszy, koniec zimy wszystkich cieszy. | kalendarzowa_bezwarunkowa | `quantile_wmo` | 6/6 | 66,0 lata | 100,0% | 37,1% | +62,9 pp | +0,0 pp | +0,0 |
| 3 | `205` | Na Przemienienie Pańskie woda już chłodna i noc coraz zimniejsza. | kalendarzowa_bezwarunkowa | `quantile_wmo` | 6/6 | 66,0 lata | 62,1% | 0,0%\* | +62,1 pp | −5,0 pp | −0,1 |
| 4 | `190` | Od świętej Anki zimne wieczory i ranki. | kalendarzowa_bezwarunkowa | `quantile_wmo` | 6/6 | 66,0 lata | 56,8% | 0,0%\* | +56,8 pp | +6,6 pp | +3,0 |
| 5 | `442` | Scholastyka – mróz utyka, zanim Walenty nam zaświeci, obaczymy, mróz kark skręci. | warunkowa | `absolute` | 6/6 | 29,2 lata | 89,0% | 43,9% | +45,1 pp | +2,8 pp | +0,9 |
| 6 | `441` | Na św. Jacenty łamią się pod lodem pręty. | warunkowa | `absolute` | 6/6 | 29,2 lata | 81,0% | 39,6% | +41,4 pp | +0,1 pp | −0,5 |
| 7 | `655` | Gdy w grudniu śnieg pada, drugi rok taki sam zapowiada. | warunkowa | `absolute` | 6/6 | 39,3 lata | 100,0% | 59,6% | +40,4 pp | +0,0 pp | +0,0 |
| 8 | `445` | W świętego Konrada zima nie rada. | warunkowa | `absolute` | 6/6 | 25,8 lata | 84,7% | 46,2% | +38,5 pp | +15,6 pp | +4,4 |
| 9 | `135` | Przed Pankracym nie ma lata, po Bonifacym mróz odlata. | kalendarzowa_bezwarunkowa | `absolute` | 6/6 | 66,0 lata | 98,5% | 60,6% | +37,9 pp | +3,0 pp | +1,3 |
| 10 | `067` | Na świętego Kazimierza zima do morza zmierza. | kalendarzowa_bezwarunkowa | `quantile_wmo` | 6/6 | 66,0 lata | 74,7% | 42,4% | +32,3 pp | +19,2 pp | +4,6 |
| 11 | `065` | Na świętego Grzegorza idzie zima do morza. | kalendarzowa_bezwarunkowa | `quantile_wmo` | 6/6 | 66,0 lata | 87,1% | 56,3% | +30,8 pp | +9,6 pp | +2,4 |
| 12 | `657` | Pogoda na Wigilię Narodzenia, do Nowego Roku się nie zmienia. | korelacja_zgodnosci | `quantile_wmo` | 6/6 | 66,0 lata | 79,3% | 50,0% | +29,3 pp | −1,0 pp | −1,6 |
| 13 | `330` | Na świętego Szczepana bywa czasem zima przełamana. | warunkowa | `quantile_wmo` | 6/6 | 35,5 lata | 76,9% | 48,5% | +28,4 pp | +16,0 pp | +1,5 |
| 14 | `094` | Kwiecień-plecień – bo przeplata trochę zimy, trochę lata. | warunkowa | `variability` | 6/6 | 47,7 lata | 100,0% | 72,2% | +27,8 pp | +0,0 pp | +0,0 |
| 15 | `352` | Gdy deszcz bąble na wodzie robi, długo padać będzie. | krotkoterminowa | `absolute` | 6/6 | 2453,3 dni | 57,2% | 30,7% | +26,5 pp | −3,5 pp | −1,5 |
| 16 | `685` | Jeśli Maciej lodów nie roztopi, będą jeszcze chuchali w zimne ręce chłopi, a jak ciepło na Macieja, to już wiosny nadzieja. | dwustronna | `quantile_wmo` | 6/6 | 66,0 lata | 76,3% | 50,4% | +25,8 pp | +4,0 pp | +2,6 |
| 17 | `449` | Jaka pogoda w nocy świętego Piotra i Macieja, takiej czterdzieści dni i nocy nadzieja. | korelacja_zgodnosci | `quantile_wmo` | 6/6 | 66,0 lata | 75,8% | 50,0% | +25,8 pp | +5,0 pp | +2,9 |
| 18 | `419` | Na świętego Karola wyjrzy spod śniegu rola. | warunkowa | `absolute` | 6/6 | 23,2 lata | 41,3% | 16,2% | +25,2 pp | +4,6 pp | +5,6 |
| 19 | `447` | Gdy mróz w lutym dwudziestym drugim, dzień straszy nas mrozem długim. | warunkowa | `absolute` | 6/6 | 36,2 lata | 59,1% | 35,4% | +23,7 pp | −16,7 pp | −3,0 |
| 20 | `542` | Jaka Małgorzatka, takie będzie pół latka. | korelacja_zgodnosci | `quantile_wmo` | 6/6 | 66,0 lata | 73,2% | 50,0% | +23,2 pp | −3,0 pp | −2,3 |
| 21 | `078` | Święty Józef kiwnie brodą, idzie zimno na dół z wodą. | kalendarzowa_bezwarunkowa | `absolute` | 6/6 | 66,0 lata | 92,4% | 69,2% | +23,2 pp | +4,0 pp | +0,2 |
| 22 | `422` | Na świętego Ludwika koń na grudzie utyka. | warunkowa | `absolute` | 6/6 | 41,5 lata | 81,6% | 59,9% | +21,7 pp | −8,2 pp | −3,1 |
| 23 | `080` | Czterdziestu Męczenników – jakich, czterdzieści dni po nich takich. | korelacja_zgodnosci | `quantile_wmo` | 6/6 | 66,0 lata | 71,0% | 50,0% | +21,0 pp | +2,5 pp | +0,9 |
| 24 | `082` | Na świętą Gertrudę zima gubi grudę. | kalendarzowa_bezwarunkowa | `absolute` | 6/6 | 66,0 lata | 87,6% | 66,7% | +21,0 pp | +6,6 pp | +1,5 |
| 25 | `351` | Gdy deszcz w południe pada, na długo się słota zakłada. | krotkoterminowa | `absolute` | 6/6 | 7402,3 dni | 68,9% | 48,4% | +20,4 pp | −3,3 pp | −1,3 |
| 26 | `353` | Deszcz przy słońcu – jutro znów popada. | krotkoterminowa | `absolute` | 6/6 | 7402,3 dni | 50,3% | 30,7% | +19,6 pp | −2,4 pp | −1,0 |
| 27 | `680` | Starej baby taniec i deszcz ranny nietrwałe. | krotkoterminowa | `absolute` | 6/6 | 7402,3 dni | 50,3% | 30,7% | +19,6 pp | −2,4 pp | −1,0 |
| 28 | `440` | Gdy 10 lutego mróz panuje, jeszcze 40 dni takich zwiastuje. | warunkowa | `absolute` | 6/6 | 36,8 lata | 64,3% | 44,7% | +19,6 pp | −15,5 pp | −4,1 |
| 29 | `661` | W Gody słonko świeci, tak i tydzień zleci. | warunkowa | `quantile_wmo` | 6/6 | 36,8 lata | 53,1% | 34,3% | +18,8 pp | +14,4 pp | +4,8 |
| 30 | `011` | Jaki Nowy Rok, taki cały rok. | korelacja_zgodnosci | `quantile_wmo` | 6/6 | 65,0 lata | 68,7% | 50,0% | +18,7 pp | −4,2 pp | −3,1 |
| 31 | `417` | Na świętego Tymoteusza trzeba ci czapki, nie kapelusza. | warunkowa | `absolute` | 6/6 | 43,3 lata | 83,1% | 64,9% | +18,2 pp | −8,0 pp | +0,4 |
| 32 | `054` | Gdy na Katedrę świętego Piotra mróz trzyma, czterdzieści dni jeszcze będzie zima. | warunkowa | `absolute` | 6/6 | 36,2 lata | 40,7% | 23,7% | +16,9 pp | −11,5 pp | −1,6 |
| 33 | `451` | Zimno w Piotra Stolicę, czterdzieści dni takich naliczę. | warunkowa | `absolute` | 6/6 | 36,2 lata | 40,7% | 23,7% | +16,9 pp | −11,5 pp | −1,6 |
| 34 | `354` | Obfita rosa wieczorem i rankiem wróży pogodny dzień. | krotkoterminowa | `absolute` | 6/6 | 518,2 dni | 42,7% | 29,5% | +13,2 pp | +2,6 pp | +0,7 |
| 35 | `436` | Na dzień świętej Doroty ma być śniegu nad płoty. | warunkowa | `absolute` | 6/6 | 55,8 lata | 93,8% | 83,1% | +10,7 pp | −6,1 pp | −1,2 |
| 36 | `337` | Gdy słońce w chmury zachodzi, jutro deszcz nadchodzi. | krotkoterminowa | `quantile_wmo` | 6/6 | 5657,8 dni | 39,4% | 30,7% | +8,7 pp | −1,4 pp | −0,7 |
| 37 | `342` | Wysokie chmury wróżą pogodę, niskie zaś deszcz. | krotkoterminowa | `quantile_wmo` | 6/6 | 5657,8 dni | 39,4% | 30,7% | +8,7 pp | −1,4 pp | −0,7 |
| 38 | `345` | Wiatr wschodni przynosi pogodę i suszę. | krotkoterminowa | `directional` | 6/6 | 6711,8 dni | 51,5% | 44,2% | +7,3 pp | +2,3 pp | +0,8 |
| 39 | `348` | Gdy wiatr wieczorem cichnie, nazajutrz będzie pogoda. | krotkoterminowa | `quantile_wmo` | 6/6 | 5992,5 dni | 34,9% | 29,5% | +5,4 pp | +9,6 pp | +3,2 |
| 40 | `347` | Wiatr południowy ciepło i deszcz zapowiada. | krotkoterminowa | `directional` | 6/6 | 9479,8 dni | 53,3% | 49,9% | +3,4 pp | +1,1 pp | +0,3 |
| 41 | `344` | Wiatr zachodni deszcz przynosi. | krotkoterminowa | `directional` | 6/6 | 12804,0 dni | 33,3% | 30,7% | +2,6 pp | −1,8 pp | −0,9 |
| 42 | `355` | Gdy rano nie ma rosy, w południe będzie deszcz. | krotkoterminowa | `absolute` | 6/6 | 23588,8 dni | 31,0% | 30,7% | +0,3 pp | −1,4 pp | −0,6 |
| 43 | `113` | Bywa śnieg i w maju. | warunkowa | `absolute` | 5/6 | 3,2 lata† | 100,0% | 4,8% | +95,2 pp | +0,0 pp | — |
| 44 | `485` | Na św. Franciszka nieraz dobrze grzmi i łyska. | warunkowa | `absolute` | 5/6 | 10,8 lata | 55,6% | 17,2% | +38,5 pp | −17,4 pp | −8,7 |
| 45 | `020` | Od Fabiana i Sebastiana zima już przełamana. | kalendarzowa_bezwarunkowa | `quantile_wmo` | 5/6 | 66,0 lata | 60,1% | 34,9% | +25,2 pp | −14,1 pp | −6,7 |
| 46 | `099` | Na świętego Izydora często bywa chłodna pora. | warunkowa | `quantile_wmo` | 5/6 | 35,7 lata | 77,1% | 53,8% | +23,3 pp | +10,3 pp | +5,0 |
| 47 | `629` | Na Stanisława Kostkę ujrzysz śniegu drobnostkę, a na Ofiarowanie przydadzą się sanie. | kalendarzowa_bezwarunkowa | `absolute` | 5/6 | 66,0 lata | 38,9% | 18,2% | +20,7 pp | −5,0 pp | −2,8 |
| 48 | `041` | Kiedy luty schodzi, człek po wodzie brodzi. | kalendarzowa_bezwarunkowa | `absolute` | 5/6 | 66,0 lata | 58,8% | 38,6% | +20,2 pp | +17,7 pp | +3,7 |
| 49 | `177` | Jaka pogoda w Siedmiu Braci Śpiących, taka przez siedem tygodni następujących. | korelacja_zgodnosci | `quantile_wmo` | 5/6 | 66,0 lata | 69,4% | 50,0% | +19,4 pp | −0,5 pp | −1,5 |
| 50 | `649` | Na święty Ambroży poprawią się mrozy. | kalendarzowa_bezwarunkowa | `absolute` | 5/6 | 66,0 lata | 48,7% | 29,8% | +18,9 pp | −22,7 pp | −7,3 |
| 51 | `324` | Od świętej Łucji do Bożego Narodzenia dwanaście dni – jaki każdy dzień, taki miesiąc w nowym roku. | warunkowa | `quantile_wmo` | 5/6 | 34,5 lata | 84,1% | 68,5% | +15,6 pp | +36,4 pp | +13,6 |
| 52 | `531` | W dniu Wandy gdy słonko bezchmurnie zachodzi, święty Jan pogodą rolników nagrodzi. | warunkowa | `quantile_wmo` | 5/6 | 37,7 lata | 39,0% | 23,5% | +15,5 pp | −1,7 pp | −1,1 |
| 53 | `186` | Gdy w dzień świętej Magdaleny słońce świeci, piękna pogoda na żniwa przyleci. | warunkowa | `quantile_wmo` | 5/6 | 41,3 lata | 66,3% | 52,0% | +14,3 pp | +24,9 pp | +5,1 |
| 54 | `474` | Na św. Edwarda zimy pogarda. | warunkowa | `absolute` | 5/6 | 50,5 lata | 99,6% | 90,9% | +8,7 pp | +0,9 pp | +0,0 |
| 55 | `456` | W dzień świętego Romana pogoda utytłana. | warunkowa | `absolute` | 4/6 | 4,8 lata† | 48,6% | 4,0% | +44,6 pp | +24,7 pp | −7,4 |
| 56 | `466` | Gdy Franciszka z wichrem po polu hasa, może sypnąć śniegiem powyżej pasa. | warunkowa | `absolute` | 4/6 | 21,5 lata | 64,2% | 36,9% | +27,3 pp | +6,9 pp | +0,3 |
| 57 | `435` | Św. Agata w zimę bogata. | warunkowa | `absolute` | 4/6 | 22,5 lata | 81,8% | 55,3% | +26,5 pp | −11,9 pp | −1,4 |
| 58 | `111` | Na świętego Witalisa często jeszcze mróz naciska. | warunkowa | `absolute` | 4/6 | 19,8 lata | 46,9% | 21,5% | +25,5 pp | −42,9 pp | −13,3 |
| 59 | `050` | Po świętej Dorocie wyschną chusty na płocie. | kalendarzowa_bezwarunkowa | `quantile_wmo` | 4/6 | 66,0 lata | 48,2% | 30,8% | +17,4 pp | +4,5 pp | +2,6 |
| 60 | `104` | Na świętego Rudolfa nie siej jeszcze ogórka, bo przymrozek zetnie z podwórka. | warunkowa | `absolute` | 4/6 | 36,7 lata | 74,7% | 58,1% | +16,6 pp | −17,1 pp | −7,0 |
| 61 | `349` | Gdy wiatr się kręci, deszcz się święci. | krotkoterminowa | `variability` | 4/6 | 4237,3 dni | 32,5% | 30,7% | +1,8 pp | +0,1 pp | −0,1 |

*\*W wierszach `219`, `205` i `190` (`delta_lt_0`) wartość `Baseline = 0,0%` wynika z braku referencyjnego okna `other_sub` w kontrolnym teście przed datą (zob. sekcja 4.4); nominalny Lift jest tam zawyżony względem rzeczywistej przewagi nad przypadkiem. †Wiersze `113` i `456` mają małą liczebność warunku (`N < 10` lat).*  
*Pary z identycznym odwzorowaniem algorytmicznym w parserze: `353`/`680`, `337`/`342`, `054`/`451`.*

Poza tabelą 10, w rankingu Top 15 przysłów kalendarzowych (`N ≥ 10` lat) wg wskaźnika Lift znalazły się jeszcze dwie reguły z niższą liczbą miast FDR: `485` (poz. 9 w `kalibracja_i_wyniki.md`, już ujęta jako #44 powyżej, 5/6) oraz `671` („W noc Sylwestrową łagodnie, będzie kilka dni pogodnie.”; `N = 12,7` lat, skuteczność 66,5%, *baseline* 37,2%, Lift +29,3 pp, Δ = −14,9 pp, 1/6 miast FDR).

### 3.7. Największe mity oraz reguły o najsilniejszym spadku i wzroście w czasie

Spośród przysłów warunkowych i korelacyjnych (`N ≥ 10` lat) dziesięć osiągnęło skuteczność drastycznie niższą od własnego poziomu bazowego (tab. 11). Na czele listy znalazły się mity mrozowo-zimowe, w tym odwrócona reguła o Gromnicznej (`047`, Lift −21,6 pp), św. Walentym (`444`, −22,1 pp), św. Barbarze i Mikołaju (`321`, −19,4 pp), św. Klemensie (`304`, −18,7 pp) i grudniu jako miesiącu „największych mrozów” (`310`, 0,0% wobec 16,2% *baseline*). Dwie pierwsze pozycje (`056`, `055`) zakodowano w parserze jako `korelacja_odwrotna` (zmiana znaku między 24 II a kolejnymi 20–21 dniami), co tłumaczy ich bardzo niski wynik (18,4% i 19,2%) — w rzeczywistości koniec lutego i pierwsza połowa marca cechują się silną **autokorelacją dodatnią** (potwierdzoną przez tryb dwustronny `685`: 76,3%, Lift +25,8 pp, 6/6 FDR).

**Tabela 11.** Dziesięć przysłów o najniższym zysku informacyjnym (Lift < 0) względem *baseline* (`kalibracja_i_wyniki.md`).

| # | ID | Przysłowie | Tryb | Śr. N | Skuteczność | Baseline | Lift | Δ (pp) |
|---:|---|---|---|---:|---:|---:|---:|---:|
| 1 | `056` | Na święty Maciej lody łamie, a jak nie ma co łamać, to je sam zrobi. | korelacja_odwrotna | 66,0 | 18,4% | 48,5% | −30,1 pp | −1,5 |
| 2 | `055` | Święty Maciej zimę traci, albo ją bogaci. | korelacja_odwrotna | 66,0 | 19,2% | 48,6% | −29,4 pp | −3,0 |
| 3 | `453` | Przed Maciejem jak połamie lody, po Macieju szukaj pod lodem wody. | warunkowa | 26,5 | 15,8% | 40,9% | −25,1 pp | −23,2 |
| 4 | `444` | Gdy na św. Walenty mróz, chowaj sanie, szykuj wóz. | warunkowa | 39,8 | 18,5% | 40,7% | −22,1 pp | +11,9 |
| 5 | `047` | Gdy na Gromniczną z dachu ciecze, zima się jeszcze długo wlecze. | warunkowa | 25,8 | 16,5% | 38,1% | −21,6 pp | −7,8 |
| 6 | `321` | Święta Barbara mrozi, a święty Mikołaj lód wozi. | warunkowa | 40,2 | 24,5% | 43,9% | −19,4 pp | −21,0 |
| 7 | `304` | Święty Klemens zimę niesie. | warunkowa | 35,0 | 11,6% | 30,3% | −18,7 pp | −3,3 |
| 8 | `631` | Od świętej Salomei zima jest w nadziei. | warunkowa | 38,5 | 4,0% | 22,0% | −17,9 pp | +4,2 |
| 9 | `437` | Po świętej Dorocie wyschną chusty na płocie, a jak nie wyschną, to człeka mrozy do chałupy wepchną. | warunkowa | 27,7 | 0,9% | 17,9% | −17,0 pp | −2,0 |
| 10 | `310` | Grudzień najgorszy zaś, bo największych mrozów czas. | warunkowa | 37,8 | 0,0% | 16,2% | −16,2 pp | +0,0 |

Największe spadki skuteczności między 1960–1992 a 1993–2025 (`N ≥ 5` lat w obu podokresach; tab. 12) dotyczą niemal wyłącznie **późnych przymrozków, mrozów zimowych i prognoz surowej zimy** (np. `111` św. Witalis: −42,9 pp, `245` noc jasna na Michała: −40,1 pp, `425` Gromniczna–Maciej: −36,3 pp, `015` Trzej Królowie: −27,1 pp, `411` św. Małgorzata: −24,7 pp, `413` Fabian i Sebastian: −24,2 pp). Odwrotnie, wszystkie dziesięć rekordowych **wzrostów** (+41,4 do +78,1 pp; tab. 12) dotyczy słonecznego, pogodnego lub upalnego lata (`103` św. Justyna: +78,1 pp, `405` Jan Dobry: +58,6 pp, `134` św. Stanisław: +56,1 pp, `416` Wincenty i Paweł: +54,8 pp, `160` św. Wit: +47,5 pp, `152` św. Norbert: +42,4 pp, `543` kanikuła Małgorzaty: +41,4 pp).

**Tabela 12.** Przysłowia o największym spadku (górna część, Top 15) i największym wzroście (dolna część, Top 10) skuteczności między 1960–1992 a 1993–2025 (`kalibracja_i_wyniki.md`).

| Kierunek | ID | Przysłowie | 1960–1992 | 1993–2025 | Δ (pp) | Trend (/dek.) |
|---|---|---|---:|---:|---:|---:|
| Spadek 1 | `111` | Na świętego Witalisa często jeszcze mróz naciska. | 57,1% | 14,3% | −42,9 | −13,3 |
| Spadek 2 | `533` | Jak się Janek rozczuli, a Magdalena go nie utuli, to będzie płakał do świętej Urszuli. | 57,4% | 16,5% | −40,8 | −12,6 |
| Spadek 3 | `245` | Gdy noc jasna na Michała, to nastąpi zima trwała. | 77,6% | 37,6% | −40,1 | −11,3 |
| Spadek 4 | `280` | Czasem w listopad nie palisz i rąbala precz oddalisz, ale w grudniu musisz durniu. | 65,8% | 28,7% | −37,1 | −10,7 |
| Spadek 5 | `425` | Kiedy Gromniczna zimę traci, to święty Maciej ją wzbogaci. | 56,3% | 20,0% | −36,3 | −14,1 |
| Spadek 6 | `203` | Gdy na świętego Dominika skwar dopieka, to zima mroźna i długa nas czeka. | 83,0% | 53,0% | −30,0 | −6,6 |
| Spadek 7 | `052` | Gdy na święty Walek deszcze, mrozy wrócą jeszcze. | 49,9% | 20,2% | −29,8 | −8,8 |
| Spadek 8 | `546` | Ciepły święty Jakub, zimne Boże Narodzenie. | 72,4% | 43,5% | −28,8 | −9,2 |
| Spadek 9 | `015` | Gdy w Trzech Króli mróz trzyma, będzie jeszcze długa zima. | 58,8% | 31,6% | −27,1 | −6,1 |
| Spadek 10 | `626` | Jeśli mglisto na Marcina, będzie lekka zima, Marcinowa zaś pogoda mrozów zimie doda. | 79,7% | 54,3% | −25,4 | −6,1 |
| Spadek 11 | `161` | Gdy na świętego Alojzego deszcz pada, to zima będzie ostra i biała. | 77,7% | 52,5% | −25,1 | −6,8 |
| Spadek 12 | `411` | Gdy na Małgorzaty mróz, jeszcze długo nie pojedzie wóz. | 88,6% | 63,9% | −24,7 | −4,9 |
| Spadek 13 | `642` | Jeżeli na świętego Andrzeja wiatr i mgła, to od Bożego Narodzenia będzie sroga zima. | 83,2% | 58,6% | −24,5 | −6,5 |
| Spadek 14 | `316` | Na Mikołaja wody, na Gody lody. | 68,0% | 43,5% | −24,5 | −6,2 |
| Spadek 15 | `413` | Fabian i Sebastian gdy mróz dadzą, srogą zimę przyprowadzą. | 88,1% | 63,9% | −24,2 | −4,6 |
| Wzrost 1 | `103` | Gdy na świętego Justyna pogoda, to na całe lato uroda. | 11,1% | 89,1% | +78,1 | +25,0 |
| Wzrost 2 | `405` | Gdy słońce przygrzewa na Jana Dobrego, spodziewać się można lata pogodnego. | 10,3% | 68,9% | +58,6 | +16,8 |
| Wzrost 3 | `134` | Gdy na świętego Stanisława deszcz pada, ładne lato zapowiada. | 27,1% | 83,2% | +56,1 | +18,6 |
| Wzrost 4 | `416` | Gdy na Wincentego i Nawrócenie Pawła pogoda świeci, spodziewajcie się dobrego lata, dzieci. | 28,8% | 83,6% | +54,8 | +19,9 |
| Wzrost 5 | `160` | Gdy na świętego Wita słonko świeci, piękna pogoda na żniwa leci. | 30,1% | 77,5% | +47,5 | +14,9 |
| Wzrost 6 | `139` | Na świętego Filipa Nereusza deszcz – pogodne żniwa wieszcz. | 33,9% | 78,0% | +44,1 | +13,2 |
| Wzrost 7 | `162` | Gdy na świętego Alojzego słońce jasno świeci, ciepłe lato do nas leci. | 7,0% | 50,2% | +43,3 | +11,7 |
| Wzrost 8 | `018` | Na świętego Antoniego mróz srogi – w lecie upały i żniwa bez trwogi. | 1,6% | 44,6% | +42,9 | +12,8 |
| Wzrost 9 | `152` | Na świętego Norberta, gdy słońce grzeje, lato pogodne się śmieje. | 33,9% | 76,3% | +42,4 | +14,9 |
| Wzrost 10 | `543` | Ze świętą Małgorzatą upał przybiera, kanikułę otwiera. | 54,5% | 96,0% | +41,4 | +14,7 |

### 3.8. Odkrycie współczesnych reguł i „nowych przysłów” (1993–2025)

W systematycznym skanie 47 011 par reguła × miasto (8 324 unikalne reguły) w latach 1993–2025 surową istotność `p < 0,05` osiągnęło 9 596 par (20,4%), korektę wewnątrz rodziny (`FDR_rodzina < 0,05`) przetrwało 7 244 par (15,4%), a globalną (`FDR_global < 0,05`) **6 982 pary (14,9%)** (`results/nowe_przyslowia_1993_2025.md`; tab. 13). Wyniki ostro rozdzieliły skale czasowe: kryterium ≥ 4/6 miast (`FDR_global < 0,05`) spełniło **959** reguł krótkoterminowych (rodzina A; 639 w 6/6 miast) oraz **51** reguł dat przełomowych (rodzina C; 9 w 6/6 miast), natomiast w **rodzinie B (miesięcznej i sezonowej) nie przetrwała żadna reguła (`0` par `FDR_rodzina < 0,05`, `0` reguł ≥ 4/6 globalnie)**. Kontrolne korelacje Spearmana po usunięciu trendu liniowego również nie osiągnęły istotności po korekcie BH (najsilniejsze pary: luty `T_anom` → marzec `T_anom` *r* = +0,448, 6/6 surowo `p < 0,05`, `q_BH = 0,847`; lipiec `Rsw_anom` → wrzesień `T_anom` *r* = +0,397, 4/6 surowo, `q_BH = 0,847`).

**Tabela 13.** Podsumowanie systematycznego skanu 47 011 hipotez w latach 1993–2025 (`results/nowe_przyslowia_1993_2025.md`).

| Rodzina reguł | Liczba reguł | Testy (× miasto) | Pary `FDR_rodzina < 0,05` | Pary `FDR_global < 0,05` | Reguły ≥ 4/6 (`FDR_global`) | Reguły 6/6 (`FDR_global`) |
|---|---:|---:|---:|---:|---:|---:|
| **A. Krótkoterminowe (1–7 dni)** | 3 690 | 21 600 | 6 647 | 6 255 | 959 | 639 |
| **B. Miesięczne i sezonowe** | 3 528 | 18 864 | 0 | 75\* | 0 | 0 |
| **C. Daty przełomowe (skan 365 dni)** | 1 106 | 6 547 | 597 | 652 | 51 | 9 |
| **Razem** | **8 324** | **47 011** | **7 244** | **6 982** | **1 010** | **648** |

*\*Pojedyncze pary rodziny B w `FDR_global` wynikają wyłącznie z połączenia z 6 255 silnymi sygnałami rodziny A; wewnątrz samej rodziny B `FDR_rodzina < 0,05` daje 0 par.*

Po odfiltrowaniu zdublowanych horyzontów i autokorelacji tej samej zmiennej wyłoniono **Top 15 rozłącznych współczesnych przysłów pogodowych** (13 istotnych w 6/6 miast, 2 w 5/6; tab. 14). Najsilniejszym predyktorem międzyzmiennowym okazała się wiosenna zawierucha zapowiadająca przymrozek w ciągu 3 dni (85,5% vs 32,2%, Lift **+53,3 pp**, OR 13,18, 6/6 miast; kontrola miesięczna potwierdziła Lift +54,7 pp w kwietniu i +19,9 pp w marcu). Silną i trwałą moc wykazały też sezonowe reguły wiatru (zimowy NE → chłód +37,7 pp, 6/6; letni SE → ciepło +31,4 pp, 6/6), 3-dobowe skoki `|ΔT| ≥ 6°C` (+37,6 i +37,5 pp), zimowa `plucha_szaruga` tłumiąca mróz (+36,4 pp, podpis NAO+), letnia wichura przerywająca upał (+35,3 pp), letnie skrajności promieniowania (`Rsw < P10` i `> P90`), zimowa szadź zapowiadająca mgłę (+21,2 pp) oraz słoneczna wiosna zapowiadająca suchy dzień (+20,4 pp).

**Tabela 14.** Top 15 współczesnych reguł pogodowych odkrytych w latach 1993–2025 (≥ 4/6 miast `FDR_global < 0,05`; `results/nowe_przyslowia_1993_2025.csv`).

| # | ID reguły | Rodz. | Nowoczesne przysłowie | Skut. 93–25 | Base. 93–25 | Lift 93–25 | OR (med.) | Miasta FDR | Lift 60–92 | Δ Lift |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | `A\|MAM\|flag_zawierucha\|przymrozek_3d` | A | *Gdy wiosną zawierucha dmucha, przez trzy dni przymrozek po niej czuwa.* | 85,5% | 32,2% | +53,3 pp | 13,18 | 6/6 | +42,9 pp | +10,4 pp |
| 2 | `A\|DJF\|wind=NE\|cold_p2_1d` | A | *Gdy zimą wiatr z północnego wschodu ciągnie, chłodna anomalia wnet Polskę zagarnie.* | 87,4% | 49,6% | +37,7 pp | 7,29 | 6/6 | +34,7 pp | +3,0 pp |
| 3 | `A\|DJF\|dT3<=-6C\|cold_p2_1d` | A | *Gdy w trzy zimowe dni sześć stopni ucieknie, chłód nazajutrz jeszcze nie zmięknie.* | 87,2% | 49,6% | +37,6 pp | 7,55 | 6/6 | +39,4 pp | −1,8 pp |
| 4 | `A\|JJA\|dT3>=+6C\|warm_p2_1d` | A | *Gdy latem w trzy dni sześć stopni przybędzie, nazajutrz upał jeszcze nie odejdzie.* | 87,3% | 49,8% | +37,5 pp | 6,78 | 6/6 | +36,8 pp | +0,7 pp |
| 5 | `A\|DJF\|flag_plucha_szaruga\|warm_p2_1d` | A | *Gdy zimą plucha i szaruga rządzi, mróz następnego dnia błądzi.* | 86,8% | 50,4% | +36,4 pp | 7,30 | 6/6 | +30,2 pp | +6,1 pp |
| 6 | `A\|JJA\|flag_wichura\|cold_p2_1d` | A | *Letnia wichura upał przerywa — nazajutrz w kraju znacznie chłodniej bywa.* | 85,5% | 50,2% | +35,3 pp | 7,28 | 6/6 | +40,3 pp | −5,0 pp |
| 7 | `C\|02-12\|persist_T_hi->21dT_hi` | C | *Nowy Maciej dwunastego: jak w lutym dwunastego ciepło, trzy tygodnie przedwiośnie się wlekło.* | 83,2% | 48,5% | +34,7 pp | 20,22 | 6/6 | +20,3 pp | +14,4 pp |
| 8 | `A\|JJA\|sw<P10_wmo\|cold_p2_1d` | A | *Gdy latem niebo ciemne i słońca brakuje, nazajutrz chłód się w kraju rozgościć próbuje.* | 82,7% | 50,2% | +32,6 pp | 5,96 | 6/6 | +28,9 pp | +3,6 pp |
| 9 | `A\|JJA\|wind=SE\|warm_p2_1d` | A | *Gdy latem z południowego wschodu powieje, upał się nazajutrz rozleje.* | 81,3% | 49,8% | +31,4 pp | 5,41 | 6/6 | +34,3 pp | −2,9 pp |
| 10 | `A\|JJA\|sw>P90_wmo\|warm_p2_1d` | A | *Gdy latem słońce ponad normę praży, nazajutrz też gorący dzień się przydarzy.* | 80,4% | 49,8% | +30,6 pp | 5,87 | 6/6 | +35,1 pp | −4,5 pp |
| 11 | `C\|02-22\|maciej_T<=0->21dT<0` | C | *Jeśli dwudziestego drugiego lutego mróz trzyma, w marcu jeszcze wróci zima.* | 55,8% | 30,3% | +25,5 pp | 34,21 | 6/6 | +12,0 pp | +13,5 pp |
| 12 | `A\|DJF\|flag_szadz\|fog_3d` | A | *Gdy zimą szadź gałęzie bieli, w trzy dni mgła się znów ośmieli.* | 52,5% | 31,3% | +21,2 pp | 2,77 | 6/6 | +16,8 pp | +4,4 pp |
| 13 | `A\|MAM\|sw>P90_wmo\|dry_le05mm_1d` | A | *Gdy wiosną słońce ponad miarę grzeje, i jutro deszcz z nieba nie poleje.* | 78,6% | 58,2% | +20,4 pp | 3,16 | 6/6 | +23,9 pp | −3,5 pp |
| 14 | `C\|09-18\|persist_T_hi->21dT_hi` | C | *Jaki osiemnasty września, takie trzy tygodnie złotej jesieni.* | 78,1% | 48,5% | +29,6 pp | 20,22 | 5/6 | +10,5 pp | +19,2 pp |
| 15 | `C\|02-07\|maciej_T<=0->21dT<0` | C | *Jeśli siódmego lutego mróz trzyma, do końca miesiąca nie odpuści zima.* | 78,7% | 53,0% | +25,7 pp | 9,95 | 5/6 | +18,4 pp | +7,3 pp |

W rodzinie C skan 365 dni wykazał **przesunięcie zimowo-przedwiosennego punktu zwrotnego o 12 dni wcześniej**: w latach 1993–2025 tradycyjny 24 lutego spadł do 0/6 miast `FDR_global < 0,05` dla progu absolutnego (49,5%) i 1/6 dla trwałości względnej (67,7%), podczas gdy najsilniejszym punktem 21-dniowej blokady reżimu stał się **12 lutego** (83,2%, Lift **+34,7 pp**, 6/6 miast, Δ Lift +14,4 pp względem 1960–1992), obok dat 7 lutego (78,7%, 5/6) i 22 lutego (55,8%, 6/6) dla progu mrozowego oraz jesiennego punktu **18 września** (78,1%, Lift +29,6 pp, 5/6, Δ Lift +19,2 pp).

Równolegle istotnie przesunęły się klimatyczne daty progowe (tab. 15): początek termicznej wiosny przyspieszył o **−16,5 dnia** (24 III → 7 III, *p* = 1,21×10⁻⁹), ostatni przymrozek wiosenny o **−10,0 dni** (27 IV → 17 IV, *p* = 3,30×10⁻¹²), początek termicznego lata o **−5,5 dnia** (18 V → 12 V, *p* = 5,99×10⁻⁶), a koniec lata wydłużył się o **+6,0 dni** (19 IX → 25 IX, *p* = 2,47×10⁻³), bez istotnej zmiany dla jesiennego przymrozku i początku zimy. Prawdopodobieństwo przymrozku w tradycyjnym oknie „Zimnych Ogrodników” (12–15 V) spadło z 2,3% do **0,1%**, podczas gdy w „nowych kwietniowych ogrodnikach” (18–24 IV) wyniosło nadal **10,7%** (spadek z 20,4%), a kwietniowy dołek termiczny cofnął się z 27 IV na 20 IV.

**Tabela 15.** Przesunięcia klimatycznych dat progowych (mediana z 6 miast × 33 lata, test Manna–Whitneya) oraz prawdopodobieństwo przymrozku wiosennego (`results/nowe_przyslowia_1993_2025.md`).

| Zjawisko progowe / okno | 1960–1992 | 1993–2025 | Przesunięcie | *p* (Mann–Whitney) |
|---|---:|---:|---:|---:|
| Początek termicznej wiosny (`5d T_mean ≥ 5°C`) | 24 III (DOY 83,0) | 7 III (DOY 66,5) | −16,5 dnia | 1,21×10⁻⁹ |
| Ostatni przymrozek wiosenny (`T_min ≤ 0°C`) | 27 IV (DOY 117,0) | 17 IV (DOY 107,0) | −10,0 dni | 3,30×10⁻¹² |
| Początek termicznego lata (`5d T_mean ≥ 15°C`) | 18 V (DOY 137,5) | 12 V (DOY 132,0) | −5,5 dnia | 5,99×10⁻⁶ |
| Ostatni dzień gorący (`T_max ≥ 25°C`) | 31 VIII (DOY 243,0) | 1 IX (DOY 244,0) | +1,0 dzień | 9,27×10⁻³ |
| Koniec termicznego lata (ostatnie `5d T_mean ≥ 15°C`) | 19 IX (DOY 262,0) | 25 IX (DOY 268,0) | +6,0 dni | 2,47×10⁻³ |
| Pierwszy przymrozek jesienny (`T_min ≤ 0°C`) | 28 X (DOY 301,0) | 27 X (DOY 300,5) | −0,5 dnia | 0,864 |
| Początek termicznej zimy (`5d T_mean ≤ 0°C`) | 26 XI (DOY 330,0) | 27 XI (DOY 331,0) | +1,0 dzień | 0,509 |
| Prawdopodobieństwo przymrozku, 18–24 IV | 20,4% | 10,7% | −9,7 pp | — |
| Prawdopodobieństwo przymrozku, 12–15 V (Zimni Ogrodnicy) | 2,3% | 0,1% | −2,2 pp | — |

---

## 4. Dyskusja i Wnioski

### 4.1. Dlaczego przysłowia mrozowe tracą sprawdzalność

Fizyczną przyczyną erozji przysłów zimowych i wiosenno-mrozowych jest asymetryczne ocieplenie półrocza chłodnego oraz przesunięcie rozkładu temperatur względem stałych progów fazowych wody (0°C) i siarczystego mrozu (−10°C). Między okresami 1960–1992 i 1993–2025 w sześciu badanych miastach średnia temperatura roczna ERA5 wzrosła o +1,21°C, a temperatura zimy (DJF) o **+1,65°C** (do +1,97°C w Krakowie). Liczba dni z `T_min ≤ 0°C` zmalała od 9,3 (Wrocław) do 19,2 dnia rocznie (Gdańsk), liczba dni z `T_min < −10°C` spadła od 4,0 (Gdańsk) do 10,7 dnia rocznie (Kraków; w Suwałkach z 27,1 do 18,6), a roczna suma opadu śniegu obniżyła się od 4,9% (Lublin) do 21,3% (Kraków).

Przesunięcie to uderza w przysłowia mrozowe dwutorowo. Najpierw maleje częstość spełnienia warunku (`N_warunek` spadło średnio o −14,0% dla reguł `mroz`). Następnie słabnie bezwładność ujemnej anomalii termicznej: nawet jeśli 24 lutego średnia dobowa spada poniżej 0°C, średnia z kolejnych 21 dni coraz rzadziej utrzymuje się poniżej zera. Dlatego trafność św. Macieja obniżyła się we wszystkich sześciu miastach (−18,4 do −33,3 pp), a zima w pasie południowo-zachodnim (Wrocław: −2,78 pp dla całej grupy termicznej) przekroczyła próg częstych zim dodatnich (średnia DJF wzrosła z −0,80°C do +0,76°C). W grupie termicznej przetrwały przede wszystkim reguły wyrażające **względną autokorelację** (np. `685` w trybie dwustronnym: 76,3%, 6/6 FDR; `449`: 75,8%, 6/6 FDR) oraz reguły opisujące **statystycznie pewne przejścia pór roku** (`058`, `065`, `067`, `078`, `082`).

### 4.2. Pozorny wzrost przysłów radiacyjnych (*global brightening*)

Gwałtowny wzrost skuteczności reguł słonecznych i „pogodnych” (+13,62 pp między podokresami; +16,21 pp w oknach kroczących od 1970–1989 do 2006–2025) nie dowodzi poprawy zdolności prognostycznej dawnych obserwatorów. Jest to **artefakt niestacjonarności tła radiacyjnego** wynikający z odniesienia do normy WMO 1961–1990. Okres ten przypada na apogeum europejskiego przyciemnienia słonecznego (*global dimming*), wywołanego wysoką emisją aerozoli siarczanowych (Wild i in., 2005; Wild, 2009). Po 1989 roku spadek emisji SO₂ i częstsze blokady wyżowe latem przyniosły w Polsce silny wzrost usłonecznienia i promieniowania krótkofalowego (Bartoszek i in., 2021; Matuszko i in., 2022). W naszym zbiorze ERA5 promieniowanie w sezonie IV–VIII wzrosło o +9,2% (+1,52 MJ m⁻² d⁻¹), przy spadku zachmurzenia o 4,6 pp.

W konsekwencji stały kwantyl `P75_doy` z lat 1961–1990 jest po 1993 roku przekraczany znacznie częściej (`N_warunek` wzrósł o +25,0%), zarówno w dniu warunku, jak i w letnim oknie prognozy. Reguła `103` („Gdy na świętego Justyna pogoda, to na całe lato uroda.”) skoczyła z 11,1% do 89,1%, ale w całym okresie tylko 5,3% par radiacyjnych przetrwało korektę FDR przy średnim Lift zaledwie +2,30 pp. Wniosek ten stanowi przestrogę metodologiczną: ocena przysłów radiacyjnych lub letnich względem historycznej bazy 1961–1990 może mylnie zawyżać ich „aktualną sprawdzalność” w warunkach zmiany tła klimatycznego.

### 4.3. Dlaczego reguły kierunku wiatru przetrwały

Krótkoterminowe reguły kierunku wiatru potwierdziły hipotezę H3: opierają się na bezpośredniej **adwekcji mas powietrza** kontrolowanej przez rozkład lądu i oceanu, który nie zmienia się w skali dekad. W danych ERA5 między 1960–1992 i 1993–2025 częstość żadnego z ośmiu sektorów wiatru nie przesunęła się o więcej niż 0,99 pp. Dzięki temu wiatr wschodni (`345`, napływ suchej masy kontynentalnej z sektora wyżowego) utrzymywał stabilną przewagę w zapowiadaniu pogody bezdeszczowej (51,5%, Lift +7,3 pp, Δ = +2,3 pp, 6/6 FDR), wiatr południowy (`347`) zapowiadał wzrost temperatury (53,3%, Lift +3,4 pp, Δ = +1,1 pp, 6/6 FDR), a wiatr zachodni (`344`) niósł atlantycki deszcz (33,3%, Lift +2,6 pp, Δ = −1,8 pp, 6/6 FDR). Dla całej krótkoterminowej czwórki (`dni`) dryf 66-letni wyniósł jedynie +0,36 pp (+0,08 pp/dek.).

Odmiennie zachowały się sezonowe reguły wiatrowe (`lata`, 13 reguł): ich skuteczność jako predyktorów nadchodzącej zimy okazała się nieistotna (1,3% FDR < 0,05). Duże wzrosty reguł `239` (+28,6 pp) i `625` (+28,3 pp), łączących wiatr południowy jesienią z łagodną zimą powyżej `P50_wmo`, są artefaktem tego samego ocieplenia zim, które obniżyło trafność reguł mrozowych.

### 4.4. Ograniczenia reanalizy ERA5 i metodologii operacjonalizacji

1. **Skala i parametryzacja ERA5.** Zastąpienie punktowych stacji IMGW reanalizą ERA5 (~0,25° siatki poziomej w Open-Meteo) zapewnia jednorodność przestrzenną i brak luk, lecz wygładza zjawiska lokalne: inwersje kotlinne (Kraków), bryzę morską (Gdańsk), przymrozki przygruntowe (zastąpione tu temperaturą 2 m) i punktowe opady konwekcyjne. Burze, rosa, szron i mgła zostały odwzorowane przy pomocy reguł zastępczych (*proxy*), które zawyżają lub zaniżają rzeczywistą częstość obserwacji wzrokowych. Ponadto przed erą satelitarną (1979 r.) asymilacja danych chmurowych i radiacyjnych w reanalizie podlegała większej niepewności niż w ostatnich dekadach (Hersbach i in., 2020), co wymaga w przyszłości krzyżowej walidacji na jednorodnych szeregach aktynometrycznych IMGW.
2. **Niejednoznaczność automatycznego parsowania.** W skali 501 reguł nieuniknione okazały się przypadki brzegowe mapowania reguł: (a) w trzech regułach bezwarunkowych schyłku lata (`219`, `205`, `190`) funkcja okna kontrolnego nie przekazała okresu odniesienia dla operatora `delta_lt_0`, przez co `Baseline` spadł do 0,0% (samo ochłodzenie po maksimum termicznym w 56,8–68,9% lat jest zjawiskiem rzeczywistym, ale nominalny Lift jest zawyżony); (b) trzy reguły kierunkowe (`193`, `260`, `506`) dały 0,0% przez skrajny próg kwantylowy (`P25 = 0,0 mm/d` dla opadu dobowego) lub przypisanie całego miesiąca do okna warunku; (c) pary bliskoznaczne (`353`/`680`, `337`/`342`, `054`/`451`) zmapowano do identycznych warunków obliczeniowych; (d) `287` („Święty Marcin na białym koniu”) zakodowano jako warunek `T_mean > P50` zamiast chłodu, a `055`/`056` jako `korelacja_odwrotna`.
3. **Korekta FDR i korelacja przestrzenna.** Korekta Benjamini–Hochberga zastosowana na wszystkich 3 006 parach zakłada niezależność lub dodatnią zależność testów. Ponieważ stacje w Polsce podlegają wspólnym sytuacjom synoptycznym, testy dla 6 miast są silnie skorelowane przestrzennie. W konsekwencji kryterium „FDR < 0,05 w ≥ 4/6 miast” jest odpornym filtrem spójności geograficznej, ale nie stanowi sześciu całkowicie niezależnych replikacji. Dodatkowym ograniczeniem dla reguł `113` i `456` w tabeli 10 jest mała liczebność warunku (`N < 10` lat).
4. **Horyzont czasowy i kalendarz.** Przesunięcie juliańskie +10 dni odpowiada reformie z 1582 r. (dla XIX w. wynosiło +12, a dla XX w. +13 dni). Niewielki średni zysk (+0,95 pp, z wyraźnym rozstrzałem od −13,9 do +14,7 pp) pokazuje, że na polskie przysłowia wpływały równocześnie różne epoki i drogi zapożyczeń (zachodnia i wschodnia), więc nie istnieje jedna uniwersalna korekta daty dla całego korpusu.

### 4.5. Znaczenie dla komunikacji zmian klimatu i współczesne „przysłowia z danych”

Empiryczna weryfikacja przysłów pogodowych przekłada abstrakcyjny wzrost średniej temperatury globalnej na doświadczenie kulturowe zrozumiałe poza środowiskiem akademickim. Zestawienie konkretnego przekazu — utrata niemal 20–33 pp skuteczności św. Macieja w Gdańsku, Lublinie, Krakowie i Suwałkach przy jednoczesnym przetrwaniu fizyki wiatru wschodniego i zachodniego — jasno odróżnia **zmianę klimatu termiczno-radiacyjnego** (spadek mrozów, mniej śniegu, więcej letniego słońca względem 1961–1990) od niezmiennej **podstawowej mechaniki adwekcji**. W kontekście dezinformacji klimatycznej pokazanie, że „przysłowia o słońcu sprawdzają się dziś częściej” nie z powodu trafności przepowiedni, lecz wskutek *global brightening* i cieplejszej bazy względem normy 1961–1990, uczy krytycznego czytania wskaźników bezwzględnych i roli okresu referencyjnego.

Skan odkrywczy z lat 1993–2025 domyka ten obraz konstruktywnie: zamiast ograniczać się do tezy o wymieraniu folkloru, pokazuje konkretne przesunięcie kalendarza — termiczna wiosna przychodzi o 16,5 dnia wcześniej, ostatni przymrozek cofnął się o 10 dni (spychając ryzyko majowych „Zimnych Ogrodników” do 0,1%, zbieżnie z wynikami Škvareninovej i in., 2022), a główny lutowy punkt zwrotny przesunął się z 24 na 12 lutego (Lift +34,7 pp, 6/6 miast). Jednocześnie całkowity brak istotnych binarnych reguł miesięczno-sezonowych (0 z 3 528 kandydatek w rodzinie B) wyznacza fizyczną granicę przewidywalności: realne reguły empiryczne w Polsce działają w skali synoptycznej 1–7 dni (959 reguł w rodzinie A) oraz w 2–3-tygodniowych oknach bezwładności przełomów pór roku, a nie na wielomiesięcznych przeskokach kalendarzowych.

### 4.6. Wnioski

1. **Hipoteza H1 potwierdziła się dla reguł termicznych i mrozowych:** przy ociepleniu rocznym +1,21°C (DJF +1,65°C) skuteczność podgrupy termicznej spadła w każdym z sześciu miast (średnio −0,91 pp; Wrocław −2,78 pp), a reguł mrozowo-przymrozkowych o −2,72 pp (−0,67 pp/dek.), przy spadku częstości mrozu (`N_warunek` −14,0%) i erozji benchmarku św. Macieja o −18,4 do −33,3 pp.
2. **Hipoteza H2 uzyskała częściowe, niejednorodne poparcie:** przesunięcie juliańskie +10 dni poprawiło średnią trafność 19 przysłów o +0,95 pp (w latach 1960–1992 o +1,05 pp, w 1993–2025 o +0,72 pp), jednak silne korzyści dla pojedynczych reguł (np. `287`, `065`, `650`, `215`) współwystępują ze spadkami dla reguł powiązanych z przesileniem zimowym (`320`, `187`).
3. **Hipoteza H3 potwierdziła się dla reguł krótkoterminowych:** adwekcyjne przysłowia wiatrowe (`345`, `347`, `344`) utrzymały istotność `FDR < 0,05` we wszystkich sześciu miastach i znikomy dryf w latach 1960–2025 (Δ = +0,36 pp, +0,08 pp/dek.) dzięki stacjonarności rozkładu sektorów róży wiatrów (< 1,0 pp). Sezonowe prognozy z kierunku wiatru nie wykazały istotnej mocy prognostycznej.
4. **Efekt *global brightening* wyjaśnia wzrost przysłów radiacyjnych:** wzrost o +13,62 pp względem normy 1961–1990 (przy jedynie 5,3% FDR < 0,05) jest bezpośrednią konsekwencją wzrostu promieniowania krótkofalowego (+7,6% rocznie, +9,2% w IV–VIII) i spadku zachmurzenia po 1990 r., maskując w agregacie ogólnokrajowym realny spadek reguł zimowych.
5. Spośród 501 operacyjnych przysłów jedynie 61 (12,2%) osiągnęło istotność `FDR < 0,05` w co najmniej 4/6 miast, natomiast 399 (79,6%) nie wykazało sygnału w żadnym mieście; rzeczywisty rdzeń użytkowy polskiej paremiologii meteorologicznej tworzą krótkoterminowe reguły adwekcyjno-chmurowe oraz bezwładność termiczna przełomu zimy i wiosny.
6. **Współczesne reguły i przesunięcie kalendarza (1993–2025):** systematyczny skan 47 011 hipotez wyłonił 959 krótkoterminowych reguł synoptycznych (na czele z wiosenną zawieruchą → przymrozkiem +53,3 pp oraz zimowym wiatrem NE → chłodem +37,7 pp) i 51 reguł dat przełomowych — wskazując „nowego św. Macieja” 12 lutego (Lift +34,7 pp, 6/6 miast), przyspieszenie wiosny o −16,5 dnia i ostatniego przymrozku o −10,0 dni (majowi Zimni Ogrodnicy: 0,1% ryzyka) oraz całkowity brak istotnych reguł miesięczno-sezonowych (`0` w rodzinie B).

---

## 5. Bibliografia

1. Bartoszek, K., Matuszko, D., & Węglarczyk, S. (2021). Trends in sunshine duration in Poland (1971–2018). *International Journal of Climatology*, 41(1), 73–91. https://doi.org/10.1002/joc.6609
2. Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B (Methodological)*, 57(1), 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x
3. Bissolli, P., & Schönwiese, C.-D. (1991). Kalendergebundene Witterungserscheinungen in neuem Licht. *Naturwissenschaftliche Rundschau*, 44(5), 169–175.
4. Brzozowski, F. K. (1896). *Przysłowia polskie*. Kraków: Drukarnia Aleksandra Słomskiego.
5. Fisher, R. A. (1922). On the interpretation of χ² from contingency tables, and the calculation of *P*. *Journal of the Royal Statistical Society*, 85(1), 87–94. https://doi.org/10.1111/j.2397-2335.1922.tb00768.x
6. Flohn, H., & Hess, P. (1949). Großwetter-Singularitäten im jährlichen Witterungsverlauf Mitteleuropas. *Meteorologische Rundschau*, 2, 258–263.
7. Godfrey, C. M., Wilks, D. S., & Schultz, D. M. (2002). Is the January Thaw a statistical phantom? *Bulletin of the American Meteorological Society*, 83(1), 53–62. https://doi.org/10.1175/1520-0477(2002)083<0053:ITJTAS>2.3.CO;2
8. Hersbach, H., Bell, B., Berrisford, P., Hirahara, S., Horányi, A., Muñoz-Sabater, J., Nicolas, J., Peubey, C., Radu, R., Schepers, D., Simmons, A., Soci, C., Abdalla, S., Abellan, X., Balsamo, G., Bechtold, P., Biavati, G., Bidlot, J., Bonavita, M., ... Thépaut, J.-N. (2020). The ERA5 global reanalysis. *Quarterly Journal of the Royal Meteorological Society*, 146(730), 1999–2049. https://doi.org/10.1002/qj.3803
9. Inwards, R. (1893/2014). *Weather Lore: A Collection of Proverbs, Sayings, and Rules Concerning the Weather*. Cambridge: Cambridge University Press (reprint wyd. z 1893 r.). https://doi.org/10.1017/CBO9781139923552
10. Kolberg, O. (1885). *Lud. Jego zwyczaje, sposób życia, mowa, podania, przysłowia, obrzędy, gusła, zabawy, pieśni, muzyka i tańce. Seria XVIII: Kieleckie, cz. I*. Kraków: Drukarnia Uniwersytetu Jagiellońskiego (Biblioteka Narodowa / Polona: https://polona.pl/preview/1d2e0d59-0ab6-4671-8674-b413dd929b4d).
11. Lamb, H. H. (1950). Types and spells of weather around the year in the British Isles: Annual trends, seasonal structure of the year, singularities. *Quarterly Journal of the Royal Meteorological Society*, 76(330), 393–438. https://doi.org/10.1002/qj.49707633005
12. Matczak, P., Graczyk, D., Choryński, A., Pińskwar, I., & Takacs, V. (2020). Temperature forecast accuracies of Polish proverbs. *Weather, Climate, and Society*, 12(3), 405–419. https://doi.org/10.1175/WCAS-D-19-0086.1
13. Matuszko, D., Bartoszek, K., & Soroka, J. (2022). Relationships between sunshine duration and air temperature in Poland. *Geographia Polonica*, 95(3), 275–290. https://doi.org/10.7163/GPol.0236
14. Orlove, B. S., Chiang, J. C. H., & Cane, M. A. (2000). Forecasting Andean rainfall and crop yield from the influence of El Niño on Pleiades visibility. *Nature*, 403, 68–71. https://doi.org/10.1038/47456
15. Radeny, M., Desalegn, A., Mubiru, D., Kyazze, F., Mahoo, H., Recha, J., Kimeli, P., & Solomon, D. (2019). Indigenous knowledge for seasonal weather and climate forecasting across East Africa. *Climatic Change*, 156(4), 509–526. https://doi.org/10.1007/s10584-019-02476-9
16. Ross, A. J., Grow, R. C., Hayhurst, L. D., MacLeod, H. A., McKee, G. I., Stratton, K. W., Wegher, M. E., & Rennie, M. D. (2021). Broadscale assessment of groundhog (*Marmota monax*) predictions of spring onset no better than chance. *Weather, Climate, and Society*, 13(3), 503–510. https://doi.org/10.1175/WCAS-D-20-0171.1
17. Škvareninová, J., Lukasová, V., Borsányi, P., Kvas, A., Vido, J., Štefková, J., & Škvarenina, J. (2022). The effect of climate change on spring frosts and flowering of *Crataegus laevigata* – The indicator of the validity of the weather lore about "The Ice Saints". *Ecological Indicators*, 145, 109688. https://doi.org/10.1016/j.ecolind.2022.109688
18. Wild, M. (2009). Global dimming and brightening: A review. *Journal of Geophysical Research: Atmospheres*, 114, D00D16. https://doi.org/10.1029/2008JD011470
19. Wild, M., Gilgen, H., Roesch, A., Ohmura, A., Long, C. N., Dutton, E. G., Forgan, B., Kallis, A., Russak, V., & Tsvetkov, A. (2005). From dimming to brightening: Decadal changes in solar radiation at Earth's surface. *Science*, 308(5723), 847–850. https://doi.org/10.1126/science.1103215
20. World Meteorological Organization. (2017). *WMO Guidelines on the Calculation of Climate Normals* (WMO-No. 1203). Geneva: WMO.
21. Zippenfenig, P. (2023). *Open-Meteo.com Weather API* [Software]. Zenodo. https://doi.org/10.5281/zenodo.7970649

---

## 6. Ryciny publikacyjne i podpisy (Ryc. 1–4)

Wszystkie cztery ryciny (PNG 300 DPI oraz wektorowy PDF z osadzonymi czcionkami TrueType) znajdują się w katalogu `../figures/` (szczegóły w `../figures/README_figury.md`).

- **Rycina 1** (`../figures/fig1_rolling_20y_dewaluacja.{png,pdf}`). Dynamika sprawdzalności polskich przysłów pogodowych w 20-letnich oknach kroczących (1960–2025, krok 1 rok, 47 okien od 1960–1979 do 2006–2025). Półprzezroczyste pasy odpowiadają ±1 SE średniej po parach (przysłowie × miasto) w danym oknie. Porównano ogół reguł (41,0% → 43,9%, Δ = +2,92 pp; n = 2 563–2 617), reguły termiczne (46,7% → 43,7%, Δ = −3,02 pp; n = 616–671), reguły kierunku wiatru (34,9% → 38,3%, Δ = +3,36 pp; n = 94–101) oraz reguły radiacyjne z uwzględnieniem flag `pogodnie`/`pochmurno` (35,2% → 50,8%, Δ = +15,60 pp; n = 400–408). Pionowa linia przerywana wyznacza okno 1993–2012 (początek okien w całości w Okresie II).

- **Rycina 2** (`../figures/fig2_regional_6_cities.{png,pdf}`). Porównanie regionalne sześciu miast Polski (1960–2025). (A) Kalibracja reguły św. Macieja (24 II) między Okresem I (1960–1992) a Okresem II (1993–2025), wynik łączny (czarne romby), lokalny *baseline* (kreski) i benchmark Matczaka i in. (2020) (~83%, linia zielona; Suwałki 83,3%, N = 42); spadek w każdym z 6 miast (−18,4 do −33,3 pp). (B) Średni Lift ponad *baseline* (pp, ±1 SE) dla reguł kalendarzowych z N ≥ 10 lat (n = 408–415/miasto). (C) Średnia zmiana skuteczności Δ (1993–2025 minus 1960–1992, pp ±1 SE) dla wszystkich reguł kalendarzowych (słupki: +1,60 do +3,58 pp) zestawiona ze zmianą wyłącznie w grupie termicznej (pomarańczowe kwadraty: spadek w każdym mieście, najsilniej we Wrocławiu −2,8 pp).

- **Rycina 3** (`../figures/fig3_fdr_spatial_consistency.{png,pdf}`). Istotność statystyczna po korekcie Benjamini–Hochberga (FDR, q < 0,05) dla wszystkich 3 006 par (408 istotnych, 13,6%). (A) Liczba miast z q < 0,05 na jedno przysłowie (0/6 do 6/6; 399 reguł w 0/6) ze wstawką powiększającą przedział 1/6–6/6 (n = 102; 42 reguły w 6/6). (B) Top 15 reguł ogólnopolskich (6/6 miast FDR < 0,05) uszeregowanych wg średniego Lift (pp), z kolorowaniem wg trybu reguły (w nawiasach skuteczność i *baseline*). (C) Odpowiadająca zmiana skuteczności Δ (1993–2025 minus 1960–1992, pp) dla tych samych 15 reguł.

- **Rycina 4** (`../figures/fig4_julian_vs_gregorian.{png,pdf}`). Efekt przesunięcia daty o +10 dni (kalendarz juliański względem gregoriańskiego) dla 19 przysłów z flagą `kalendarz_julianski = True` (średnia z 6 miast). Słupki pokazują różnicę `Jul. (+10 dni) − Greg.` (pp) w Okresie I (1960–1992, panel A; średnia +1,05 pp) i całym okresie 1960–2025 (panel B; średnia +0,95 pp); w nawiasach podano `Greg.% → Jul.%`. Wyróżniono przypadki referencyjne: św. Marcina (`287`), św. Grzegorza (`065`), św. Bartłomieja (`215`) i św. Klemensa (`304`) zyskujące na przesunięciu oraz św. Barbarę (`320`), dla której przesunięcie pogarsza trafność (−15,3 i −13,9 pp).
