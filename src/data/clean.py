from __future__ import annotations

import numpy as np
import pandas as pd

from src.config import get_analytics_config


def mark_valid_laps(df: pd.DataFrame) -> pd.DataFrame:
    """Flag laps suitable for pace analytics (exclude pits, outliers, incomplete)."""
    result = df.copy()
    config = get_analytics_config()
    multiplier = config["pit_lap_threshold_multiplier"]
    std_mult = config["outlier_std_multiplier"]

    result["IsPit"] = False
    if "PitInTime" in result.columns:
        result["IsPit"] = result["IsPit"] | result["PitInTime"].notna()
    if "PitOutTime" in result.columns:
        result["IsPit"] = result["IsPit"] | result["PitOutTime"].notna()

    result["IsValid"] = True
    result.loc[result["LapTime"].isna(), "IsValid"] = False
    result.loc[result["IsPit"], "IsValid"] = False

    for driver, group in result.groupby("Driver"):
        valid_mask = group["IsValid"] & group["LapTime"].notna()
        if not valid_mask.any():
            continue

        driver_median = group.loc[valid_mask, "LapTime"].median()
        threshold = driver_median * multiplier
        driver_std = group.loc[valid_mask, "LapTime"].std()
        outlier_threshold = driver_median + std_mult * driver_std

        invalid = (
            (group["LapTime"] > threshold)
            | (group["LapTime"] > outlier_threshold)
        )
        result.loc[group.index[invalid], "IsValid"] = False

    return result


def clean_laps(df: pd.DataFrame, valid_only: bool = False) -> pd.DataFrame:
    """Return cleaned laps with validity flags and derived pace columns."""
    cleaned = mark_valid_laps(df)
    cleaned = cleaned.sort_values(["Driver", "LapNumber"]).reset_index(drop=True)

    valid_laps = cleaned[cleaned["IsValid"]]
    if valid_laps.empty:
        cleaned["PaceDelta"] = np.nan
        cleaned["RelativePace"] = np.nan
        return cleaned[cleaned["IsValid"]] if valid_only else cleaned

    session_best = valid_laps["LapTime"].min()
    cleaned["PaceDelta"] = cleaned["LapTime"] - session_best
    cleaned["RelativePace"] = cleaned["LapTime"] / session_best

    if valid_only:
        return cleaned[cleaned["IsValid"]].copy()
    return cleaned
