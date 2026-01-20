

import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("weekly_metrics.csv")
df = df[df["total_enrollments"] >= 10]

df["risk_flag"] = (
    (df["spike_factor"] >= 3) &
    (df["update_enroll_ratio"] <= 0.3)
)

plt.figure(figsize=(9, 6))


plt.scatter(
    df["update_enroll_ratio"],
    df["spike_factor"],
    alpha=0.4,
    color="grey",
    label="All Districts"
)


high_risk = df[df["risk_flag"] == True]
plt.scatter(
    high_risk["update_enroll_ratio"],
    high_risk["spike_factor"],
    color="red",
    alpha=0.8,
    label="High-Risk Districts"
)



plt.axvline(
    0.3,
    color="orange",
    linestyle="--",
    linewidth=2,
    label="Low Update Ratio (0.3)"
)

plt.axhline(
    3,
    color="black",
    linestyle="--",
    linewidth=2,
    label="Spike Threshold (3×)"
)


plt.xlabel("Update-to-Enrollment Ratio")
plt.ylabel("Enrollment Spike Factor")
plt.title("Follow-through vs Enrollment Spikes")

plt.legend()
plt.tight_layout()
plt.show()
print("\nHigh-Risk Districts (Low Follow-through):")
print(
    high_risk[["district", "spike_factor", "update_enroll_ratio"]]
    .drop_duplicates()
    .sort_values(by="spike_factor", ascending=False)
)