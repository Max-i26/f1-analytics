import pandas as pd

def load_data(path="data/bahrain_laps.csv"):
    return pd.read_csv(path)


# 1. Average lap time per driver
def driver_avg_lap(df):
    return df.groupby("Driver")["LapTime"].mean().sort_values()


# 2. Consistency (lower = more consistent)
def driver_consistency(df):
    return df.groupby("Driver")["LapTime"].std().sort_values()


# 3. Tire performance analysis
def tire_performance(df):
    return df.groupby(["Driver", "Compound"])["LapTime"].mean().reset_index()


# 4. Simple momentum (last half vs first half)
def driver_momentum(df):
    results = []

    for driver in df["Driver"].unique():
        d = df[df["Driver"] == driver].sort_values("LapNumber")

        mid = len(d) // 2
        first_half = d.iloc[:mid]["LapTime"].mean()
        second_half = d.iloc[mid:]["LapTime"].mean()

        momentum = first_half - second_half  # positive = improving

        results.append({
            "Driver": driver,
            "Momentum": momentum
        })

    return pd.DataFrame(results).sort_values("Momentum", ascending=False)


if __name__ == "__main__":
    df = load_data()

    print("\n🏎️ Avg Lap Time:")
    print(driver_avg_lap(df).head())

    print("\n🎯 Consistency:")
    print(driver_consistency(df).head())

    print("\n🔥 Momentum:")
    print(driver_momentum(df).head())