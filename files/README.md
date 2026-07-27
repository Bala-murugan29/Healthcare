# Digital Health Twin — Synthetic Dataset

Synthetic data generated to prototype/demo the Digital Health Twin system
(tracker ingestion → prediction → explainability → simulation). Fully
synthetic, seeded (`numpy` seed 42) for reproducibility — safe to use,
share, and regenerate with `generate_dataset.py`.

## Files

### 1. `user_profiles.csv` (150 rows)
One row per synthetic user — static/baseline attributes.
| Column | Description |
|---|---|
| user_id | Unique ID (U0001–U0150) |
| age, gender, height_cm | Demographics |
| weight_kg_baseline, bmi_baseline | Baseline body metrics |
| smoking_status | Never / Former / Current |
| alcohol_use | Non-drinker / Occasional / Regular |
| family_history_diabetes, family_history_heart_disease | 0/1 flags |
| baseline_activity_level | Sedentary / Lightly Active / Active / Very Active |
| primary_goal | User's stated health goal |
| signup_date | When the synthetic user joined |

### 2. `daily_health_metrics.csv` (13,500 rows = 150 users × 90 days)
Longitudinal wearable + lifestyle data, one row per user per day
(Jan 1 – Mar 31, 2026). Includes steps, heart rate, sleep, exercise,
calorie intake/burn, sugar intake, water intake, stress level, blood
pressure, and daily weight. About 50% of users have a built-in gradual
"drift" (improving or worsening trend) over the 90 days so the data
supports trend/change-detection use cases, not just static snapshots.

### 3. `risk_assessment.csv` (2,700 rows — every 5th day per user)
The explainability layer: a transparent, rule-based weighted-factor
risk score (0–100) computed from that day's metrics plus the user's
profile, with a `risk_category` (Low/Moderate/High) and
`top_contributing_factors` naming the specific drivers (e.g. "BMI
(18.4 pts); Low Activity (4.1 pts); Smoking (4.0 pts)") — deliberately
interpretable rather than a black-box output, so it doubles as ground
truth for training/evaluating an explainable model.

### 4. `lifestyle_simulation.csv` (600 rows = 150 users × 4 scenarios)
"What-if" simulations from each user's most recent snapshot, mirroring
the abstract's example (reducing sugar intake, adding a daily walk).
Scenarios: reduce sugar 30%, add a 20-min walk, improve sleep to 8
hours, and all three combined. Shows baseline vs. simulated risk score/
category and the score delta.

## Regenerating

```bash
python3 generate_dataset.py
```

Adjust `N_USERS`, `N_DAYS`, or the risk-factor weights in
`compute_risk()` at the top of the script to resize or recalibrate.

## Notes / limitations

- All values are synthetically generated with plausible physiological
  relationships (e.g. more steps → lower resting heart rate), not drawn
  from real patients or clinical data.
- The risk formula is illustrative — a simple, explainable weighted-sum
  model — meant as a stand-in for the project's actual prediction engine
  during prototyping/demo, not a validated clinical risk model.
