import pandas as pd


df = pd.read_csv("../visuals/weekly_metrics.csv")


df = df[df["total_enrollments"] >= 10]


df["risk_flag"] = (
    (df["spike_factor"] >= 3) &
    (
        (df["adult_ratio"] >= 0.85) |
        (df["update_enroll_ratio"] <= 0.3)
    )
)


high_risk = df[df["risk_flag"]]


district_risk = (
    high_risk
    .groupby(["state", "district"])
    .agg(
        avg_spike_factor=("spike_factor", "mean"),
        max_spike_factor=("spike_factor", "max"),
        avg_adult_ratio=("adult_ratio", "mean"),
        avg_update_ratio=("update_enroll_ratio", "mean"),
        weeks_flagged=("week", "nunique")
    )
    .reset_index()
    .sort_values(by="avg_spike_factor", ascending=False)
)


district_risk.to_csv("high_risk_districts.csv", index=False)

print("High-risk district list:")
print(district_risk.head(10))
