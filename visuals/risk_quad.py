import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

df = pd.read_csv("weekly_metrics.csv")
df['risk_flag'] = (
    (df['spike_factor'] > 3) &
    (df['adult_ratio'] > 0.85)
)

plt.figure(figsize=(8,6))

sns.scatterplot(
    data=df,
    x='spike_factor',
    y='adult_ratio',
    hue='risk_flag',
    palette={True: 'red', False: 'grey'},
    alpha=0.6
)

plt.axvline(3, color='black', linestyle='--')
plt.axhline(0.85, color='black', linestyle='--')

plt.xlabel('Enrollment Spike Factor')
plt.ylabel('Adult Enrollment Ratio')
plt.title('High-Risk District Identification')
plt.legend(title='Risk Flag')
plt.tight_layout()
plt.show()
print("\nFinal High-Risk Districts:")
print(
    risky[["district", "spike_factor", "adult_ratio", "update_enroll_ratio"]]
    .drop_duplicates()
)