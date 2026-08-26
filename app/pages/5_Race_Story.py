from app.utils import configure_page, get_race_data, render_header, render_sidebar_kpis
from src.analytics.stories import generate_race_stories
import streamlit as st

configure_page("Race Story")

df = get_race_data()
render_sidebar_kpis(df)
render_header("🧠 Race Story Engine")

st.markdown(
    "Automated narrative insights generated from momentum, consistency, "
    "strategy, and sector analytics."
)

stories = generate_race_stories(df)

categories = sorted({story.category for story in stories})
selected_category = st.selectbox("Filter by category", ["All"] + categories)

filtered = stories if selected_category == "All" else [s for s in stories if s.category == selected_category]

for story in filtered:
    st.markdown(
        f"""
<div class="story-card">
  <h4>{story.icon} {story.title} <span style="color:#e10600;font-size:0.8rem">[{story.category}]</span></h4>
  <p>{story.detail}</p>
</div>
""",
        unsafe_allow_html=True,
    )

st.subheader("Full Race Narrative")
narrative = " ".join(f"{s.title}: {s.detail}" for s in stories[:6])
st.markdown(narrative)

st.download_button(
    label="Download Race Report",
    data="\n\n".join(f"{s.icon} {s.title}\n{s.detail}" for s in stories),
    file_name="race_report.txt",
    mime="text/plain",
)
