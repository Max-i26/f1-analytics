from __future__ import annotations

import pandas as pd


def _valid(df: pd.DataFrame) -> pd.DataFrame:
    if "IsValid" in df.columns:
        return df[df["IsValid"]].copy()
    return df.copy()


def driver_avg_lap(df: pd.DataFrame) -> pd.Series:
    return _valid(df).groupby("Driver")["LapTime"].mean().sort_values()


def driver_consistency(df: pd.DataFrame) -> pd.Series:
    return _valid(df).groupby("Driver")["LapTime"].std().sort_values()


def tire_performance(df: pd.DataFrame) -> pd.DataFrame:
    return (
        _valid(df)
        .groupby(["Driver", "Compound"])["LapTime"]
        .mean()
        .reset_index(name="AvgLapTime")
        .sort_values("AvgLapTime")
    )


def driver_position_gain(df: pd.DataFrame) -> pd.DataFrame:
    results = []
    for driver, group in df.groupby("Driver"):
        ordered = group.sort_values("LapNumber")
        if ordered.empty:
            continue
        start_pos = ordered["Position"].iloc[0]
        end_pos = ordered["Position"].iloc[-1]
        results.append({
            "Driver": driver,
            "StartPosition": int(start_pos),
            "FinishPosition": int(end_pos),
            "PositionGain": int(start_pos - end_pos),
        })
    return pd.DataFrame(results).sort_values("PositionGain", ascending=False)


def sector_strengths(df: pd.DataFrame) -> pd.DataFrame:
    valid = _valid(df)
    sectors = [c for c in ("Sector1Time", "Sector2Time", "Sector3Time") if c in valid.columns]
    if not sectors:
        return pd.DataFrame()

    rows = []
    for sector in sectors:
        ranked = valid.groupby("Driver")[sector].mean().sort_values()
        for rank, (driver, value) in enumerate(ranked.items(), start=1):
            rows.append({
                "Driver": driver,
                "Sector": sector.replace("Sector", "S").replace("Time", ""),
                "AvgTime": round(value, 3),
                "Rank": rank,
            })
    return pd.DataFrame(rows)
