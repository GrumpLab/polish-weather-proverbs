# Załącznik metodologiczny: Tabela operacjonalizacji archaizmów meteorologicznych (`METEO_ONTOLOGY`)

Poniższa tabela dokumentuje formalne przełożenie tradycyjnych pojęć i archaizmów z polskich przysłów pogodowych na jednoznaczne, odtwarzalne flagi logiczne (`True`/`False`) obliczane na dziennych szeregach meteorologicznych Open-Meteo Archive API (reanaliza ERA5, 1960–2025) oraz lokalnych percentylach okresu referencyjnego WMO **1961–1990** (wyznaczonych per miasto i dzień roku DOY w kołowym oknie ±3 dni).

| Klucz ontologii | Pojęcie meteorologiczne | Przykładowe archaizmy / frazy w przysłowiach | Typ operatora | Definicja formalna (Open-Meteo / WMO 1961–1990) | Zmienne wejściowe |
|---|---|---|---|---|---|
| `pogoda_w_kratke` | Pogoda w kratkę / marcowa zmienność | w garncu, w kratkę, na przemian, przeplatana, zmienna aura | `variability` | `rolling_7d_std(temperature_2m_mean) > P75_doy OR (temperature_2m_max - temperature_2m_min) > P75_doy` | temperature_2m_mean, temperature_2m_max, temperature_2m_min, normy WMO DOY (P75) |
| `szadz` | Szadź / okiść / szron mroźny | szadź, okiść, sadź, oszronione drzewa | `absolute` | `(temperature_2m_mean < 0) AND (temperature_2m_mean > -10) AND (relative_humidity_2m_mean > 85) AND (wind_speed_10m_max < 15)` | temperature_2m_mean, relative_humidity_2m_mean, wind_speed_10m_max |
| `plucha_szaruga` | Plucha / szaruga / słota | plucha, szaruga, słota, chlapa, niepogoda wielodniowa | `absolute` | `rolling_3d_min(rain_sum > 1.0) == True AND (shortwave_radiation_sum < P25_doy)` | rain_sum, shortwave_radiation_sum, normy WMO DOY (P25) |
| `wichura` | Wichura / nawałnica wiatrowa | wichura, wicher, zawierucha wietrzna, huragan | `absolute` | `(wind_gusts_10m_max >= 60) OR (wind_speed_10m_max > P95_all)` | wind_gusts_10m_max, wind_speed_10m_max, P95_all (1961–1990) |
| `zawierucha` | Zawierucha / zamieć śnieżna | zawierucha, zamieć, zawieja, zadymka | `absolute` | `(wind_gusts_10m_max >= 50) AND (snowfall_sum > 0)` | wind_gusts_10m_max, snowfall_sum |
| `przymrozek` | Przymrozek (radiacyjny / wiosenny / jesienny) | przymrozek, zimni ogrodnicy, zimna Zośka, nocny chłód | `absolute` | `(temperature_2m_min <= 0) AND (temperature_2m_max > 0)` | temperature_2m_min, temperature_2m_max |
| `tegi_mroz` | Tęgi mróz / trzaskający mróz | tęgi mróz, ostry mróz, silny mróz, siarczysty mróz, kożuch/sanie | `absolute` | `(temperature_2m_min < -10)` | temperature_2m_min |
| `posucha` | Posucha / susza wegetacyjna | posucha, susza, spieka, brak deszczu w polu (sezon IV–IX) | `absolute` | `rolling_14d_sum(precipitation_sum) < 2.0 (w sezonie IV-IX)` | precipitation_sum (suma krocząca 14-dniowa), miesiąc (IV–IX) |
| `pogodnie` | Pogodnie / słonecznie / jasno | pogodnie, słonecznie, jasny dzień, słońce świeci | `quantile_wmo` | `(shortwave_radiation_sum > P75_doy)` | shortwave_radiation_sum, normy WMO DOY (P75) |
| `pochmurno` | Pochmurno / mglisto / bezsłonecznie | pochmurno, chmurno, bez słońca, zasnute niebo | `quantile_wmo` | `(shortwave_radiation_sum < P25_doy)` | shortwave_radiation_sum, normy WMO DOY (P25) |

## Dodatkowe reguły operacjonalizacji w silniku

1. **Róża wiatrów (8 sektorów):** azymut `wind_direction_10m_dominant` (0–360°) mapowany jest na sektory `N, NE, E, SE, S, SW, W, NW` o szerokości 45° każdy (sektor `N`: `≥ 337.5°` lub `< 22.5°`). Dla operatorów kierunkowych domyślnie dopuszczana jest tolerancja ±1 sąsiedniego sektora (np. wiatr ze wschodu `E` obejmuje `NE, E, SE`).
2. **Progi relatywne (kwantylowe WMO 1961–1990):** określenia relatywne (*ciepły miesiąc*, *chłodny marzec*, *mokre lato*, *sucha jesień*) oceniane są względem lokalnych percentyli okresu referencyjnego WMO 1961–1990 (`P10, P25, P50, P75, P90`), co zapewnia pełną porównywalność między regionami Polski (np. Suwałki vs Wrocław).
3. **Elastyczne okno kalendarzowe (±3 dni):** dla przysłów przypisanych do pojedynczej daty imieninowej (np. św. Macieja 24.02, św. Gertrudy/Patryka 17.03, św. Jana 24.06) silnik wspiera elastyczne okno ±3 dni wokół daty referencyjnej (oraz wariant kalibracyjny dla dokładnej daty i przesunięcia juliańskiego +10 dni).
4. **Korekta wielokrotnego testowania:** istotność statystyczna każdej pary (przysłowie × miasto) oceniana jest jednostronnym dokładnym testem Fishera (lub testem dwumianowym dla reguł zgodności/bezwarunkowych), a następnie korygowana procedurą **Benjamini-Hochberga (FDR)**.
