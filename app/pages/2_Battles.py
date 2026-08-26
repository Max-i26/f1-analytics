from app.utils import configure_page, get_race_data, render_header, render_sidebar_kpis
from src.viz.charts import driver_battle_chart, sector_radar_chart
from src.analytics.features import sector_strengths
import streamlit as st

configure_page("Battles")

df = get_race_data()
render_sidebar_kpis(df)
render_header("⚔️ Driver Battles")

drivers = sorted(df["Driver"].unique())

c1, c2 = st.columns(2)
driver_a = c1.selectbox("Driver A", drivers, index=0)
driver_b = c2.selectbox("Driver B", drivers, index=min(1, len(drivers) - 1))

st.plotly_chart(driver_battle_chart(df, driver_a, driver_b), use_container_width=True)

team_a = df[df["Driver"] == driver_a]["Team"].iloc[0]
team_b = df[df["Driver"] == driver_b]["Team"].iloc[0]

info1, info2, info3 = st.columns(3)
valid = df[df["IsValid"]] if "IsValid" in df.columns else df

a_pace = valid[valid["Driver"] == driver_a]["LapTime"].mean()
b_pace = valid[valid["Driver"] == driver_b]["LapTime"].mean()
gap = a_pace - b_pace

info1.metric(f"{driver_a} avg pace", f"{a_pace:.3f}s")
info2.metric(f"{driver_b} avg pace", f"{b_pace:.3f}s")
info3.metric("Pace gap (A − B)", f"{gap:+.3f}s")

if gap < 0:
    st.success(f"**{driver_a}** ({team_a}) was faster on average by {abs(gap):.3f}s per lap.")
elif gap > 0:
    st.success(f"**{driver_b}** ({team_b}) was faster on average by {abs(gap):.3f}s per lap.")
else:
    st.info("Both drivers were evenly matched on average pace.")

st.subheader("Sector Comparison")
sector_df = sector_strengths(df)
if sector_df.empty:
    st.warning("Sector data not available. Re-fetch data with: `python scripts/fetch_laps.py`")
else:
    st.plotly_chart(
        sector_radar_chart(sector_df, [driver_a, driver_b]),
        use_container_width=True,
    )
