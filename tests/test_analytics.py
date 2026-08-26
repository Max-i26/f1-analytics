from __future__ import annotations

import pandas as pd
import pytest

from src.analytics.features import driver_avg_lap, driver_consistency
from src.analytics.momentum import compute_momentum_rankings
from src.analytics.stories import generate_race_stories
from src.data.clean import clean_laps


@pytest.fixture
def sample_laps() -> pd.DataFrame:
    rows = []
    for lap in range(1, 21):
        rows.append({
            "Driver": "VER",
            "Team": "Red Bull Racing",
            "LapNumber": lap,
            "LapTime": 95.0 + (lap * 0.05),
            "Position": 1,
            "Compound": "HARD",
            "Stint": 1,
            "TyreLife": lap,
        })
        rows.append({
            "Driver": "NOR",
            "Team": "McLaren",
            "LapNumber": lap,
            "LapTime": 95.5 + (lap * 0.02),
            "Position": 2,
            "Compound": "HARD",
            "Stint": 1,
            "TyreLife": lap,
        })
    return clean_laps(pd.DataFrame(rows))


def test_clean_laps_marks_valid(sample_laps: pd.DataFrame) -> None:
    assert "IsValid" in sample_laps.columns
    assert sample_laps["IsValid"].all()


def test_clean_laps_excludes_pit_laps() -> None:
    df = pd.DataFrame([
        {"Driver": "VER", "Team": "Red Bull Racing", "LapNumber": 1, "LapTime": 95.0, "Position": 1, "Compound": "SOFT", "Stint": 1, "PitInTime": False, "PitOutTime": False},
        {"Driver": "VER", "Team": "Red Bull Racing", "LapNumber": 2, "LapTime": 130.0, "Position": 1, "Compound": "SOFT", "Stint": 1, "PitInTime": True, "PitOutTime": False},
    ])
    cleaned = clean_laps(df)
    pit_lap = cleaned[cleaned["LapNumber"] == 2]
    assert not pit_lap["IsValid"].iloc[0]


def test_driver_avg_lap(sample_laps: pd.DataFrame) -> None:
    avg = driver_avg_lap(sample_laps)
    assert avg.index[0] == "VER"


def test_momentum_rankings(sample_laps: pd.DataFrame) -> None:
    rankings = compute_momentum_rankings(sample_laps, phase_laps=5)
    assert len(rankings) == 2
    assert "Momentum" in rankings.columns


def test_generate_stories(sample_laps: pd.DataFrame) -> None:
    stories = generate_race_stories(sample_laps)
    assert len(stories) >= 3
    assert any(s.category == "Momentum" for s in stories)


def test_consistency_order(sample_laps: pd.DataFrame) -> None:
    consistency = driver_consistency(sample_laps)
    assert len(consistency) == 2
