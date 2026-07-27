"""
Synthetic dataset generator for the "Digital Health Twin" project.

Produces four linked CSV tables that mirror the system described in the
project abstract:
  1. user_profiles.csv        - static demographic / baseline attributes
  2. daily_health_metrics.csv - longitudinal wearable + lifestyle data
  3. risk_assessment.csv      - explainable daily risk score + drivers
  4. lifestyle_simulation.csv - "what-if" simulation scenarios per user

The risk score is produced by a transparent, human-readable weighted
formula (not a black box), so every record can be traced back to the
specific habits/behaviors that drove it -- matching the "Transparency
and Explainability" pillar of the project.
"""

import numpy as np
import pandas as pd
from datetime import date, timedelta

rng = np.random.default_rng(42)

N_USERS = 150
N_DAYS = 90
START_DATE = date(2026, 1, 1)

# ---------------------------------------------------------------------
# 1. USER PROFILES
# ---------------------------------------------------------------------
user_ids = [f"U{str(i).zfill(4)}" for i in range(1, N_USERS + 1)]

age = rng.integers(18, 75, N_USERS)
gender = rng.choice(["Male", "Female", "Other"], N_USERS, p=[0.48, 0.48, 0.04])
height_cm = np.where(
    gender == "Male",
    rng.normal(175, 7, N_USERS),
    rng.normal(162, 6, N_USERS),
).round(1)
baseline_bmi_seed = rng.normal(25, 4.5, N_USERS).clip(16, 42)
weight_kg = (baseline_bmi_seed * (height_cm / 100) ** 2).round(1)
bmi = (weight_kg / (height_cm / 100) ** 2).round(1)

smoking_status = rng.choice(
    ["Never", "Former", "Current"], N_USERS, p=[0.65, 0.20, 0.15]
)
alcohol_use = rng.choice(
    ["Non-drinker", "Occasional", "Regular"], N_USERS, p=[0.30, 0.50, 0.20]
)
family_history_diabetes = rng.choice([0, 1], N_USERS, p=[0.7, 0.3])
family_history_heart_disease = rng.choice([0, 1], N_USERS, p=[0.75, 0.25])
baseline_activity_level = rng.choice(
    ["Sedentary", "Lightly Active", "Active", "Very Active"],
    N_USERS,
    p=[0.30, 0.35, 0.25, 0.10],
)
primary_goal = rng.choice(
    [
        "Weight Management",
        "Improve Cardiovascular Health",
        "Better Sleep",
        "Reduce Stress",
        "General Wellness",
        "Diabetes Risk Reduction",
    ],
    N_USERS,
)
signup_date = [
    START_DATE - timedelta(days=int(d)) for d in rng.integers(30, 400, N_USERS)
]

user_profiles = pd.DataFrame(
    {
        "user_id": user_ids,
        "age": age,
        "gender": gender,
        "height_cm": height_cm,
        "weight_kg_baseline": weight_kg,
        "bmi_baseline": bmi,
        "smoking_status": smoking_status,
        "alcohol_use": alcohol_use,
        "family_history_diabetes": family_history_diabetes,
        "family_history_heart_disease": family_history_heart_disease,
        "baseline_activity_level": baseline_activity_level,
        "primary_goal": primary_goal,
        "signup_date": signup_date,
    }
)

# ---------------------------------------------------------------------
# 2. DAILY HEALTH METRICS (longitudinal, one row per user per day)
# ---------------------------------------------------------------------
activity_step_base = {
    "Sedentary": 3500,
    "Lightly Active": 6500,
    "Active": 9500,
    "Very Active": 13000,
}

rows = []
for idx, uid in enumerate(user_ids):
    act_level = baseline_activity_level[idx]
    step_mean = activity_step_base[act_level]
    smoker = smoking_status[idx] == "Current"
    base_weight = weight_kg[idx]
    base_stress = rng.uniform(2, 6)

    drift = rng.choice([-1, 0, 1], p=[0.25, 0.5, 0.25])

    for day_offset in range(N_DAYS):
        d = START_DATE + timedelta(days=day_offset)
        drift_factor = drift * (day_offset / N_DAYS)

        steps = max(500, rng.normal(step_mean * (1 - 0.15 * drift_factor), 1500))
        exercise_minutes = max(
            0, rng.normal(20 + steps / 500 * (1 - drift_factor), 12)
        )
        resting_hr = np.clip(
            rng.normal(72 - 6 * (steps / 10000) + 5 * smoker + 4 * drift_factor, 4),
            45,
            110,
        )
        avg_hr = resting_hr + rng.uniform(8, 25)
        sleep_hours = np.clip(
            rng.normal(7 - 0.6 * drift_factor - 0.3 * (base_stress / 10), 1.1), 3, 10
        )
        sleep_quality = np.clip(
            rng.normal(75 - 8 * drift_factor + 3 * (sleep_hours - 7), 10), 20, 100
        )
        stress_level = np.clip(
            rng.normal(base_stress + 1.5 * drift_factor, 1.3), 0, 10
        )
        sugar_intake_g = max(
            0, rng.normal(55 + 15 * drift_factor + 10 * smoker, 20)
        )
        calories_intake = max(
            1100, rng.normal(2100 + 8 * sugar_intake_g - 50 * drift_factor, 250)
        )
        calories_burned = max(
            1200, rng.normal(1700 + steps * 0.045 + exercise_minutes * 6, 200)
        )
        water_intake_ml = max(300, rng.normal(2000 - 15 * stress_level, 400))
        systolic_bp = np.clip(
            rng.normal(
                115 + 0.25 * (bmi[idx] - 22) + 6 * drift_factor + 4 * smoker, 8
            ),
            90,
            180,
        )
        diastolic_bp = np.clip(systolic_bp - rng.uniform(30, 45), 55, 120)
        weight_today = max(
            35, base_weight + drift_factor * rng.uniform(0.5, 3) + rng.normal(0, 0.4)
        )

        rows.append(
            {
                "user_id": uid,
                "date": d,
                "steps": int(steps),
                "resting_heart_rate": round(resting_hr, 1),
                "avg_heart_rate": round(avg_hr, 1),
                "sleep_hours": round(sleep_hours, 2),
                "sleep_quality_score": round(sleep_quality, 1),
                "exercise_minutes": round(exercise_minutes, 1),
                "calories_intake": int(calories_intake),
                "calories_burned": int(calories_burned),
                "sugar_intake_g": round(sugar_intake_g, 1),
                "water_intake_ml": int(water_intake_ml),
                "stress_level": round(stress_level, 1),
                "systolic_bp": round(systolic_bp, 1),
                "diastolic_bp": round(diastolic_bp, 1),
                "weight_kg": round(weight_today, 1),
            }
        )

daily_metrics = pd.DataFrame(rows)

# ---------------------------------------------------------------------
# 3. EXPLAINABLE RISK ASSESSMENT
#    Transparent weighted-factor formula -> score 0-100 + named drivers
# ---------------------------------------------------------------------
profile_lookup = user_profiles.set_index("user_id")


def compute_risk(row):
    uid = row["user_id"]
    p = profile_lookup.loc[uid]
    factors = {}

    factors["Age"] = max(0, (p["age"] - 30)) * 0.35
    factors["BMI"] = max(0, (row["weight_kg"] / (p["height_cm"] / 100) ** 2 - 24)) * 2.2
    factors["Smoking"] = 12 if p["smoking_status"] == "Current" else (4 if p["smoking_status"] == "Former" else 0)
    factors["Family History"] = 6 * p["family_history_diabetes"] + 6 * p["family_history_heart_disease"]
    factors["Low Activity"] = max(0, (7000 - row["steps"]) / 1000) * 1.8
    factors["Poor Sleep"] = max(0, (7 - row["sleep_hours"])) * 2.5 + max(0, (70 - row["sleep_quality_score"])) * 0.15
    factors["High Stress"] = row["stress_level"] * 2.0
    factors["Sugar Intake"] = max(0, (row["sugar_intake_g"] - 40)) * 0.4
    factors["Elevated Blood Pressure"] = max(0, (row["systolic_bp"] - 120)) * 0.5

    raw_score = sum(factors.values())
    score = 100 * (1 - np.exp(-raw_score / 55))
    score = round(min(max(score, 1), 99), 1)

    top_factors = sorted(factors.items(), key=lambda x: x[1], reverse=True)[:3]
    top_factors = [f"{name} ({val:.1f} pts)" for name, val in top_factors if val > 0]
    if not top_factors:
        top_factors = ["No significant risk drivers identified"]

    if score < 30:
        category = "Low"
    elif score < 60:
        category = "Moderate"
    else:
        category = "High"

    return pd.Series(
        {
            "risk_score": score,
            "risk_category": category,
            "top_contributing_factors": "; ".join(top_factors),
        }
    )


snapshot_days = daily_metrics["date"].drop_duplicates().sort_values()
snapshot_dates = set(snapshot_days.iloc[::5])
snap = daily_metrics[daily_metrics["date"].isin(snapshot_dates)].copy()
risk_cols = snap.apply(compute_risk, axis=1)
risk_assessment = pd.concat(
    [snap[["user_id", "date", "steps", "sleep_hours", "stress_level", "sugar_intake_g", "systolic_bp"]], risk_cols],
    axis=1,
)

# ---------------------------------------------------------------------
# 4. LIFESTYLE "WHAT-IF" SIMULATIONS
#    Mirrors the abstract's example: reduce sugar / add a daily walk
# ---------------------------------------------------------------------
latest_snapshot = (
    daily_metrics.sort_values("date").groupby("user_id").tail(1).reset_index(drop=True)
)

scenarios = [
    ("Reduce sugar intake by 30%", lambda r: {**r, "sugar_intake_g": r["sugar_intake_g"] * 0.7}),
    ("Add 20-minute daily walk", lambda r: {**r, "steps": r["steps"] + 2500, "exercise_minutes": r["exercise_minutes"] + 20}),
    ("Improve sleep to 8 hours", lambda r: {**r, "sleep_hours": 8.0, "sleep_quality_score": min(100, r["sleep_quality_score"] + 10)}),
    ("Combined: diet + exercise + sleep", lambda r: {
        **r,
        "sugar_intake_g": r["sugar_intake_g"] * 0.7,
        "steps": r["steps"] + 2500,
        "exercise_minutes": r["exercise_minutes"] + 20,
        "sleep_hours": 8.0,
        "sleep_quality_score": min(100, r["sleep_quality_score"] + 10),
    }),
]

sim_rows = []
for _, row in latest_snapshot.iterrows():
    baseline = compute_risk(row)
    for name, transform in scenarios:
        modified = transform(row.to_dict())
        modified_series = pd.Series(modified)
        simulated = compute_risk(modified_series)
        sim_rows.append(
            {
                "user_id": row["user_id"],
                "baseline_date": row["date"],
                "scenario": name,
                "baseline_risk_score": baseline["risk_score"],
                "baseline_risk_category": baseline["risk_category"],
                "simulated_risk_score": simulated["risk_score"],
                "simulated_risk_category": simulated["risk_category"],
                "risk_score_change": round(simulated["risk_score"] - baseline["risk_score"], 1),
                "explanation": (
                    f"Adjusting behavior ({name.lower()}) shifts key drivers; "
                    f"baseline top factors: {baseline['top_contributing_factors']}"
                ),
            }
        )

lifestyle_simulation = pd.DataFrame(sim_rows)

# ---------------------------------------------------------------------
# WRITE OUTPUTS
# ---------------------------------------------------------------------
user_profiles.to_csv("user_profiles.csv", index=False)
daily_metrics.to_csv("daily_health_metrics.csv", index=False)
risk_assessment.to_csv("risk_assessment.csv", index=False)
lifestyle_simulation.to_csv("lifestyle_simulation.csv", index=False)

print("user_profiles:", user_profiles.shape)
print("daily_health_metrics:", daily_metrics.shape)
print("risk_assessment:", risk_assessment.shape)
print("lifestyle_simulation:", lifestyle_simulation.shape)
