from app.utils import configure_page, get_race_data, render_header, render_sidebar_kpis
from src.analytics.momentum import (
    compute_driver_momentum_series,
    compute_momentum_heatmap,
    compute_momentum_rankings,
    momentum_verdict,
)
from src.viz.charts import momentum_chart, momentum_heatmap_chart, momentum_ranking_chart
import streamlit as st

configure_page("Momentum")

df = get_race_data()
render_sidebar_kpis(df)
render_header("🚀 Momentum Engine")

drivers = sorted(df["Driver"].unique())
selected = st.selectbox("Analyze driver momentum", drivers)

valid = df[df["IsValid"]] if "IsValid" in df.columns else df
driver_data = valid[valid["Driver"] == selected]
momentum_series = compute_driver_momentum_series(driver_data)

st.plotly_chart(momentum_chart(momentum_series, selected), use_container_width=True)

latest = momentum_series["Momentum"].dropna()
if not latest.empty:
    level, message = momentum_verdict(latest.iloc[-1])
    getattr(st, level)(f"**{selected}** {message}.")

st.subheader("Race Momentum Rankings")
momentum_df = compute_momentum_rankings(df)
st.dataframe(momentum_df, use_container_width=True, hide_index=True)

if not momentum_df.empty:
    st.plotly_chart(momentum_ranking_chart(momentum_df), use_container_width=True)

st.subheader("Race Momentum Heatmap")
heatmap = compute_momentum_heatmap(df)
st.plotly_chart(momentum_heatmap_chart(heatmap), use_container_width=True)
