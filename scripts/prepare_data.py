"""Clean and enrich existing CSV data without re-fetching from FastF1."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import pandas as pd

from src.config import get_path, get_race_meta
from src.data.clean import clean_laps


def main() -> None:
    data_dir = get_path("data_dir")
    legacy = data_dir / "bahrain_laps.csv"
    meta = get_race_meta()
    gp_slug = meta["gp"].lower().replace(" ", "_")
    output = data_dir / f"{gp_slug}_laps.csv"

    source = legacy if legacy.exists() else output
    if not source.exists():
        raise FileNotFoundError("No race CSV found. Run scripts/fetch_laps.py first.")

    df = pd.read_csv(source)
    cleaned = clean_laps(df)
    cleaned.to_csv(output, index=False)
    print(f"Prepared {len(cleaned)} laps ({cleaned['IsValid'].sum()} valid) -> {output}")


if __name__ == "__main__":
    main()
