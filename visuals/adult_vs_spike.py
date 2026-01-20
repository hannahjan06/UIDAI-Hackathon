import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("weekly_metrics.csv")

district_metrics = (
    df.groupby("district")
    .agg({
        "spike_factor": "max",      
        "adult_ratio": "mean"       
    })
    .reset_index()
)

plt.figure(figsize=(10, 7))
sns.scatterplot(
    data=district_metrics,
    x="spike_factor",
    y="adult_ratio",
    color="blue",
    s=80,
    alpha=0.75
)

plt.axvline(3, color="red", linestyle="--", label="Spike Threshold (3x)")
plt.axhline(0.85, color="orange", linestyle="--", label="Adult Ratio Threshold (0.85)")

plt.title("Adult Enrollment Ratio vs Enrollment Spike Factor (District Level)")
plt.xlabel("Enrollment Spike Factor")
plt.ylabel("Adult Enrollment Ratio")

plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
