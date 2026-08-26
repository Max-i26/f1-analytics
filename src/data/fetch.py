from __future__ import annotations

from pathlib import Path

import fastf1
import pandas as pd

from src.config import get_path, get_race_meta
from src.data.clean import clean_laps

LAP_COLUMNS = [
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
    "PitOutTime",
    "IsAccurate",
    "Deleted",
]


def _to_seconds(series: pd.Series) -> pd.Series:
    if pd.api.types.is_timedelta64_dtype(series):
        return series.dt.total_seconds()
    return pd.to_numeric(series, errors="coerce")


def fetch_race_laps(
    year: int | None = None,
    gp: str | None = None,
    session_type: str | None = None,
) -> pd.DataFrame:
    meta = get_race_meta()
    year = year or meta["year"]
    gp = gp or meta["gp"]
    session_type = session_type or meta["session"]

    cache_dir = get_path("cache_dir")
    cache_dir.mkdir(parents=True, exist_ok=True)
    fastf1.Cache.enable_cache(str(cache_dir))

    session = fastf1.get_session(year, gp, session_type)
    session.load()

    available = [col for col in LAP_COLUMNS if col in session.laps.columns]
    df = session.laps[available].copy()

    for col in ("LapTime", "Sector1Time", "Sector2Time", "Sector3Time"):
        if col in df.columns:
            df[col] = _to_seconds(df[col])

    for col in ("PitInTime", "PitOutTime"):
        if col in df.columns:
            df[col] = df[col].notna()

    if "Deleted" in df.columns:
        df["Deleted"] = df["Deleted"].fillna(False).astype(bool)
    else:
        df["Deleted"] = False

    if "IsAccurate" in df.columns:
        df["IsAccurate"] = df["IsAccurate"].fillna(True).astype(bool)
    else:
        df["IsAccurate"] = True

    df["LapNumber"] = pd.to_numeric(df["LapNumber"], errors="coerce")
    df["Position"] = pd.to_numeric(df["Position"], errors="coerce")
    df["Stint"] = pd.to_numeric(df["Stint"], errors="coerce")
    if "TyreLife" in df.columns:
        df["TyreLife"] = pd.to_numeric(df["TyreLife"], errors="coerce")

    df = df.dropna(subset=["Driver", "LapNumber", "LapTime"])
    df = df[~df["Deleted"]]
    return clean_laps(df)


def save_race_data(df: pd.DataFrame, filename: str = "bahrain_laps.csv") -> Path:
    data_dir = get_path("data_dir")
    data_dir.mkdir(parents=True, exist_ok=True)
    output_path = data_dir / filename
    export_df = df.copy()

    for col in ("PitInTime", "PitOutTime"):
        if col in export_df.columns:
            export_df[col] = export_df[col].astype(bool)

    export_df.to_csv(output_path, index=False)
    return output_path
