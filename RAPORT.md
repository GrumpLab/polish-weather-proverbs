# Raport z budowy bazy polskich przysłów pogodowych

## Podsumowanie
- **Liczba unikalnych przysłów ogółem:** 688
- **Weryfikowalne statystycznie (`true`):** 501 (72,8%)
- **Nieweryfikowalne (`false`):** 187 (27,2%)
- **Błędy schematu / duplikaty:** 0 / 0 (zweryfikowano przez `scripts/validate_db.py --fix`)

## Pliki wynikowe w katalogu roboczym
- `data/przyslowia.json` – główna baza danych JSON (688 rekordów, schemat gotowy do analizy IMGW / Open-Meteo)
- `data/przyslowia.csv` – płaski eksport CSV (UTF-8 z BOM, gotowy do otwarcia w Excelu / Pandas)
- `scripts/scraper.py` – bezpieczny skrypt pobierający z poszanowaniem `robots.txt` i cache w `raw_cache/`
- `scripts/validate_db.py` – walidator schematu, deduplikator i generator raportu pokrycia
- `.gitignore` – wyklucza `raw_cache/`, `__pycache__/`, `*.pyc`, `.venv/`

## Podział według typu
| Typ | Liczba |
|---|---:|
| `kalendarzowe_dzien` | 387 |
| `kalendarzowe_miesiac` | 178 |
| `fenologiczne` | 86 |
| `zjawisko_krotkoterminowe` | 37 |

## Pokrycie miesięcy (wg `warunek.data_start`)
| Miesiąc | Liczba | Miesiąc | Liczba |
|---|---:|---|---:|
| 01 (Styczeń) | 52 | 07 (Lipiec) | 42 |
| 02 (Luty) | 63 | 08 (Sierpień) | 53 |
| 03 (Marzec) | 58 | 09 (Wrzesień) | 58 |
| 04 (Kwiecień) | 48 | 10 (Październik) | 36 |
| 05 (Maj) | 48 | 11 (Listopad) | 60 |
| 06 (Czerwiec) | 42 | 12 (Grudzień) | 61 |
| **Bez daty (`null`)** | **67** | | |

## Podział według źródeł
| Źródło | Liczba |
|---|---:|
| Pliki użytkownika (`.doc` 2015 / PDF) | 272 |
| `wiedza_modelu` | 263 |
| `pl.wikiquote.org` | 122 |
| `archive.org` (Brzozowski 1896, Kolberg) | 19 |
| `pl.wiktionary.org` | 11 |
| `pl.wikipedia.org` | 1 |
