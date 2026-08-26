from __future__ import annotations

import pandas as pd

from src.config import get_analytics_config


def _valid(df: pd.DataFrame) -> pd.DataFrame:
    if "IsValid" in df.columns:
        return df[df["IsValid"]].copy()
    return df.copy()


def compute_driver_momentum_series(
    driver_df: pd.DataFrame,
    window: int | None = None,
) -> pd.DataFrame:
    config = get_analytics_config()
    window = window or config["rolling_window"]

    data = driver_df.sort_values("LapNumber").copy()
    data["RollingPace"] = data["LapTime"].rolling(window, min_periods=1).mean()
    data["Momentum"] = data["RollingPace"].shift(window) - data["RollingPace"]
    return data


def compute_momentum_rankings(
    df: pd.DataFrame,
    phase_laps: int | None = None,
) -> pd.DataFrame:
    config = get_analytics_config()
    phase_laps = phase_laps or config["momentum_phase_laps"]
    valid = _valid(df)
    results = []

    for driver, group in valid.groupby("Driver"):
        ordered = group.sort_values("LapNumber")
        if len(ordered) < phase_laps * 2:
            continue

        prev = ordered["LapTime"].iloc[-phase_laps * 2 : -phase_laps].mean()
        last = ordered["LapTime"].iloc[-phase_laps:].mean()
        results.append({
            "Driver": driver,
            "Team": ordered["Team"].iloc[0],
            "Momentum": round(prev - last, 3),
            "FinalPhasePace": round(last, 3),
        })

    if not results:
        return pd.DataFrame(columns=["Driver", "Team", "Momentum", "FinalPhasePace"])
    return pd.DataFrame(results).sort_values("Momentum", ascending=False)


def compute_momentum_heatmap(df: pd.DataFrame, window: int | None = None) -> pd.DataFrame:
    config = get_analytics_config()
    window = window or config["rolling_window"]
    valid = _valid(df)
    matrix = []

    for driver in sorted(valid["Driver"].unique()):
        driver_data = valid[valid["Driver"] == driver]
        series = compute_driver_momentum_series(driver_data, window=window)
        matrix.append(series["Momentum"].reset_index(drop=True))

    max_len = max((len(row) for row in matrix), default=0)
    padded = [
        row.reindex(range(max_len))
        for row in matrix
    ]
    return pd.DataFrame(padded, index=sorted(valid["Driver"].unique()))


def momentum_verdict(score: float) -> tuple[str, str]:
    if score > 0.3:
        return "success", "gaining pace toward the end of the race"
    if score < -0.3:
        return "error", "losing pace toward the end of the race"
    return "info", "maintaining relatively stable pace"
