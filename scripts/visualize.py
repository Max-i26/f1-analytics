import matplotlib
matplotlib.use("Agg")  # disables GUI backend (fixes Tkinter issue)

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# -----------------------------
# Paths (clean + reliable)
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "bahrain_laps.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)


# -----------------------------
# Load dataset
# -----------------------------
def load_data():
    return pd.read_csv(DATA_PATH)


# -----------------------------
# 1. Driver average lap time
# -----------------------------
def plot_driver_avg_lap(df):
    avg = df.groupby("Driver")["LapTime"].mean().sort_values()

    plt.figure(figsize=(12, 6))
    avg.plot(kind="bar")

    plt.title("Average Lap Time per Driver (Bahrain 2024)")
    plt.ylabel("Lap Time (seconds)")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "driver_avg_lap.png")
    plt.close()


# -----------------------------
# 2. Tire performance
# -----------------------------
def plot_tire_performance(df):
    tire = df.groupby("Compound")["LapTime"].mean()

    plt.figure(figsize=(8, 5))
    tire.plot(kind="bar", color="orange")

    plt.title("Average Lap Time by Tire Compound")
    plt.ylabel("Lap Time (seconds)")

    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "tire_performance.png")
    plt.close()


# -----------------------------
# 3. Lap trend (driver evolution)
# -----------------------------
def plot_lap_trend(driver_name, df):
    d = df[df["Driver"] == driver_name].sort_values("LapNumber")

    plt.figure(figsize=(10, 5))
    plt.plot(d["LapNumber"], d["LapTime"])

    plt.title(f"{driver_name} Lap Time Progression")
    plt.xlabel("Lap Number")
    plt.ylabel("Lap Time (seconds)")
    plt.grid(True)

    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "lap_trend.png")
    plt.close()


# -----------------------------
# Main execution
# -----------------------------
if __name__ == "__main__":
    df = load_data()

    print("Generating F1 Analytics Visuals...")

    plot_driver_avg_lap(df)
    plot_tire_performance(df)

    # safe driver selection
    if len(df["Driver"].unique()) > 0:
        plot_lap_trend(df["Driver"].iloc[0], df)

    print("All visuals saved in /outputs ✔")