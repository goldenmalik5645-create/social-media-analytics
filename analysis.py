"""SocialLens: descriptive analysis of the synthetic demonstration CSV.
The included data is synthetic and must not be described as real survey data.
Run: python -m pip install pandas matplotlib && python analysis.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DATA = BASE / "data" / "sample_survey.csv"
OUT = BASE / "output"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
required = {"age_group", "daily_hours", "sleep_hours", "stress_score"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"CSV is missing required columns: {sorted(missing)}")

for col in ["daily_hours", "sleep_hours", "stress_score"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("DEMO DATA ONLY — synthetic records, not real survey responses.\n")
print("Rows:", len(df))
print("\nSummary by age group:")
summary = df.groupby("age_group").agg(
    respondents=("age_group", "size"),
    average_daily_hours=("daily_hours", "mean"),
    average_sleep_hours=("sleep_hours", "mean"),
    average_stress_score=("stress_score", "mean"),
).round(2)
print(summary.to_string())

print("\nPrimary purposes (%):")
print((pd.crosstab(df["age_group"], df["primary_purpose"], normalize="index") * 100).round(1))

fig, ax = plt.subplots(figsize=(8, 5))
summary["average_daily_hours"].plot(kind="bar", ax=ax, color="#4263eb")
ax.set_title("Average Daily Social Media Use — Synthetic Demo")
ax.set_xlabel("Age group")
ax.set_ylabel("Hours per day")
ax.tick_params(axis="x", rotation=0)
fig.tight_layout()
fig.savefig(OUT / "daily_usage_by_generation.png", dpi=160)
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
summary[["average_sleep_hours", "average_stress_score"]].plot(kind="bar", ax=ax)
ax.set_title("Sleep and Stress — Synthetic Demo")
ax.set_xlabel("Age group")
ax.set_ylabel("Average score / hours")
ax.tick_params(axis="x", rotation=0)
fig.tight_layout()
fig.savefig(OUT / "sleep_stress_by_generation.png", dpi=160)
plt.close(fig)

summary.to_csv(OUT / "group_summary.csv")
print(f"\nSaved tables and charts to: {OUT}")
