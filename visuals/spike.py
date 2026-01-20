import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set(style="whitegrid")

weekly = pd.read_csv("weekly_metrics.csv")

top_spikes = (
    weekly
    .sort_values('spike_factor', ascending=False)
    .head(15)
)

plt.figure(figsize=(15,5))
sns.barplot(
    data=top_spikes,
    x='district',
    y='spike_factor',
    hue='district',
    dodge=False,
    errorbar=None
)

plt.title("Top 12 Enrolment Spikes (by Spike Factor)")
plt.xlabel("District")
plt.ylabel("Spike Factor")
plt.tight_layout()
plt.show()

