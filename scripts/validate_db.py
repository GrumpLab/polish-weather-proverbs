#!/usr/bin/env python3
"""
Walidator, deduplikator i generator raportu statystycznego dla data/przyslowia.json.

Użycie:
  python3 scripts/validate_db.py                # walidacja + raport (bez modyfikacji pliku)
  python3 scripts/validate_db.py --fix          # deduplikacja, renumeracja ID i zapis do pliku
  python3 scripts/validate_db.py --input plik.json
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_DB = BASE_DIR / "data" / "przyslowia.json"

ALLOWED_TYPES = {
    "kalendarzowe_dzien",
    "kalendarzowe_miesiac",
    "zjawisko_krotkoterminowe",
    "fenologiczne",
}

DAYS_IN_MONTH = {
    1: 31, 2: 29, 3: 31, 4: 30, 5: 31, 6: 30,
    7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31,
}

MONTH_NAMES = {
    "01": "Styczeń", "02": "Luty", "03": "Marzec", "04": "Kwiecień",
    "05": "Maj", "06": "Czerwiec", "07": "Lipiec", "08": "Sierpień",
    "09": "Wrzesień", "10": "Październik", "11": "Listopad", "12": "Grudzień",
}

MM_DD_RE = re.compile(r"^(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$")
RANGE_RE = re.compile(r"^(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01]):(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$")

STOPWORDS = {
    "gdy", "kiedy", "jak", "jeśli", "jesli", "jeżeli", "jezeli", "to", "wtedy", "tedy",
    "w", "we", "na", "do", "od", "po", "za", "z", "ze", "i", "a", "ale", "bo", "że", "ze",
    "się", "sie", "jest", "będzie", "bedzie", "bywa", "bywają", "nie", "ma", "ten", "ta",
    "taki", "taka", "takie", "jaki", "jaka", "jakie", "św", "sw", "świętego", "swietego",
    "świętej", "swietej", "święty", "swiety", "święta", "swieta", "dzień", "dzien",
}


def is_valid_mm_dd(val: str) -> bool:
    m = MM_DD_RE.match(val)
    if not m:
        return False
    month, day = int(m.group(1)), int(m.group(2))
    return 1 <= day <= DAYS_IN_MONTH[month]


def normalize_text(text: str, strip_diacritics: bool = False) -> str:
    s = text.lower().strip()
    if strip_diacritics:
        s = s.replace("ł", "l")
        s = "".join(
            ch for ch in unicodedata.normalize("NFKD", s)
            if not unicodedata.combining(ch)
        )
    s = re.sub(r"[^a-ząćęłńóśźż0-9\s]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def content_tokens(text: str) -> set[str]:
    norm = normalize_text(text, strip_diacritics=True)
    return {t for t in norm.split() if len(t) > 2 and t not in STOPWORDS}


def validate_record(rec: Any, idx: int) -> list[str]:
    errors: list[str] = []
    prefix = f"Rekord #{idx} (id={rec.get('id') if isinstance(rec, dict) else '?'})"
    if not isinstance(rec, dict):
        return [f"{prefix}: nie jest obiektem JSON"]

    required_keys = {
        "id", "tekst", "zrodlo", "typ", "warunek",
        "prognoza", "weryfikowalne_statystycznie", "uwagi",
    }
    missing = required_keys - set(rec.keys())
    extra = set(rec.keys()) - required_keys
    if missing:
        errors.append(f"{prefix}: brakujące pola {sorted(missing)}")
    if extra:
        errors.append(f"{prefix}: nadmiarowe pola {sorted(extra)}")

    if not isinstance(rec.get("id"), str) or not rec["id"].strip():
        errors.append(f"{prefix}: 'id' musi być niepustym stringiem")
    if not isinstance(rec.get("tekst"), str) or len(rec["tekst"].strip()) < 8:
        errors.append(f"{prefix}: 'tekst' musi być stringiem (min. 8 znaków)")

    zrodlo = rec.get("zrodlo")
    if not isinstance(zrodlo, str) or not (
        zrodlo == "wiedza_modelu"
        or zrodlo.startswith("http://")
        or zrodlo.startswith("https://")
        or zrodlo.startswith("plik_pdf:")
    ):
        errors.append(f"{prefix}: 'zrodlo' musi być URL, 'plik_pdf:...' lub 'wiedza_modelu', otrzymano: {zrodlo!r}")

    typ = rec.get("typ")
    if typ not in ALLOWED_TYPES:
        errors.append(f"{prefix}: nieprawidłowy 'typ': {typ!r}")

    warunek = rec.get("warunek")
    if not isinstance(warunek, dict):
        errors.append(f"{prefix}: 'warunek' musi być obiektem")
    else:
        for k in ("data_start", "data_koniec", "parametr", "wartosc"):
            if k not in warunek:
                errors.append(f"{prefix}: brak pola warunek.{k}")
        for dk in ("data_start", "data_koniec"):
            dv = warunek.get(dk)
            if dv is not None:
                if not isinstance(dv, str) or not is_valid_mm_dd(dv):
                    errors.append(f"{prefix}: nieprawidłowa data warunek.{dk}={dv!r}")
        for sk in ("parametr", "wartosc"):
            if not isinstance(warunek.get(sk), str) or not warunek[sk].strip():
                errors.append(f"{prefix}: warunek.{sk} musi być niepustym stringiem")
        # Spójność typu z datami
        if typ in ("kalendarzowe_dzien", "kalendarzowe_miesiac") and warunek.get("data_start") is None:
            errors.append(f"{prefix}: typ {typ!r} wymaga ustawienia warunek.data_start")

    prognoza = rec.get("prognoza")
    if not isinstance(prognoza, dict):
        errors.append(f"{prefix}: 'prognoza' musi być obiektem")
    else:
        for k in ("okres_dni", "parametr", "wartosc"):
            if k not in prognoza:
                errors.append(f"{prefix}: brak pola prognoza.{k}")
        okres = prognoza.get("okres_dni")
        valid_okres = False
        if isinstance(okres, int) and not isinstance(okres, bool) and okres > 0:
            valid_okres = True
        elif isinstance(okres, str) and RANGE_RE.match(okres):
            p1, p2 = okres.split(":")
            valid_okres = is_valid_mm_dd(p1) and is_valid_mm_dd(p2)
        if not valid_okres:
            errors.append(
                f"{prefix}: prognoza.okres_dni musi być int > 0 lub 'MM-DD:MM-DD', otrzymano: {okres!r}"
            )
        for sk in ("parametr", "wartosc"):
            if not isinstance(prognoza.get(sk), str) or not prognoza[sk].strip():
                errors.append(f"{prefix}: prognoza.{sk} musi być niepustym stringiem")

    if not isinstance(rec.get("weryfikowalne_statystycznie"), bool):
        errors.append(f"{prefix}: 'weryfikowalne_statystycznie' musi być boolean")
    if not isinstance(rec.get("uwagi"), str):
        errors.append(f"{prefix}: 'uwagi' musi być stringiem")

    return errors


def record_quality_score(rec: dict[str, Any]) -> tuple[int, int, int]:
    """Wyższy wynik = rekord preferowany przy deduplikacji."""
    has_url = 1 if rec.get("zrodlo", "").startswith("http") else 0
    verifiable = 1 if rec.get("weryfikowalne_statystycznie") else 0
    notes_len = len(rec.get("uwagi", ""))
    return (has_url, verifiable, notes_len)


def deduplicate_records(
    records: list[dict[str, Any]],
    similarity_threshold: float = 0.87,
) -> tuple[list[dict[str, Any]], list[tuple[str, str, float]], list[tuple[str, str, float]]]:
    """
    Usuwa dokładne i zbliżone duplikaty (warianty pisowni).
    Zwraca: (oczyszczone_rekordy, usunięte_duplikaty, podejrzane_pary_do_przeglądu).
    """
    kept: list[dict[str, Any]] = []
    kept_norms: list[str] = []
    kept_tokens: list[set[str]] = []
    removed: list[tuple[str, str, float]] = []
    near_dupes: list[tuple[str, str, float]] = []

    for rec in records:
        norm = normalize_text(rec["tekst"], strip_diacritics=True)
        toks = content_tokens(rec["tekst"])
        duplicate_idx: int | None = None
        best_sim = 0.0

        for i, existing_norm in enumerate(kept_norms):
            if norm == existing_norm:
                duplicate_idx = i
                best_sim = 1.0
                break
            sim = difflib.SequenceMatcher(None, norm, existing_norm).ratio()
            # Sprawdź też Jaccard dla zdań z taką samą datą początkową
            etoks = kept_tokens[i]
            jacc = (len(toks & etoks) / len(toks | etoks)) if (toks and etoks) else 0.0
            ds_new = rec.get("warunek", {}).get("data_start")
            ds_old = kept[i].get("warunek", {}).get("data_start")
            same_date = ds_new is not None and ds_new == ds_old
            different_dates = ds_new is not None and ds_old is not None and ds_new != ds_old
            effective_sim = max(sim, jacc if same_date and len(toks & etoks) >= 3 else 0.0)
            # Dwa przysłowia przypisane do różnych dni/miesięcy o podobnym szablonie (np. różni święci) nie są duplikatami
            if not different_dates and effective_sim >= similarity_threshold:
                duplicate_idx = i
                best_sim = effective_sim
                break
            elif sim >= 0.78:
                near_dupes.append((rec["tekst"], kept[i]["tekst"], round(sim, 3)))

        if duplicate_idx is not None:
            existing = kept[duplicate_idx]
            if record_quality_score(rec) > record_quality_score(existing):
                removed.append((existing["tekst"], rec["tekst"], round(best_sim, 3)))
                kept[duplicate_idx] = rec
                kept_norms[duplicate_idx] = norm
                kept_tokens[duplicate_idx] = toks
            else:
                removed.append((rec["tekst"], existing["tekst"], round(best_sim, 3)))
        else:
            kept.append(rec)
            kept_norms.append(norm)
            kept_tokens.append(toks)

    return kept, removed, near_dupes


def renumber_ids(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    width = max(3, len(str(len(records))))
    for idx, rec in enumerate(records, start=1):
        rec["id"] = f"{idx:0{width}d}"
    return records


def print_report(
    records: list[dict[str, Any]],
    errors: list[str],
    removed: list[tuple[str, str, float]],
    near_dupes: list[tuple[str, str, float]],
) -> None:
    total = len(records)
    verifiable = sum(1 for r in records if r.get("weryfikowalne_statystycznie") is True)
    by_type = Counter(r.get("typ") for r in records)
    by_month: Counter[str] = Counter()
    by_source_kind: Counter[str] = Counter()

    for r in records:
        ds = (r.get("warunek") or {}).get("data_start")
        if isinstance(ds, str) and len(ds) >= 2:
            by_month[ds[:2]] += 1
        else:
            by_month["bez_daty"] += 1

        src = r.get("zrodlo", "")
        if src == "wiedza_modelu":
            by_source_kind["wiedza_modelu"] += 1
        elif src.startswith("plik_pdf:"):
            by_source_kind["plik_pdf (pliki użytkownika)"] += 1
        elif src.startswith("http"):
            domain = src.split("/")[2] if len(src.split("/")) > 2 else src
            by_source_kind[domain] += 1
        else:
            by_source_kind["inne"] += 1

    print("=" * 64)
    print("RAPORT WALIDACJI BAZY PRZYSŁÓW POGODOWYCH")
    print("=" * 64)
    print(f"Liczba rekordów ogółem:              {total}")
    pct = (100.0 * verifiable / total) if total else 0.0
    print(f"Weryfikowalne statystycznie (true):  {verifiable} ({pct:.1f}%)")
    print(f"Nieweryfikowalne (false):            {total - verifiable} ({100.0 - pct:.1f}%)")
    print(f"Błędy schematu:                      {len(errors)}")
    print(f"Wykryte/usunięte duplikaty:          {len(removed)}")
    print(f"Pary bliskie (0.78-0.87):            {len(near_dupes)}")

    print("\n--- Podział wg typu ---")
    for t in sorted(ALLOWED_TYPES):
        print(f"  {t:28s}: {by_type.get(t, 0)}")

    print("\n--- Pokrycie miesięcy (wg warunek.data_start) ---")
    for mm in sorted(MONTH_NAMES.keys()):
        cnt = by_month.get(mm, 0)
        bar = "#" * min(cnt, 40)
        print(f"  {mm} ({MONTH_NAMES[mm]:11s}): {cnt:3d}  {bar}")
    print(f"  bez_daty (null) : {by_month.get('bez_daty', 0):3d}")

    print("\n--- Podział wg źródeł ---")
    for src, cnt in by_source_kind.most_common():
        print(f"  {src:32s}: {cnt}")

    if removed:
        print("\n--- Usunięte duplikaty (próbka do 15) ---")
        for dup, orig, sim in removed[:15]:
            print(f"  [{sim:.2f}] '{dup}' == '{orig}'")

    if near_dupes:
        print("\n--- Podejrzane pary bliskie (próbka do 10) ---")
        for a, b, sim in near_dupes[:10]:
            print(f"  [{sim:.2f}] '{a}' <-> '{b}'")

    if errors:
        print("\n--- BŁĘDY WALIDACJI (pierwsze 30) ---")
        for err in errors[:30]:
            print(f"  ! {err}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Walidator bazy data/przyslowia.json")
    parser.add_argument("--input", type=Path, default=DEFAULT_DB, help="Ścieżka do pliku JSON")
    parser.add_argument("--fix", action="store_true", help="Usuń duplikaty, ponumeruj ID i nadpisz plik")
    args = parser.parse_args()

    if not args.input.exists():
        print(f"Plik {args.input} nie istnieje.", file=sys.stderr)
        return 1

    try:
        records = json.loads(args.input.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"Błąd parsowania JSON: {exc}", file=sys.stderr)
        return 1

    if not isinstance(records, list):
        print("Główny element pliku JSON musi być tablicą.", file=sys.stderr)
        return 1

    errors: list[str] = []
    for idx, rec in enumerate(records, start=1):
        errors.extend(validate_record(rec, idx))

    cleaned, removed, near_dupes = deduplicate_records(records)

    if args.fix and not errors:
        renumber_ids(cleaned)
        args.input.write_text(json.dumps(cleaned, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[FIX] Zapisano {len(cleaned)} oczyszczonych i ponumerowanych rekordów do {args.input}\n")
        records = cleaned

    print_report(records, errors, removed, near_dupes)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
