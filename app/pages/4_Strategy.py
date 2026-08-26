from app.utils import configure_page, get_race_data, render_header, render_sidebar_kpis
from src.analytics.features import tire_performance
from src.analytics.strategy import (
    compute_stint_summary,
    compute_tire_degradation,
    detect_undercut_candidates,
)
from src.viz.charts import degradation_chart, strategy_timeline_chart
import streamlit as st

configure_page("Strategy")

df = get_race_data()
render_sidebar_kpis(df)
render_header("🛞 Tire Strategy Intelligence")

stint_df = compute_stint_summary(df)
st.plotly_chart(strategy_timeline_chart(stint_df), use_container_width=True)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Stint Summary")
    display = stint_df.copy()
    display["AvgPace"] = display["AvgPace"].round(3)
    st.dataframe(display, use_container_width=True, hide_index=True)

with col2:
    st.subheader("Tire Performance by Driver")
    tire_df = tire_performance(df)
    tire_df["AvgLapTime"] = tire_df["AvgLapTime"].round(3)
    st.dataframe(tire_df, use_container_width=True, hide_index=True)

st.subheader("Tire Degradation Analysis")
degradation_df = compute_tire_degradation(df)
if degradation_df.empty:
    st.info("Tyre life data not available. Run `python scripts/fetch_laps.py` to refresh the dataset.")
else:
    st.plotly_chart(degradation_chart(degradation_df), use_container_width=True)
    st.dataframe(degradation_df, use_container_width=True, hide_index=True)

st.subheader("Undercut Detection")
undercuts = detect_undercut_candidates(df)
if undercuts.empty:
    st.info("No clear undercut gains detected, or pit-out data is unavailable.")
else:
    st.dataframe(undercuts, use_container_width=True, hide_index=True)
