import pandas as pd
import matplotlib.pyplot as plt

BIO_FILE = "india-data/india-bio.csv"
AGE_FILE = "india-data/india-age.csv"
DEMO_FILE = "india-data/india-demo.csv"

df_bio = pd.read_csv(BIO_FILE, low_memory=False)
df_age = pd.read_csv(AGE_FILE, low_memory=False)
df_demo = pd.read_csv(DEMO_FILE, low_memory=False)

print("Bio:", df_bio.shape)
print("Age:", df_age.shape)
print("Demo:", df_demo.shape)


for df in [df_bio, df_age, df_demo]:
    df.columns = df.columns.str.strip().str.lower()
    df['date'] = pd.to_datetime(df['date'], dayfirst=True, errors='coerce')


merged = df_age.merge(df_bio, on=['date','pincode','district','state'], how='outer')
merged = merged.merge(df_demo, on=['date','pincode','district','state'], how='outer')

num_cols = [
    'bio_age_5_17','bio_age_17_',
    'age_5_17','age_18_greater',
    'demo_age_5_17','demo_age_17_'
]
merged['state'] = (
    merged['state']
    .str.strip()
    .str.lower()
    .str.replace(r'\s+', ' ', regex=True)
)

merged['district'] = (
    merged['district']
    .str.strip()
    .str.lower()
    .str.replace(r'\s+', ' ', regex=True)
)


merged[num_cols] = merged[num_cols].fillna(0)
merged['week'] = merged['date'].dt.to_period('W')
weekly = (
    merged
    .groupby(['state','district','pincode','week'], as_index=False)
    .sum(numeric_only=True)
)
weekly = weekly[weekly['state'] != '100000']
weekly = weekly[weekly['district'] != '100000']
weekly = weekly[weekly['pincode'] != 100000]
weekly = weekly.reset_index(drop=True)
weekly = weekly.drop(columns=['age_0_5'], errors='ignore')

print(weekly.shape)
print(weekly.head())

weekly['total_enrollments'] = (
    weekly['bio_age_5_17'] + weekly['bio_age_17_']
)
weekly['total_updates'] = (weekly['demo_age_5_17'] +
    weekly['demo_age_17_'] +
    weekly['age_5_17'] +
    weekly['age_18_greater']
)
weekly['adult_ratio'] = (
    weekly['bio_age_17_'] /
    (weekly['total_enrollments'] + 1)
)
weekly['update_enroll_ratio'] = (
    weekly['total_updates'] /
    (weekly['total_enrollments'] + 1)
)

weekly = weekly.sort_values(['state', 'district', 'pincode', 'week'])

weekly['wow_enroll_growth'] = (
    weekly
    .groupby(['state', 'district', 'pincode'])['total_enrollments']
    .pct_change()
    .fillna(0)
)
district_baseline = (
    weekly
    .groupby('district')['total_enrollments']
    .mean()
)

weekly['spike_factor'] = (
    weekly['total_enrollments'] /
    (weekly['district'].map(district_baseline) + 1)
)
weekly[[
    'total_updates',
    'total_enrollments',
    'adult_ratio',
    'update_enroll_ratio',
    'spike_factor',
    'wow_enroll_growth'
]].describe()
print(weekly.head())


weekly['risk_flag'] = (
    (weekly['spike_factor'] > 3) &
    (weekly['adult_ratio'] > 0.85)
)
high_risk_districts = (
    weekly[weekly['risk_flag']]
    .groupby(['state', 'district'])
    .agg(
        risk_weeks=('week', 'count'),
        avg_spike=('spike_factor', 'mean'),
        avg_adult_ratio=('adult_ratio', 'mean')
    )
    .sort_values(by='risk_weeks', ascending=False)
)

high_risk_districts.to_csv("outputs/high_risk_districts.csv")

weekly.to_csv("../visuals/weekly_metrics.csv", index=False)
print("Saved weekly_metrics.csv")
