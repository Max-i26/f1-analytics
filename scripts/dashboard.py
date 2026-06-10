import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import seaborn as sns

plt.style.use("dark_background")

# -------------------------
# Load Data
# -------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "bahrain_laps.csv"

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()

# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="Bahrain GP 2024 Analytics",
    layout="wide"
)

st.title("🏎️ Bahrain Grand Prix 2024 Analytics")

# -------------------------
# Overview KPIs
# -------------------------
st.header("📊 Race Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Drivers", df["Driver"].nunique())
col2.metric("Teams", df["Team"].nunique())
col3.metric("Total Laps", int(df["LapNumber"].max()))

fastest_driver = (
    df.groupby("Driver")["LapTime"]
    .mean()
    .sort_values()
    .index[0]
)

col4.metric("Fastest Avg Pace", fastest_driver)

# -------------------------
# Team Pace
# -------------------------
st.header("🏁 Team Pace Comparison")

team_avg = df.groupby("Team")["LapTime"].mean().sort_values()

fig, ax = plt.subplots(figsize=(10, 5))
team_avg.plot(kind="bar", ax=ax)

ax.set_ylabel("Average Lap Time (s)")
ax.set_title("Average Team Pace")

st.pyplot(fig)

# -------------------------
# Position Evolution
# -------------------------
st.header("📈 Position Evolution")

fig2, ax2 = plt.subplots(figsize=(12, 8))

for driver in df["Driver"].unique():
    d = df[df["Driver"] == driver].sort_values("LapNumber")

    ax2.plot(
        d["LapNumber"],
        d["Position"],
        linewidth=1.5,
        label=driver
    )

ax2.invert_yaxis()
ax2.set_xlabel("Lap Number")
ax2.set_ylabel("Race Position")
ax2.set_title("Position Changes Throughout Bahrain GP 2024")

ax2.legend(bbox_to_anchor=(1.05, 1), loc="upper left", fontsize=8)

st.pyplot(fig2)

# -------------------------
# Driver Battle
# -------------------------
st.header("⚔️ Driver Battle")

drivers_list = sorted(df["Driver"].unique())

colA, colB = st.columns(2)

driver_a = colA.selectbox("Driver A", drivers_list, index=0)
driver_b = colB.selectbox("Driver B", drivers_list, index=1)

fig3, ax3 = plt.subplots(figsize=(12, 5))

d1 = df[df["Driver"] == driver_a].sort_values("LapNumber")
d2 = df[df["Driver"] == driver_b].sort_values("LapNumber")

ax3.plot(d1["LapNumber"], d1["LapTime"], label=driver_a)
ax3.plot(d2["LapNumber"], d2["LapTime"], label=driver_b)

ax3.set_title(f"{driver_a} vs {driver_b}")
ax3.set_xlabel("Lap Number")
ax3.set_ylabel("Lap Time (s)")
ax3.legend()

st.pyplot(fig3)

# -------------------------
# Momentum Engine
# -------------------------
st.header("🚀 Momentum Engine")

selected_driver = st.selectbox("Select Driver", drivers_list)

driver_df = df[df["Driver"] == selected_driver].sort_values("LapNumber").copy()

driver_df["RollingPace"] = driver_df["LapTime"].rolling(5, min_periods=1).mean()

driver_df["Momentum"] = driver_df["RollingPace"].shift(5) - driver_df["RollingPace"]

fig_mom, ax_mom = plt.subplots(figsize=(12, 5))

ax_mom.plot(driver_df["LapNumber"], driver_df["Momentum"], linewidth=2)
ax_mom.axhline(0, linestyle="--", alpha=0.5)

ax_mom.set_title(f"{selected_driver} Momentum Throughout Bahrain GP 2024")
ax_mom.set_xlabel("Lap Number")
ax_mom.set_ylabel("Momentum Score")

st.pyplot(fig_mom)

latest_momentum = driver_df["Momentum"].dropna()

if len(latest_momentum) > 0:
    current = latest_momentum.iloc[-1]

    if current > 0.3:
        st.success(f"{selected_driver} was gaining pace toward the end of the race.")
    elif current < -0.3:
        st.error(f"{selected_driver} was losing pace toward the end of the race.")
    else:
        st.info(f"{selected_driver} maintained relatively stable pace.")

# -------------------------
# Momentum Rankings
# -------------------------
st.header("🏆 Race Momentum Rankings")

momentum_results = []

for driver in drivers_list:

    d = df[df["Driver"] == driver].sort_values("LapNumber")

    if len(d) < 10:
        continue

    prev = d["LapTime"].iloc[-10:-5].mean()
    last = d["LapTime"].iloc[-5:].mean()

    momentum_results.append({
        "Driver": driver,
        "Momentum": round(prev - last, 3)
    })

momentum_df = pd.DataFrame(momentum_results).sort_values("Momentum", ascending=False)

st.dataframe(momentum_df, use_container_width=True)

# -------------------------
# Leaderboard
# -------------------------
st.subheader("🚀 Momentum Leaderboard")

fig_rank, ax_rank = plt.subplots(figsize=(10, 8))

sorted_momentum = momentum_df.sort_values("Momentum")

ax_rank.barh(sorted_momentum["Driver"], sorted_momentum["Momentum"])

ax_rank.set_title("Driver Momentum Rankings")
ax_rank.set_xlabel("Momentum Score")

st.pyplot(fig_rank)

# -------------------------
# Tire Strategy
# -------------------------
st.header("🛞 Tire Strategy Timeline")

compound_colors = {
    "SOFT": "red",
    "MEDIUM": "yellow",
    "HARD": "white"
}

strategy_df = (
    df.groupby(["Driver", "Stint", "Compound"])
    .agg(StartLap=("LapNumber", "min"), EndLap=("LapNumber", "max"))
    .reset_index()
)

fig4, ax4 = plt.subplots(figsize=(14, 10))

for i, driver in enumerate(strategy_df["Driver"].unique()):

    d = strategy_df[strategy_df["Driver"] == driver]

    for _, row in d.iterrows():

        ax4.barh(
            y=i,
            width=row["EndLap"] - row["StartLap"] + 1,
            left=row["StartLap"],
            height=0.6,
            color=compound_colors.get(row["Compound"], "gray")
        )

ax4.set_yticks(range(len(strategy_df["Driver"].unique())))
ax4.set_yticklabels(strategy_df["Driver"].unique())

ax4.set_xlabel("Lap Number")
ax4.set_title("Bahrain GP 2024 Tire Strategies")

st.pyplot(fig4)

# -------------------------
# Race Story Engine
# -------------------------
st.header("🧠 Race Story Engine")

best = momentum_df.iloc[0]
worst = momentum_df.iloc[-1]

st.success(f"🔥 Strongest Finisher: {best['Driver']} ({best['Momentum']:.3f})")
st.warning(f"📉 Biggest Fade: {worst['Driver']} ({worst['Momentum']:.3f})")

# -------------------------
# Heatmap
# -------------------------
st.header("🔥 Race Momentum Heatmap")

momentum_matrix = []

for driver in drivers_list:

    d = df[df["Driver"] == driver].sort_values("LapNumber").copy()

    d["RollingPace"] = d["LapTime"].rolling(5, min_periods=1).mean()
    d["Momentum"] = d["RollingPace"].shift(5) - d["RollingPace"]

    momentum_matrix.append(d["Momentum"].reset_index(drop=True))

heatmap_df = pd.DataFrame(momentum_matrix, index=drivers_list)

fig_heat, ax_heat = plt.subplots(figsize=(16, 8))

sns.heatmap(heatmap_df, cmap="RdYlGn", center=0, ax=ax_heat)

ax_heat.set_title("Race Momentum Heatmap")
ax_heat.set_xlabel("Lap Progression")
ax_heat.set_ylabel("Driver")

st.pyplot(fig_heat)

st.success("Dashboard Loaded Successfully ✔")