# Kalibracja i wyniki analizy statystycznej polskich przysłów pogodowych (1960–2025)

## 1. Podsumowanie eksperymentu i statystyka bazy

- **Baza źródłowa (`data/przyslowia.json`):** `688` przysłów ogółem.
- **Zakwalifikowane (operacyjne):** **`501`** (`72.8%`).
- **Odrzucone / nieoperacyjne:** **`187`** (`27.2%`) — przysłowia o charakterze wyłącznie rolniczo-plonowym, fenologicznym lub metaforycznym bez mierzalnego wskaźnika meteorologicznego (`weryfikowalne_statystycznie = false`).
- **Liczba testowanych par (przysłowie × miasto):** `3,006` (`501` reguł × 6 miast: Suwałki, Warszawa, Gdańsk, Wrocław, Kraków, Lublin).
- **Istotność statystyczna:** `562` par z `p < 0,05` (`18.7%`), z czego **`408`** par przetrwało rygorystyczną korektę wielokrotnego testowania **Benjamini-Hochberga (FDR < 0,05)** (`13.6%`).
- **Rozkład operatorów warunku:** {'quantile_wmo': 224, 'absolute': 254, 'variability': 6, 'directional': 17} | **prognozy:** {'quantile_wmo': 276, 'absolute': 219, 'variability': 6}.
- **Załącznik metodologiczny:** definicje 10 archaizmów meteorologicznych (`METEO_ONTOLOGY`) zapisano w `tabela_operacjonalizacji.md`.

## 2. Kalibracja na benchmarku prof. P. Matczaka (UAM/PAN, 2020)

### 2.1. Św. Maciej (24.02) — benchmark ~83% (północny wschód / Suwałki)

Warunek: `T_mean(24.02) ≤ 0°C` („lodu nie stopi”) → Prognoza: `mean(T_mean)` w kolejnych 21 dniach `< 0°C` („chuchali w zimne ręce”).

| Miasto | Region | N_warunek | N_sukces | Skuteczność | Baseline | Lift | 1960–1992 | 1993–2025 | Δ (Dewaluacja) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Gdańsk** | wybrzeże | 32 | 20 | **62.5%** | 37.9% | +24.6 pp | 75.0% | 41.7% | -33.3 pp |
| **Kraków** | południe | 28 | 19 | **67.9%** | 37.9% | +30.0 pp | 80.0% | 53.8% | -26.2 pp |
| **Lublin** | wschód | 32 | 20 | **62.5%** | 40.9% | +21.6 pp | 73.7% | 46.2% | -27.5 pp |
| **Suwałki** | północny wschód | 42 | 35 | **83.3%** | 60.6% | +22.7 pp | 91.7% | 72.2% | -19.4 pp |
| **Warszawa** | centrum | 31 | 19 | **61.3%** | 39.4% | +21.9 pp | 68.4% | 50.0% | -18.4 pp |
| **Wrocław** | południowy zachód | 27 | 12 | **44.4%** | 21.2% | +23.2 pp | 53.3% | 33.3% | -20.0 pp |

### 2.2. Św. Zbigniew i Patryk / św. Gertruda (17.03) — benchmark ~66%

| Miasto | Region | Skuteczność (+7 dni) | Skuteczność (+14 dni) | Baseline (7 dni przed 17.03) | 1960–1992 (+7d) | 1993–2025 (+7d) |
|---|---|---:|---:|---:|---:|---:|
| **Gdańsk** | wybrzeże | **75.8%** | 86.4% | 69.7% | 66.7% | 84.8% |
| **Kraków** | południe | **80.3%** | 92.4% | 74.2% | 78.8% | 81.8% |
| **Lublin** | wschód | **78.8%** | 84.8% | 65.2% | 75.8% | 81.8% |
| **Suwałki** | północny wschód | **65.2%** | 72.7% | 53.0% | 63.6% | 66.7% |
| **Warszawa** | centrum | **78.8%** | 92.4% | 71.2% | 72.7% | 84.8% |
| **Wrocław** | południowy zachód | **86.4%** | 97.0% | 77.3% | 81.8% | 90.9% |

## 3. Walidacja przestrzenna: porównanie 6 regionów Polski

Tabela uszeregowana od miasta o **najsilniejszej dewaluacji** (największy spadek skuteczności Δ% między Okresem I `1960–1992` a Okresem II `1993–2025`) do miasta, w którym stare przysłowia przetrwały najlepiej (dla reguł kalendarzowych `N ≥ 10` lat):

| Miasto | Region | N przysłów | Śr. skuteczność | Śr. Baseline | Śr. Lift | Istotne (p<0,05) | Istotne (FDR<0,05) | 1960–1992 | 1993–2025 | Δ Dewaluacja | Trend 20-letni |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Wrocław** | południowy zachód | 410 | 40.48% | 36.85% | **+3.63 pp** | 17.1% | 12.9% | 39.42% | 41.02% | **+1.60 pp** | +0.46 pp/dek. |
| **Suwałki** | północny wschód | 410 | 42.41% | 39.33% | **+3.08 pp** | 18.5% | 12.9% | 41.01% | 43.58% | **+2.57 pp** | +0.58 pp/dek. |
| **Warszawa** | centrum | 415 | 42.23% | 38.65% | **+3.58 pp** | 19.3% | 13.0% | 40.71% | 43.50% | **+2.79 pp** | +0.90 pp/dek. |
| **Gdańsk** | wybrzeże | 415 | 41.33% | 37.61% | **+3.72 pp** | 18.8% | 12.8% | 39.75% | 42.75% | **+3.00 pp** | +0.73 pp/dek. |
| **Kraków** | południe | 408 | 41.72% | 38.27% | **+3.45 pp** | 18.6% | 12.7% | 39.73% | 43.27% | **+3.54 pp** | +0.89 pp/dek. |
| **Lublin** | wschód | 415 | 42.29% | 38.95% | **+3.34 pp** | 18.8% | 12.8% | 40.25% | 43.84% | **+3.58 pp** | +1.03 pp/dek. |

> **Wniosek przestrzenny:** Najsilniejszą dewaluację sprawdzalności odnotowano w mieście **Wrocław** (południowy zachód, Δ = `+1.60` pp), natomiast najwyższy średni zysk informacyjny ponad losowość (Lift) zachował się w mieście **Gdańsk** (wybrzeże, Lift = `+3.72` pp).

## 4. Reguły kierunku wiatru (róża wiatrów) a odporność na zmiany klimatu

Porównanie średniej skuteczności, zysku ponad losowość (Lift) oraz dewaluacji klimatycznej (Δ% między `1960–1992` a `1993–2025` oraz trendu w 20-letnich oknach kroczących) dla trzech głównych grup fizycznych:

| Grupa reguł | Liczba par (N≥10) | Śr. skuteczność | Śr. Baseline | Śr. Lift | Istotne (FDR<0,05) | 1960–1992 | 1993–2025 | Δ Dewaluacja | Trend 20-letni |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Kierunek wiatru (`directional`)** | 99 | 36.45% | 35.22% | **+1.23 pp** | 19.2% | 35.12% | 38.22% | **+3.10 pp** | +0.73 pp/dek. |
| **Termiczne (`temperatura/mroz/przymrozek/odwilz`)** | 665 | 43.82% | 38.99% | **+4.83 pp** | 24.4% | 44.35% | 43.45% | **-0.91 pp** | -0.15 pp/dek. |
| **Opadowe i śnieżne (`opady/pokrywa`)** | 607 | 32.66% | 31.95% | **+0.71 pp** | 3.3% | 32.24% | 32.86% | **+0.63 pp** | +0.01 pp/dek. |
| **Radiacyjne (`shortwave_radiation_sum` / słońce)** | 396 | 42.58% | 40.28% | **+2.30 pp** | 5.3% | 34.84% | 48.46% | **+13.62 pp** | +3.97 pp/dek. |

### Szczegółowe wyniki reguł kierunkowych wiatru (średnia dla 6 miast)

| ID | Przysłowie | Jedn. N | Śr. N | Skuteczność | Baseline | Lift | 1960–1992 | 1993–2025 | Δ Dewaluacja | Miasta FDR<0,05 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `334` | Gdy w noc sylwestrową mróz i wiatr ze wschodu, w styczniu nie zabraknie śniegu i chłodu. | lata | 17 | **86.2%** | 70.0% | **+16.2 pp** | 86.3% | 85.9% | -0.4 pp | 0/6 |
| `345` | Wiatr wschodni przynosi pogodę i suszę. | dni | 6712 | **51.5%** | 44.2% | **+7.3 pp** | 50.3% | 52.6% | +2.3 pp | 6/6 |
| `239` | Kiedy na świętego Mateusza wiatr z południa wieje, łagodną zimę daje. | lata | 35 | **61.9%** | 55.9% | **+6.0 pp** | 48.8% | 77.4% | +28.6 pp | 1/6 |
| `347` | Wiatr południowy ciepło i deszcz zapowiada. | dni | 9480 | **53.3%** | 49.9% | **+3.4 pp** | 52.8% | 53.9% | +1.1 pp | 6/6 |
| `344` | Wiatr zachodni deszcz przynosi. | dni | 12804 | **33.3%** | 30.7% | **+2.6 pp** | 34.2% | 32.4% | -1.8 pp | 6/6 |
| `561` | Gdy w sierpniu z północy dmucha, następuje zwykle posucha. | lata | 16 | **8.4%** | 7.1% | **+1.4 pp** | 9.4% | 7.5% | -1.9 pp | 0/6 |
| `625` | Jeśli na Marcina wiatr z południa wieje, lekkiej zimy daje nadzieję. | lata | 48 | **56.9%** | 55.9% | **+1.0 pp** | 43.7% | 72.0% | +28.3 pp | 0/6 |
| `193` | Gdy na świętego Ignacego wiatr od wschodu wieje, suchy sierpień zajaśnieje. | lata | 22 | **0.0%** | 0.0% | **+0.0 pp** | 0.0% | 0.0% | +0.0 pp | 0/6 |
| `260` | Gdy na świętego Franciszka wiatr z północy wieje, wkrótce zima nadejdzie. | lata | 13 | **0.0%** | 0.0% | **+0.0 pp** | 0.0% | 0.0% | +0.0 pp | 0/6 |
| `506` | Póki w maju wiatr z północy, ma się u nas zimno w nocy. | lata | 32 | **0.0%** | 0.0% | **+0.0 pp** | 0.0% | 0.0% | +0.0 pp | 0/6 |
| `432` | Chmury w lutym ku północy, to są ciepła prorocy. | lata | 63 | **71.0%** | 71.2% | **-0.2 pp** | 70.1% | 72.0% | +1.8 pp | 0/6 |
| `243` | Gdy na świętego Michała wiatr od wschodu wieje, to zima będzie ostra i mroźna. | lata | 23 | **6.8%** | 7.9% | **-1.1 pp** | 14.0% | 0.0% | -14.0 pp | 0/6 |
| `346` | Wiatr północny chłód i pogodę sprowadza. | dni | 6682 | **46.4%** | 49.1% | **-2.7 pp** | 46.5% | 46.3% | -0.2 pp | 0/6 |
| `600` | Gdy w Michała wiatr od wschodu lub północy, w zimie mrozy wielkiej mocy. | lata | 41 | **4.6%** | 7.9% | **-3.4 pp** | 8.1% | 0.0% | -8.1 pp | 0/6 |
| `235` | Gdy na Podwyższenie Krzyża wiatr od północy wieje, to zima wcześnie zawieje. | lata | 16 | **12.9%** | 16.9% | **-4.0 pp** | 18.1% | 9.2% | -8.9 pp | 0/6 |
| `220` | Kiedy w sierpniu z północy wiatr wieje, to zwykle pogodę niesie. | lata | 16 | **61.7%** | 65.7% | **-4.0 pp** | 60.3% | 65.8% | +5.5 pp | 0/6 |
| `519` | Gdy wiatr w maju z południa wieje, wkrótce deszcz poleje. | lata | 14 | **68.4%** | 72.7% | **-4.4 pp** | 53.6% | 80.6% | +27.1 pp | 0/6 |

## 5. Dynamika skuteczności w 20-letnich oknach kroczących (1960–2025)

| Okno 20-letnie | Wszystkie reguły (%) | Reguły termiczne (%) | Reguły kierunku wiatru (%) |
|---|---:|---:|---:|
| 1960–1979 | 41.02% | 46.69% | 34.90% |
| 1965–1984 | 39.71% | 45.85% | 35.50% |
| 1970–1989 | 39.08% | 43.49% | 36.32% |
| 1975–1994 | 39.23% | 43.06% | 34.82% |
| 1980–1999 | 39.73% | 43.32% | 38.01% |
| 1985–2004 | 39.81% | 43.06% | 38.72% |
| 1990–2009 | 40.43% | 42.89% | 37.37% |
| 1995–2014 | 41.60% | 43.43% | 39.03% |
| 2000–2019 | 42.58% | 43.08% | 36.65% |
| 2006–2025 | 43.94% | 43.67% | 38.27% |

## 6. Top 15 najbardziej sprawdzalnych przysłów w Polsce (wg Lift ponad Baseline)

| # | ID | Przysłowie | Tryb | Śr. N | Skuteczność | Baseline | Lift | Miasta FDR<0,05 | Δ Dewaluacja |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `219` | Na świętego Augustyna odchodzą już upały, a chłody się zaczynają. | kalendarzowa_bezwarunkowa | 66.0 | **68.9%** | 0.0% | **+68.9 pp** | 6/6 | +3.5 pp |
| 2 | `058` | A po lutym marzec spieszy, koniec zimy wszystkich cieszy. | kalendarzowa_bezwarunkowa | 66.0 | **100.0%** | 37.1% | **+62.9 pp** | 6/6 | +0.0 pp |
| 3 | `205` | Na Przemienienie Pańskie woda już chłodna i noc coraz zimniejsza. | kalendarzowa_bezwarunkowa | 66.0 | **62.1%** | 0.0% | **+62.1 pp** | 6/6 | -5.0 pp |
| 4 | `190` | Od świętej Anki zimne wieczory i ranki. | kalendarzowa_bezwarunkowa | 66.0 | **56.8%** | 0.0% | **+56.8 pp** | 6/6 | +6.6 pp |
| 5 | `442` | Scholastyka – mróz utyka, zanim Walenty nam zaświeci, obaczymy, mróz kark skręci. | warunkowa | 29.2 | **89.0%** | 43.9% | **+45.1 pp** | 6/6 | +2.8 pp |
| 6 | `441` | Na św. Jacenty łamią się pod lodem pręty. | warunkowa | 29.2 | **81.0%** | 39.6% | **+41.4 pp** | 6/6 | +0.1 pp |
| 7 | `655` | Gdy w grudniu śnieg pada, drugi rok taki sam zapowiada. | warunkowa | 39.3 | **100.0%** | 59.6% | **+40.4 pp** | 6/6 | +0.0 pp |
| 8 | `445` | W świętego Konrada zima nie rada. | warunkowa | 25.8 | **84.7%** | 46.2% | **+38.5 pp** | 6/6 | +15.6 pp |
| 9 | `485` | Na św. Franciszka nieraz dobrze grzmi i łyska. | warunkowa | 10.8 | **55.6%** | 17.2% | **+38.5 pp** | 5/6 | -17.4 pp |
| 10 | `135` | Przed Pankracym nie ma lata, po Bonifacym mróz odlata. | kalendarzowa_bezwarunkowa | 66.0 | **98.5%** | 60.6% | **+37.9 pp** | 6/6 | +3.0 pp |
| 11 | `067` | Na świętego Kazimierza zima do morza zmierza. | kalendarzowa_bezwarunkowa | 66.0 | **74.7%** | 42.4% | **+32.3 pp** | 6/6 | +19.2 pp |
| 12 | `065` | Na świętego Grzegorza idzie zima do morza. | kalendarzowa_bezwarunkowa | 66.0 | **87.1%** | 56.3% | **+30.8 pp** | 6/6 | +9.6 pp |
| 13 | `671` | W noc Sylwestrową łagodnie, będzie kilka dni pogodnie. | warunkowa | 12.7 | **66.5%** | 37.2% | **+29.3 pp** | 1/6 | -14.9 pp |
| 14 | `657` | Pogoda na Wigilię Narodzenia, do Nowego Roku się nie zmienia. | korelacja_zgodnosci | 66.0 | **79.3%** | 50.0% | **+29.3 pp** | 6/6 | -1.0 pp |
| 15 | `330` | Na świętego Szczepana bywa czasem zima przełamana. | warunkowa | 35.5 | **76.9%** | 48.5% | **+28.4 pp** | 6/6 | +16.0 pp |

## 7. Top 10 najpopularniejszych mitów (skuteczność poniżej losowości / Baseline)

| # | ID | Przysłowie | Tryb | Śr. N | Skuteczność | Baseline | Lift | Δ Dewaluacja |
|---:|---|---|---|---:|---:|---:|---:|---:|
| 1 | `056` | Na święty Maciej lody łamie, a jak nie ma co łamać, to je sam zrobi. | korelacja_odwrotna | 66.0 | **18.4%** | 48.5% | **-30.1 pp** | -1.5 pp |
| 2 | `055` | Święty Maciej zimę traci, albo ją bogaci. | korelacja_odwrotna | 66.0 | **19.2%** | 48.6% | **-29.4 pp** | -3.0 pp |
| 3 | `453` | Przed Maciejem jak połamie lody, po Macieju szukaj pod lodem wody. | warunkowa | 26.5 | **15.8%** | 40.9% | **-25.1 pp** | -23.2 pp |
| 4 | `444` | Gdy na św. Walenty mróz, chowaj sanie, szykuj wóz. | warunkowa | 39.8 | **18.5%** | 40.7% | **-22.1 pp** | +11.9 pp |
| 5 | `047` | Gdy na Gromniczną z dachu ciecze, zima się jeszcze długo wlecze. | warunkowa | 25.8 | **16.5%** | 38.1% | **-21.6 pp** | -7.8 pp |
| 6 | `321` | Święta Barbara mrozi, a święty Mikołaj lód wozi. | warunkowa | 40.2 | **24.5%** | 43.9% | **-19.4 pp** | -21.0 pp |
| 7 | `304` | Święty Klemens zimę niesie. | warunkowa | 35.0 | **11.6%** | 30.3% | **-18.7 pp** | -3.3 pp |
| 8 | `631` | Od świętej Salomei zima jest w nadziei. | warunkowa | 38.5 | **4.0%** | 22.0% | **-17.9 pp** | +4.2 pp |
| 9 | `437` | Po świętej Dorocie wyschną chusty na płocie, a jak nie wyschną, to człeka mrozy do chałupy wepchną. | warunkowa | 27.7 | **0.9%** | 17.9% | **-17.0 pp** | -2.0 pp |
| 10 | `310` | Grudzień najgorszy zaś, bo największych mrozów czas. | warunkowa | 37.8 | **0.0%** | 16.2% | **-16.2 pp** | +0.0 pp |

## 8. Wpływ zmian klimatu: przysłowia z największą dewaluacją (1960–1992 vs 1993–2025)

### 8.1. Największy spadek skuteczności

| # | ID | Przysłowie | 1960–1992 | 1993–2025 | Δ Dewaluacja | Trend 20-letni |
|---:|---|---|---:|---:|---:|---:|
| 1 | `111` | Na świętego Witalisa często jeszcze mróz naciska. | 57.1% | 14.3% | **-42.9 pp** | -13.3 pp/dek. |
| 2 | `533` | Jak się Janek rozczuli, a Magdalena go nie utuli, to będzie płakał do świętej Urszuli. | 57.4% | 16.5% | **-40.8 pp** | -12.6 pp/dek. |
| 3 | `245` | Gdy noc jasna na Michała, to nastąpi zima trwała. | 77.6% | 37.6% | **-40.1 pp** | -11.3 pp/dek. |
| 4 | `280` | Czasem w listopad nie palisz i rąbala precz oddalisz, ale w grudniu musisz durniu. | 65.8% | 28.7% | **-37.1 pp** | -10.7 pp/dek. |
| 5 | `425` | Kiedy Gromniczna zimę traci, to święty Maciej ją wzbogaci. | 56.3% | 20.0% | **-36.3 pp** | -14.1 pp/dek. |
| 6 | `203` | Gdy na świętego Dominika skwar dopieka, to zima mroźna i długa nas czeka. | 83.0% | 53.0% | **-30.0 pp** | -6.6 pp/dek. |
| 7 | `052` | Gdy na święty Walek deszcze, mrozy wrócą jeszcze. | 49.9% | 20.2% | **-29.8 pp** | -8.8 pp/dek. |
| 8 | `546` | Ciepły święty Jakub, zimne Boże Narodzenie. | 72.4% | 43.5% | **-28.8 pp** | -9.2 pp/dek. |
| 9 | `015` | Gdy w Trzech Króli mróz trzyma, będzie jeszcze długa zima. | 58.8% | 31.6% | **-27.1 pp** | -6.1 pp/dek. |
| 10 | `626` | Jeśli mglisto na Marcina, będzie lekka zima, Marcinowa zaś pogoda mrozów zimie doda. | 79.7% | 54.3% | **-25.4 pp** | -6.1 pp/dek. |
| 11 | `161` | Gdy na świętego Alojzego deszcz pada, to zima będzie ostra i biała. | 77.7% | 52.5% | **-25.1 pp** | -6.8 pp/dek. |
| 12 | `411` | Gdy na Małgorzaty mróz, jeszcze długo nie pojedzie wóz. | 88.6% | 63.9% | **-24.7 pp** | -4.9 pp/dek. |
| 13 | `642` | Jeżeli na świętego Andrzeja wiatr i mgła, to od Bożego Narodzenia będzie sroga zima. | 83.2% | 58.6% | **-24.5 pp** | -6.5 pp/dek. |
| 14 | `316` | Na Mikołaja wody, na Gody lody. | 68.0% | 43.5% | **-24.5 pp** | -6.2 pp/dek. |
| 15 | `413` | Fabian i Sebastian gdy mróz dadzą, srogą zimę przyprowadzą. | 88.1% | 63.9% | **-24.2 pp** | -4.6 pp/dek. |

### 8.2. Największy wzrost skuteczności

| # | ID | Przysłowie | 1960–1992 | 1993–2025 | Δ Zmiana | Trend 20-letni |
|---:|---|---|---:|---:|---:|---:|
| 1 | `103` | Gdy na świętego Justyna pogoda, to na całe lato uroda. | 11.1% | 89.1% | **+78.1 pp** | +25.0 pp/dek. |
| 2 | `405` | Gdy słońce przygrzewa na Jana Dobrego, spodziewać się można lata pogodnego. | 10.3% | 68.9% | **+58.6 pp** | +16.8 pp/dek. |
| 3 | `134` | Gdy na świętego Stanisława deszcz pada, ładne lato zapowiada. | 27.1% | 83.2% | **+56.1 pp** | +18.6 pp/dek. |
| 4 | `416` | Gdy na Wincentego i Nawrócenie Pawła pogoda świeci, spodziewajcie się dobrego lata, dzieci. | 28.8% | 83.6% | **+54.8 pp** | +19.9 pp/dek. |
| 5 | `160` | Gdy na świętego Wita słonko świeci, piękna pogoda na żniwa leci. | 30.1% | 77.5% | **+47.5 pp** | +14.9 pp/dek. |
| 6 | `139` | Na świętego Filipa Nereusza deszcz – pogodne żniwa wieszcz. | 33.9% | 78.0% | **+44.1 pp** | +13.2 pp/dek. |
| 7 | `162` | Gdy na świętego Alojzego słońce jasno świeci, ciepłe lato do nas leci. | 7.0% | 50.2% | **+43.3 pp** | +11.7 pp/dek. |
| 8 | `018` | Na świętego Antoniego mróz srogi – w lecie upały i żniwa bez trwogi. | 1.6% | 44.6% | **+42.9 pp** | +12.8 pp/dek. |
| 9 | `152` | Na świętego Norberta, gdy słońce grzeje, lato pogodne się śmieje. | 33.9% | 76.3% | **+42.4 pp** | +14.9 pp/dek. |
| 10 | `543` | Ze świętą Małgorzatą upał przybiera, kanikułę otwiera. | 54.5% | 96.0% | **+41.4 pp** | +14.7 pp/dek. |

## 9. Wariant kalendarza juliańskiego (+10 dni) — Okres I (1960–1992) vs Okres II (1993–2025)

Przetestowano **19** przysłów ze wskazaniem na kalendarz juliański w polu `uwagi`. Średnia skuteczność gregoriańska: `46.8%` vs juliańska (+10 dni): **`47.8%`** (różnica: `+0.95` pp; w samym Okresie I `1960–1992`: `+1.05` pp).

| ID | Przysłowie | Greg. (60–25) | Jul. +10d (60–25) | Δ Ogółem | Greg. (60–92) | Jul. (60–92) | Δ (60–92) |
|---|---|---:|---:|---:|---:|---:|---:|
| `287` | Święty Marcin na białym koniu jedzie. | 12.6% | **27.2%** | +14.7 pp | 24.5% | 31.1% | +6.6 pp |
| `065` | Na świętego Grzegorza idzie zima do morza. | 87.1% | **97.2%** | +10.1 pp | 82.3% | 98.0% | +15.7 pp |
| `650` | Po świętej Łucji pogoda na koniec grudnia śnieg poda. | 10.9% | **19.4%** | +8.6 pp | 12.6% | 21.0% | +8.5 pp |
| `215` | Jaki Bartłomiej, taka cała jesień. | 48.2% | **56.3%** | +8.1 pp | 41.4% | 52.0% | +10.6 pp |
| `055` | Święty Maciej zimę traci, albo ją bogaci. | 19.2% | **25.3%** | +6.1 pp | 20.7% | 20.7% | -0.0 pp |
| `304` | Święty Klemens zimę niesie. | 11.6% | **16.0%** | +4.4 pp | 13.3% | 22.8% | +9.5 pp |
| `099` | Na świętego Izydora często bywa chłodna pora. | 77.1% | **80.3%** | +3.2 pp | 72.0% | 72.5% | +0.5 pp |
| `271` | Na świętego Szymona i Judy spodziewaj się śniegu i grudy. | 0.8% | **2.3%** | +1.4 pp | 1.1% | 5.1% | +4.0 pp |
| `173` | Jak w dzień Matki Boskiej Jagodnej deszcz pada, to przez cały lipiec słota nie ustaje. | 27.8% | **28.2%** | +0.4 pp | 24.3% | 27.9% | +3.7 pp |
| `107` | Święty Jerzy z pola śnieg bierzy. | 98.7% | **99.0%** | +0.3 pp | 97.2% | 99.0% | +1.8 pp |
| `307` | Gdy święty Andrzej ze śniegiem przybieży, sto dni śnieg na polu leży. | 100.0% | **100.0%** | +0.0 pp | 100.0% | 100.0% | +0.0 pp |
| `017` | Na świętego Hilarego mróz, szykuj chłopie sanie, nie wóz. | 100.0% | **99.6%** | -0.4 pp | 100.0% | 100.0% | +0.0 pp |
| `243` | Gdy na świętego Michała wiatr od wschodu wieje, to zima będzie ostra i mroźna. | 6.8% | **5.3%** | -1.5 pp | 14.0% | 10.7% | -3.3 pp |
| `174` | Gdy w Nawiedzenie Panny deszcz z nieba popłynie, przez czterdzieści dni słota ziemi nie ominie. | 27.2% | **24.1%** | -3.1 pp | 24.8% | 27.4% | +2.6 pp |
| `183` | Gdy na świętego Eliasza zagrzmi, to przez całe lato burze będą biły. | 89.2% | **85.9%** | -3.3 pp | 89.4% | 82.4% | -7.0 pp |
| `322` | Na świętego Mikołaja rozbestwia się zima cała. | 5.5% | **1.4%** | -4.1 pp | 8.7% | 2.2% | -6.5 pp |
| `049` | Na świętą Agatę wysuszy na płocie szmatę. | 64.6% | **60.4%** | -4.1 pp | 62.1% | 61.8% | -0.2 pp |
| `187` | Jaki Jakub przed południem, taka zima przed Godami; jaki po południu, taka po Godach. | 57.9% | **49.2%** | -8.7 pp | 57.6% | 46.5% | -11.1 pp |
| `320` | Święta Barbara po lodzie, Boże Narodzenie po wodzie. | 44.5% | **30.6%** | -13.9 pp | 41.3% | 26.0% | -15.3 pp |

## 10. Rozkład istotności po korekcie Benjamini-Hochberga (FDR < 0,05) — kandydaci do głównej tabeli publikacji

Rozkład liczby miast z istotnością `q < 0,05`: **0/6 miast**: 399 przysłów, **1/6 miast**: 24 przysłów, **2/6 miast**: 7 przysłów, **3/6 miast**: 10 przysłów, **4/6 miast**: 7 przysłów, **5/6 miast**: 12 przysłów, **6/6 miast**: 42 przysłów.

### Reguły istotne statystycznie (FDR < 0,05) w co najmniej 4 z 6 miast jednocześnie (`N = 61`)

| ID | Przysłowie | Tryb | Operator warunku | Miasta FDR<0,05 | Śr. Skuteczność | Baseline | Lift | Δ Dewaluacja |
|---|---|---|---|---:|---:|---:|---:|---:|
| `219` | Na świętego Augustyna odchodzą już upały, a chłody się zaczynają. | kalendarzowa_bezwarunkowa | `quantile_wmo` | **6/6** | **68.9%** | 0.0% | **+68.9 pp** | +3.5 pp |
| `058` | A po lutym marzec spieszy, koniec zimy wszystkich cieszy. | kalendarzowa_bezwarunkowa | `quantile_wmo` | **6/6** | **100.0%** | 37.1% | **+62.9 pp** | +0.0 pp |
| `205` | Na Przemienienie Pańskie woda już chłodna i noc coraz zimniejsza. | kalendarzowa_bezwarunkowa | `quantile_wmo` | **6/6** | **62.1%** | 0.0% | **+62.1 pp** | -5.0 pp |
| `190` | Od świętej Anki zimne wieczory i ranki. | kalendarzowa_bezwarunkowa | `quantile_wmo` | **6/6** | **56.8%** | 0.0% | **+56.8 pp** | +6.6 pp |
| `442` | Scholastyka – mróz utyka, zanim Walenty nam zaświeci, obaczymy, mróz kark skręci. | warunkowa | `absolute` | **6/6** | **89.0%** | 43.9% | **+45.1 pp** | +2.8 pp |
| `441` | Na św. Jacenty łamią się pod lodem pręty. | warunkowa | `absolute` | **6/6** | **81.0%** | 39.6% | **+41.4 pp** | +0.1 pp |
| `655` | Gdy w grudniu śnieg pada, drugi rok taki sam zapowiada. | warunkowa | `absolute` | **6/6** | **100.0%** | 59.6% | **+40.4 pp** | +0.0 pp |
| `445` | W świętego Konrada zima nie rada. | warunkowa | `absolute` | **6/6** | **84.7%** | 46.2% | **+38.5 pp** | +15.6 pp |
| `135` | Przed Pankracym nie ma lata, po Bonifacym mróz odlata. | kalendarzowa_bezwarunkowa | `absolute` | **6/6** | **98.5%** | 60.6% | **+37.9 pp** | +3.0 pp |
| `067` | Na świętego Kazimierza zima do morza zmierza. | kalendarzowa_bezwarunkowa | `quantile_wmo` | **6/6** | **74.7%** | 42.4% | **+32.3 pp** | +19.2 pp |
| `065` | Na świętego Grzegorza idzie zima do morza. | kalendarzowa_bezwarunkowa | `quantile_wmo` | **6/6** | **87.1%** | 56.3% | **+30.8 pp** | +9.6 pp |
| `657` | Pogoda na Wigilię Narodzenia, do Nowego Roku się nie zmienia. | korelacja_zgodnosci | `quantile_wmo` | **6/6** | **79.3%** | 50.0% | **+29.3 pp** | -1.0 pp |
| `330` | Na świętego Szczepana bywa czasem zima przełamana. | warunkowa | `quantile_wmo` | **6/6** | **76.9%** | 48.5% | **+28.4 pp** | +16.0 pp |
| `094` | Kwiecień-plecień – bo przeplata trochę zimy, trochę lata. | warunkowa | `variability` | **6/6** | **100.0%** | 72.2% | **+27.8 pp** | +0.0 pp |
| `352` | Gdy deszcz bąble na wodzie robi, długo padać będzie. | krotkoterminowa | `absolute` | **6/6** | **57.2%** | 30.7% | **+26.5 pp** | -3.5 pp |
| `685` | Jeśli Maciej lodów nie roztopi, będą jeszcze chuchali w zimne ręce chłopi, a jak ciepło na Macieja, to już wiosny nadzieja. | dwustronna | `quantile_wmo` | **6/6** | **76.3%** | 50.4% | **+25.8 pp** | +4.0 pp |
| `449` | Jaka pogoda w nocy świętego Piotra i Macieja, takiej czterdzieści dni i nocy nadzieja. | korelacja_zgodnosci | `quantile_wmo` | **6/6** | **75.8%** | 50.0% | **+25.8 pp** | +5.0 pp |
| `419` | Na świętego Karola wyjrzy spod śniegu rola. | warunkowa | `absolute` | **6/6** | **41.3%** | 16.2% | **+25.2 pp** | +4.6 pp |
| `447` | Gdy mróz w lutym dwudziestym drugim, dzień straszy nas mrozem długim. | warunkowa | `absolute` | **6/6** | **59.1%** | 35.4% | **+23.7 pp** | -16.7 pp |
| `542` | Jaka Małgorzatka, takie będzie pół latka. | korelacja_zgodnosci | `quantile_wmo` | **6/6** | **73.2%** | 50.0% | **+23.2 pp** | -3.0 pp |
| `078` | Święty Józef kiwnie brodą, idzie zimno na dół z wodą. | kalendarzowa_bezwarunkowa | `absolute` | **6/6** | **92.4%** | 69.2% | **+23.2 pp** | +4.0 pp |
| `422` | Na świętego Ludwika koń na grudzie utyka. | warunkowa | `absolute` | **6/6** | **81.6%** | 59.9% | **+21.7 pp** | -8.2 pp |
| `080` | Czterdziestu Męczenników – jakich, czterdzieści dni po nich takich. | korelacja_zgodnosci | `quantile_wmo` | **6/6** | **71.0%** | 50.0% | **+21.0 pp** | +2.5 pp |
| `082` | Na świętą Gertrudę zima gubi grudę. | kalendarzowa_bezwarunkowa | `absolute` | **6/6** | **87.6%** | 66.7% | **+21.0 pp** | +6.6 pp |
| `351` | Gdy deszcz w południe pada, na długo się słota zakłada. | krotkoterminowa | `absolute` | **6/6** | **68.9%** | 48.4% | **+20.4 pp** | -3.3 pp |
