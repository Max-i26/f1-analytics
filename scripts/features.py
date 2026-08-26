"""Backward-compatible CLI for feature analytics."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.analytics.features import driver_avg_lap, driver_consistency
from src.analytics.momentum import compute_momentum_rankings
from src.data.loader import resolve_data_path
import pandas as pd


def load_data(path: str | None = None) -> pd.DataFrame:
    if path:
        return pd.read_csv(path)
    return pd.read_csv(resolve_data_path())


if __name__ == "__main__":
    df = load_data()

    print("\nAvg Lap Time:")
    print(driver_avg_lap(df).head())

    print("\nConsistency:")
    print(driver_consistency(df).head())

    print("\nMomentum:")
    print(compute_momentum_rankings(df).head())
