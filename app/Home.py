from app.utils import configure_page, get_race_data, render_header, render_sidebar_kpis
from src.analytics.features import driver_avg_lap
from src.analytics.momentum import compute_momentum_rankings
from src.config import get_race_meta
from src.viz.charts import momentum_ranking_chart, position_evolution_chart, team_pace_chart
import streamlit as st

configure_page("Home")

df = get_race_data()
render_sidebar_kpis(df)
meta = get_race_meta()

render_header(
    "🏎️ F1 Analytics Intelligence",
    "Netflix-style race intelligence — momentum, strategy, and storytelling.",
)

st.markdown(
    """
<div class="hero-banner">
  <h2>Race Intelligence Platform</h2>
  <p>Transform raw telemetry into momentum insights, strategy analysis, and automated race narratives.</p>
</div>
""",
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns(3)
col1.info("📊 **Overview** — KPIs, team pace, position evolution")
col2.info("🚀 **Momentum** — Rolling pace trends & heatmaps")
col3.info("🧠 **Race Story** — Auto-generated insights")

st.header("Quick Race Summary")

valid = df[df["IsValid"]] if "IsValid" in df.columns else df
team_avg = valid.groupby("Team")["LapTime"].mean().sort_values()
momentum_df = compute_momentum_rankings(df)

c1, c2 = st.columns(2)

with c1:
    st.plotly_chart(team_pace_chart(team_avg), use_container_width=True)

with c2:
    if not momentum_df.empty:
        st.plotly_chart(momentum_ranking_chart(momentum_df.head(10)), use_container_width=True)

st.plotly_chart(
    position_evolution_chart(df, drivers=list(driver_avg_lap(df).head(8).index)),
    use_container_width=True,
)

st.success(f"✅ {meta['display_name']} data loaded — use the sidebar to explore all modules.")
