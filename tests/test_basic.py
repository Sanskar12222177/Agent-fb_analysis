# tests/test_basic.py
import pandas as pd
from pathlib import Path

def test_sample_csv_exists():
    p = Path("data/sample_ads.csv")
    assert p.exists(), "data/sample_ads.csv must exist"

def test_run_generates_reports():
    # quick smoke test: check that reports folder exists
    p = Path("reports")
    assert p.exists(), "reports/ folder must exist"
