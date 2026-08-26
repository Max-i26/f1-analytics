"""Shared bootstrap and UI helpers for the Streamlit app."""

from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.config import get_race_meta, load_config  # noqa: E402
from src.data.loader import get_race_summary, load_processed_race  # noqa: E402


def configure_page(subtitle: str = "") -> None:
    config = load_config()
    meta = get_race_meta()
    title = config["ui"]["page_title"]
    if subtitle:
        title = f"{title} | {subtitle}"

    st.set_page_config(
        page_title=title,
        page_icon="🏎️",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    _inject_theme()


def _inject_theme() -> None:
    css_path = Path(__file__).parent / "styles.css"
    if css_path.exists():
        st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


def render_header(title: str, subtitle: str = "") -> None:
    meta = get_race_meta()
    st.markdown(f"# {title}")
    st.caption(f"**{meta['display_name']}** — F1 Intelligence Platform")
    if subtitle:
        st.markdown(subtitle)


@st.cache_data(show_spinner=False)
def get_race_data() -> "pd.DataFrame":
    import pandas as pd  # noqa: WPS433

    return load_processed_race(valid_only=False)


def render_sidebar_kpis(df: "pd.DataFrame") -> None:
    summary = get_race_summary(df)
    with st.sidebar:
        st.markdown("### Race Snapshot")
        st.metric("Drivers", summary["drivers"])
        st.metric("Teams", summary["teams"])
        st.metric("Race Laps", summary["total_laps"])
        st.metric("Valid Laps", summary["valid_laps"])
        st.metric("Fastest Avg Pace", summary["fastest_avg_pace"])
        st.divider()
        st.markdown("**Navigate** using the sidebar pages above.")
