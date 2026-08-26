from __future__ import annotations

import pandas as pd


COMPOUND_COLORS = {
    "SOFT": "#ff1801",
    "MEDIUM": "#ffd700",
    "HARD": "#f0f0f0",
    "INTERMEDIATE": "#43b02a",
    "WET": "#0067ad",
}


def compute_stint_summary(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby(["Driver", "Team", "Stint", "Compound"], as_index=False)
        .agg(
            StartLap=("LapNumber", "min"),
            EndLap=("LapNumber", "max"),
            Laps=("LapNumber", "count"),
            AvgPace=("LapTime", "mean"),
        )
        .sort_values(["Driver", "StartLap"])
    )


def compute_tire_degradation(df: pd.DataFrame) -> pd.DataFrame:
    valid = df[df["IsValid"]] if "IsValid" in df.columns else df
    if "TyreLife" not in valid.columns:
        return pd.DataFrame()

    rows = []
    for (driver, compound, stint), group in valid.groupby(["Driver", "Compound", "Stint"]):
        ordered = group.sort_values("TyreLife")
        if len(ordered) < 3:
            continue

        x = ordered["TyreLife"].values
        y = ordered["LapTime"].values
        degradation = (y[-1] - y[0]) / max(x[-1] - x[0], 1)

        rows.append({
            "Driver": driver,
            "Compound": compound,
            "Stint": int(stint),
            "DegradationPerLap": round(degradation, 4),
            "StintLaps": len(ordered),
        })

    if not rows:
        return pd.DataFrame()
    return pd.DataFrame(rows).sort_values("DegradationPerLap")


def detect_undercut_candidates(df: pd.DataFrame) -> pd.DataFrame:
    """Identify drivers who gained positions within 3 laps after a pit stop."""
    if "PitOutTime" not in df.columns:
        return pd.DataFrame()

    events = []
    for driver, group in df.groupby("Driver"):
        ordered = group.sort_values("LapNumber")
        pit_laps = ordered[ordered["PitOutTime"] == True]  # noqa: E712

        for _, pit_row in pit_laps.iterrows():
            lap = int(pit_row["LapNumber"])
            before = ordered[ordered["LapNumber"] == lap - 1]
            after = ordered[ordered["LapNumber"] == lap + 3]

            if before.empty or after.empty:
                continue

            gain = int(before["Position"].iloc[0] - after["Position"].iloc[0])
            if gain > 0:
                events.append({
                    "Driver": driver,
                    "Team": pit_row["Team"],
                    "PitLap": lap,
                    "PositionsGained": gain,
                    "Compound": pit_row.get("Compound", "N/A"),
                })

    if not events:
        return pd.DataFrame()
    return pd.DataFrame(events).sort_values("PositionsGained", ascending=False)
