from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

from src.config import get_path, get_race_meta
from src.data.clean import clean_laps


def _race_data_path() -> Path:
    meta = get_race_meta()
    gp_slug = meta["gp"].lower().replace(" ", "_")
    return get_path("data_dir") / f"{gp_slug}_laps.csv"


def _legacy_data_path() -> Path:
    return get_path("data_dir") / "bahrain_laps.csv"


def resolve_data_path() -> Path:
    primary = _race_data_path()
    if primary.exists():
        return primary
    legacy = _legacy_data_path()
    if legacy.exists():
        return legacy
    raise FileNotFoundError(
        "Race data not found. Run: python scripts/fetch_laps.py"
    )


@st.cache_data(show_spinner="Loading race data...")
def load_processed_race(valid_only: bool = False) -> pd.DataFrame:
    path = resolve_data_path()
    df = pd.read_csv(path)

    for col in ("PitInTime", "PitOutTime", "IsPit", "IsValid", "Deleted", "IsAccurate"):
        if col in df.columns and df[col].dtype == object:
            df[col] = df[col].map({"True": True, "False": False}).fillna(df[col])

    bool_cols = [c for c in ("PitInTime", "PitOutTime", "IsPit", "IsValid", "Deleted", "IsAccurate") if c in df.columns]
    for col in bool_cols:
        df[col] = df[col].astype(bool)

    numeric_cols = [
        "LapNumber", "LapTime", "Position", "Stint", "TyreLife",
        "Sector1Time", "Sector2Time", "Sector3Time",
        "PaceDelta", "RelativePace",
    ]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    if "IsValid" not in df.columns:
        df = clean_laps(df, valid_only=valid_only)
    elif valid_only:
        df = df[df["IsValid"]].copy()

    return df


def get_race_summary(df: pd.DataFrame) -> dict:
    valid = df[df["IsValid"]] if "IsValid" in df.columns else df
    fastest_driver = (
        valid.groupby("Driver")["LapTime"]
        .mean()
        .sort_values()
        .index[0]
        if not valid.empty
        else "N/A"
    )
    return {
        "drivers": int(df["Driver"].nunique()),
        "teams": int(df["Team"].nunique()),
        "total_laps": int(df["LapNumber"].max()),
        "valid_laps": int(len(valid)),
        "fastest_avg_pace": fastest_driver,
    }
