from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from src.analytics.strategy import COMPOUND_COLORS
from src.viz.theme import apply_dark_layout, team_color


def team_pace_chart(team_avg: pd.Series) -> go.Figure:
    fig = go.Figure(
        go.Bar(
            x=team_avg.index,
            y=team_avg.values,
            marker_color=[team_color(t) for t in team_avg.index],
            hovertemplate="%{x}<br>Avg: %{y:.3f}s<extra></extra>",
        )
    )
    fig.update_layout(xaxis_title="Team", yaxis_title="Average Lap Time (s)")
    return apply_dark_layout(fig, "Average Team Pace")


def position_evolution_chart(df: pd.DataFrame, drivers: list[str] | None = None) -> go.Figure:
    fig = go.Figure()
    subset = df if not drivers else df[df["Driver"].isin(drivers)]

    for driver, group in subset.groupby("Driver"):
        ordered = group.sort_values("LapNumber")
        fig.add_trace(go.Scatter(
            x=ordered["LapNumber"],
            y=ordered["Position"],
            mode="lines",
            name=driver,
            hovertemplate=f"{driver}<br>Lap %{{x}}<br>P%{{y}}<extra></extra>",
        ))

    fig.update_yaxes(autorange="reversed", title="Race Position")
    fig.update_xaxes(title="Lap Number")
    return apply_dark_layout(fig, "Position Evolution", height=520)


def driver_battle_chart(
    df: pd.DataFrame,
    driver_a: str,
    driver_b: str,
) -> go.Figure:
    fig = go.Figure()
    for driver in (driver_a, driver_b):
        data = df[(df["Driver"] == driver) & (df["IsValid"])].sort_values("LapNumber")
        fig.add_trace(go.Scatter(
            x=data["LapNumber"],
            y=data["LapTime"],
            mode="lines+markers",
            name=driver,
            hovertemplate=f"{driver}<br>Lap %{{x}}<br>%{{y:.3f}}s<extra></extra>",
        ))

    fig.update_layout(xaxis_title="Lap Number", yaxis_title="Lap Time (s)")
    return apply_dark_layout(fig, f"{driver_a} vs {driver_b} — Lap Time Battle")


def momentum_chart(driver_df: pd.DataFrame, driver: str) -> go.Figure:
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=driver_df["LapNumber"],
        y=driver_df["Momentum"],
        mode="lines",
        line=dict(width=2.5, color="#e10600"),
        fill="tozeroy",
        fillcolor="rgba(225, 6, 0, 0.15)",
        name="Momentum",
    ))
    fig.add_hline(y=0, line_dash="dash", line_color="#666")
    fig.update_layout(xaxis_title="Lap Number", yaxis_title="Momentum Score")
    return apply_dark_layout(fig, f"{driver} — Momentum Profile")


def momentum_ranking_chart(momentum_df: pd.DataFrame) -> go.Figure:
    sorted_df = momentum_df.sort_values("Momentum")
    colors = [team_color(t) for t in sorted_df["Team"]]

    fig = go.Figure(go.Bar(
        x=sorted_df["Momentum"],
        y=sorted_df["Driver"],
        orientation="h",
        marker_color=colors,
        hovertemplate="%{y}<br>Momentum: %{x:+.3f}s<extra></extra>",
    ))
    fig.update_layout(xaxis_title="Momentum Score", yaxis_title="")
    return apply_dark_layout(fig, "Driver Momentum Rankings", height=600)


def strategy_timeline_chart(stint_df: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    drivers = list(stint_df["Driver"].unique())

    for idx, driver in enumerate(drivers):
        driver_stints = stint_df[stint_df["Driver"] == driver]
        for _, row in driver_stints.iterrows():
            fig.add_trace(go.Bar(
                x=[row["EndLap"] - row["StartLap"] + 1],
                y=[driver],
                base=row["StartLap"],
                orientation="h",
                marker_color=COMPOUND_COLORS.get(row["Compound"], "#888"),
                name=row["Compound"],
                showlegend=False,
                hovertemplate=(
                    f"{driver}<br>{row['Compound']}<br>"
                    f"Laps {int(row['StartLap'])}–{int(row['EndLap'])}<extra></extra>"
                ),
            ))

    fig.update_layout(barmode="overlay", xaxis_title="Lap Number", yaxis_title="")
    return apply_dark_layout(fig, "Tire Strategy Timeline", height=650)


def momentum_heatmap_chart(heatmap_df: pd.DataFrame) -> go.Figure:
    fig = px.imshow(
        heatmap_df,
        aspect="auto",
        color_continuous_scale="RdYlGn",
        zmin=-1.5,
        zmax=1.5,
        labels=dict(x="Lap Progression", y="Driver", color="Momentum"),
    )
    fig.update_layout(
        paper_bgcolor="#0e1117",
        plot_bgcolor="#1a1d24",
        font=dict(color="#fafafa"),
        height=600,
        title=dict(text="Race Momentum Heatmap", font=dict(color="#fafafa", size=18)),
    )
    return fig


def degradation_chart(degradation_df: pd.DataFrame) -> go.Figure:
    top = degradation_df.nsmallest(10, "DegradationPerLap")
    fig = go.Figure(go.Bar(
        x=top["DegradationPerLap"],
        y=top["Driver"] + " (" + top["Compound"] + " S" + top["Stint"].astype(str) + ")",
        orientation="h",
        marker_color="#e10600",
        hovertemplate="%{y}<br>%{x:.4f}s/lap<extra></extra>",
    ))
    fig.update_layout(xaxis_title="Degradation (s per tyre lap)", yaxis_title="")
    return apply_dark_layout(fig, "Best Tire Management (Lowest Degradation)", height=450)


def sector_radar_chart(sector_df: pd.DataFrame, drivers: list[str]) -> go.Figure:
    if sector_df.empty:
        return go.Figure()

    filtered = sector_df[sector_df["Driver"].isin(drivers)]
    fig = go.Figure()

    for driver in drivers:
        driver_data = filtered[filtered["Driver"] == driver]
        if driver_data.empty:
            continue
        fig.add_trace(go.Scatterpolar(
            r=driver_data["AvgTime"],
            theta=driver_data["Sector"],
            fill="toself",
            name=driver,
            opacity=0.6,
        ))

    fig.update_layout(
        polar=dict(
            bgcolor="#1a1d24",
            radialaxis=dict(visible=True, gridcolor="#2d3139"),
            angularaxis=dict(gridcolor="#2d3139"),
        ),
        paper_bgcolor="#0e1117",
        font=dict(color="#fafafa"),
        title=dict(text="Sector Comparison", font=dict(color="#fafafa")),
        height=480,
    )
    return fig
