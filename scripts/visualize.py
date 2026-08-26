"""Generate static PNG charts using the modular analytics layer."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

from src.analytics.features import driver_avg_lap, tire_performance
from src.config import get_path
from src.data.loader import resolve_data_path

plt.style.use("dark_background")


def main() -> None:
    output_dir = get_path("outputs_dir")
    output_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(resolve_data_path())
    valid = df[df["IsValid"]] if "IsValid" in df.columns else df

    avg = driver_avg_lap(df)
    plt.figure(figsize=(12, 6))
    avg.plot(kind="bar")
    plt.title("Average Lap Time per Driver")
    plt.ylabel("Lap Time (s)")
    plt.tight_layout()
    plt.savefig(output_dir / "driver_avg_lap.png")
    plt.close()

    tire = valid.groupby("Compound")["LapTime"].mean()
    plt.figure(figsize=(8, 5))
    tire.plot(kind="bar", color="#e10600")
    plt.title("Average Lap Time by Tire Compound")
    plt.ylabel("Lap Time (s)")
    plt.tight_layout()
    plt.savefig(output_dir / "tire_performance.png")
    plt.close()

    print(f"Static charts saved to {output_dir}")


if __name__ == "__main__":
    main()
