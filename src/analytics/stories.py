from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from src.analytics.features import driver_consistency, driver_position_gain, sector_strengths
from src.analytics.momentum import compute_momentum_rankings
from src.analytics.strategy import compute_tire_degradation, detect_undercut_candidates


@dataclass
class RaceStory:
    category: str
    title: str
    detail: str
    icon: str


def generate_race_stories(df: pd.DataFrame) -> list[RaceStory]:
    stories: list[RaceStory] = []
    momentum = compute_momentum_rankings(df)

    if not momentum.empty:
        best = momentum.iloc[0]
        worst = momentum.iloc[-1]
        stories.append(RaceStory(
            category="Momentum",
            title="Strongest Finisher",
            detail=f"{best['Driver']} ({best['Team']}) gained {best['Momentum']:+.3f}s momentum in the final phase.",
            icon="🔥",
        ))
        stories.append(RaceStory(
            category="Momentum",
            title="Biggest Performance Fade",
            detail=f"{worst['Driver']} ({worst['Team']}) faded {worst['Momentum']:+.3f}s in the closing stint.",
            icon="📉",
        ))

    consistency = driver_consistency(df)
    if not consistency.empty:
        most_consistent = consistency.index[0]
        stories.append(RaceStory(
            category="Consistency",
            title="Most Consistent Driver",
            detail=f"{most_consistent} posted the lowest lap-time variance ({consistency.iloc[0]:.3f}s std dev).",
            icon="🎯",
        ))

    positions = driver_position_gain(df)
    if not positions.empty:
        climber = positions.iloc[0]
        if climber["PositionGain"] > 0:
            stories.append(RaceStory(
                category="Racecraft",
                title="Biggest Climber",
                detail=(
                    f"{climber['Driver']} gained {climber['PositionGain']} positions "
                    f"(P{climber['StartPosition']} → P{climber['FinishPosition']})."
                ),
                icon="📈",
            ))

    degradation = compute_tire_degradation(df)
    if not degradation.empty:
        best_tire = degradation.iloc[0]
        stories.append(RaceStory(
            category="Strategy",
            title="Best Tire Management",
            detail=(
                f"{best_tire['Driver']} on {best_tire['Compound']} stint {int(best_tire['Stint'])} "
                f"degraded only {best_tire['DegradationPerLap']:.4f}s per tyre lap."
            ),
            icon="🛞",
        ))

    undercuts = detect_undercut_candidates(df)
    if not undercuts.empty:
        top = undercuts.iloc[0]
        stories.append(RaceStory(
            category="Strategy",
            title="Successful Undercut",
            detail=(
                f"{top['Driver']} gained {top['PositionsGained']} position(s) "
                f"after pitting on lap {top['PitLap']}."
            ),
            icon="⚡",
        ))

    sectors = sector_strengths(df)
    if not sectors.empty:
        for sector in sectors["Sector"].unique():
            leader = sectors[sectors["Sector"] == sector].sort_values("Rank").iloc[0]
            stories.append(RaceStory(
                category="Sectors",
                title=f"{sector} Specialist",
                detail=f"{leader['Driver']} led {sector} with {leader['AvgTime']:.3f}s average.",
                icon="🏁",
            ))

    finish_order = (
        df.sort_values("LapNumber")
        .groupby("Driver")
        .last()[["Position", "Team"]]
        .sort_values("Position")
    )
    if not finish_order.empty:
        winner = finish_order.index[0]
        team = finish_order.loc[winner, "Team"]
        stories.append(RaceStory(
            category="Summary",
            title="Race Winner",
            detail=f"{winner} ({team}) finished P{int(finish_order.loc[winner, 'Position'])}.",
            icon="🏆",
        ))

    return stories
