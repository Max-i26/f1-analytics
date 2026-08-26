"""Fetch race lap data from FastF1 and save to data/."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.config import get_race_meta
from src.data.fetch import fetch_race_laps, save_race_data


def main() -> None:
    meta = get_race_meta()
    print(f"Fetching {meta['display_name']}...")
    df = fetch_race_laps()
    path = save_race_data(df)
    print(f"Saved {len(df)} laps -> {path}")
    print(f"Columns: {', '.join(df.columns)}")


if __name__ == "__main__":
    main()
