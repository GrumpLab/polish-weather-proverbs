#!/usr/bin/env python3
"""Uruchamia pełny pipeline badawczy engine/ (etapy 1–4)."""

import subprocess
import sys
from pathlib import Path

ENGINE_DIR = Path(__file__).resolve().parent
STEPS = [
    "1_preprocess.py",
    "2_parse_proverbs.py",
    "3_backtest_engine.py",
    "4_export_results.py",
]

for script in STEPS:
    print(f"\n{'='*70}\n>>> URUCHAMIAM: engine/{script}\n{'='*70}", flush=True)
    res = subprocess.run([sys.executable, str(ENGINE_DIR / script)], check=False)
    if res.returncode != 0:
        print(f"Błąd w {script} (exit code {res.returncode})", file=sys.stderr)
        sys.exit(res.returncode)

print("\nPipeline engine/ zakończony pomyślnie.")
