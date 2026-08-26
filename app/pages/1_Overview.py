from app.utils import configure_page, get_race_data, render_header, render_sidebar_kpis
from src.analytics.features import driver_avg_lap, driver_consistency, driver_position_gain
from src.data.loader import get_race_summary
from src.viz.charts import position_evolution_chart, team_pace_chart
import pandas as pd
import streamlit as st

configure_page("Overview")

df = get_race_data()
render_sidebar_kpis(df)
render_header("📊 Race Overview")

summary = get_race_summary(df)
valid = df[df["IsValid"]] if "IsValid" in df.columns else df

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Drivers", summary["drivers"])
c2.metric("Teams", summary["teams"])
c3.metric("Total Laps", summary["total_laps"])
c4.metric("Valid Laps", summary["valid_laps"])
c5.metric("Fastest Avg Pace", summary["fastest_avg_pace"])

st.subheader("Team Pace Comparison")
team_avg = valid.groupby("Team")["LapTime"].mean().sort_values()
st.plotly_chart(team_pace_chart(team_avg), use_container_width=True)

st.subheader("Position Evolution")
highlight = st.multiselect(
    "Highlight drivers",
    options=sorted(df["Driver"].unique()),
    default=list(driver_avg_lap(df).head(8).index),
)
st.plotly_chart(position_evolution_chart(df, drivers=highlight or None), use_container_width=True)

col_a, col_b = st.columns(2)

with col_a:
    st.subheader("Driver Average Pace")
    avg_df = driver_avg_lap(df).reset_index()
    avg_df.columns = ["Driver", "Avg Lap Time (s)"]
    st.dataframe(avg_df, use_container_width=True, hide_index=True)

with col_b:
    st.subheader("Driver Consistency")
    cons_df = driver_consistency(df).reset_index()
    cons_df.columns = ["Driver", "Std Dev (s)"]
    st.dataframe(cons_df, use_container_width=True, hide_index=True)

st.subheader("Position Changes")
pos_df = driver_position_gain(df)
st.dataframe(pos_df, use_container_width=True, hide_index=True)
