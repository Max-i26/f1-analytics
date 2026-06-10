import fastf1
import pandas as pd
import os
# Enable cache (VERY important for speed)
fastf1.Cache.enable_cache("cache")

def load_race(year=2024, gp="Bahrain", session_type="R"):
    session = fastf1.get_session(year, gp, session_type)
    session.load()

    laps = session.laps

    df = laps[[
    "Driver",
    "Team",
    "LapNumber",
    "LapTime",
    "Position",
    "Compound",
    "Stint",
    "TyreLife",
    "Sector1Time",
    "Sector2Time",
    "Sector3Time",
    "PitInTime",
    "PitOutTime"
]].copy()

    # Convert LapTime to seconds (clean numeric format)
    time_cols = [
    "LapTime",
    "Sector1Time",
    "Sector2Time",
    "Sector3Time"
]

    for col in time_cols:
        df[col] = df[col].dt.total_seconds()

    return df


if __name__ == "__main__":
    df = load_race()
    print(df.head())
    df.to_csv("F:/f1-analytics/data/bahrain_laps.csv", index=False)
    print("Saved dataset ✔")