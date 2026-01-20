import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set(style="whitegrid")

weekly = pd.read_csv("weekly_metrics.csv")
sample_district = weekly['district'].iloc[0]

trend = (
    weekly[weekly['district'] == sample_district]
    .groupby('week', as_index=False)['total_enrollments']
    .sum()
    .sort_values('week')
)

trend['week'] = trend['week'].astype(str)
plt.figure(figsize=(10,5))
sns.lineplot(
    data=trend,
    x='week',
    y='total_enrollments',
    color='#E56717',   
    linewidth=2.5,
    marker='o'
)

plt.title(f"Weekly Enrollment Trend – {sample_district}", fontsize=13)
plt.xlabel("Week")
plt.ylabel("Total Enrollments")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()
