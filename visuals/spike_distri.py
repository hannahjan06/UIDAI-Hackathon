import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

weekly = pd.read_csv("weekly_metrics.csv")

plt.figure(figsize=(10,5))
sns.histplot(
    weekly["spike_factor"],
    bins=50,
    kde=True,
    color="green"
)

plt.axvline(
    x=3,
    color="red",
    linestyle="--",
    linewidth=2,
    label="Anomaly Threshold (3×)"
)

plt.title("Distribution of Enrolment Spike Factor (All India)")
plt.xlabel("Spike Factor")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.show()
