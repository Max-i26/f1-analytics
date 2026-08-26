from __future__ import annotations

import plotly.graph_objects as go

from src.config import load_config

TEAM_COLORS: dict[str, str] = {
    "Red Bull Racing": "#3671C6",
    "Ferrari": "#E8002D",
    "Mercedes": "#27F4D2",
    "McLaren": "#FF8000",
    "Aston Martin": "#229971",
    "Alpine": "#0093CC",
    "Williams": "#64C4FF",
    "RB": "#6692FF",
    "Sauber": "#52E252",
    "Haas F1 Team": "#B6BABD",
}


def _ui_theme() -> dict:
    return load_config()["ui"]["theme"]


def apply_dark_layout(fig: go.Figure, title: str, height: int = 450) -> go.Figure:
    theme = _ui_theme()
    fig.update_layout(
        title=dict(text=title, font=dict(color=theme["text"], size=18)),
        paper_bgcolor=theme["background"],
        plot_bgcolor=theme["surface"],
        font=dict(color=theme["text"]),
        height=height,
        margin=dict(l=40, r=40, t=60, b=40),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color=theme["text"])),
        xaxis=dict(gridcolor=theme["grid"], zerolinecolor=theme["grid"]),
        yaxis=dict(gridcolor=theme["grid"], zerolinecolor=theme["grid"]),
    )
    return fig


def team_color(team: str) -> str:
    return TEAM_COLORS.get(team, "#888888")
