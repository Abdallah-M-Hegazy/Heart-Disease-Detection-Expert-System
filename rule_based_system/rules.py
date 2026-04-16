"""
rules.py — Heart Disease Expert System Rules Reference

This file documents all 12 clinical rules used in expert_system.py.
Each rule maps a patient indicator to a heart disease risk factor.

A patient is classified as HIGH RISK if risk_score >= 4.

Note on target encoding:
    In this dataset — target=0 means HAS disease, target=1 means NO disease.
"""

RULES = [
    {
        "id": 1,
        "name": "rule_age",
        "condition": "age > 55",
        "indicator": "Age risk factor",
        "description": "Patients older than 55 have a significantly higher risk of heart disease."
    },
    {
        "id": 2,
        "name": "rule_cholesterol",
        "condition": "chol > 240",
        "indicator": "High cholesterol",
        "description": "Cholesterol above 240 mg/dl is classified as high and increases arterial plaque risk."
    },
    {
        "id": 3,
        "name": "rule_blood_pressure",
        "condition": "trestbps > 140",
        "indicator": "Hypertension",
        "description": "Resting blood pressure above 140 mmHg indicates hypertension, a major cardiac risk."
    },
    {
        "id": 4,
        "name": "rule_low_heart_rate",
        "condition": "thalach < 120",
        "indicator": "Low max heart rate",
        "description": "Maximum heart rate below 120 bpm may indicate reduced cardiac output capacity."
    },
    {
        "id": 5,
        "name": "rule_oldpeak",
        "condition": "oldpeak > 2",
        "indicator": "ST depression",
        "description": "ST depression (oldpeak) above 2 indicates myocardial ischemia during exercise."
    },
    {
        "id": 6,
        "name": "rule_exang",
        "condition": "exang == 1",
        "indicator": "Exercise induced angina",
        "description": "Chest pain triggered by exercise is a strong indicator of coronary artery disease."
    },
    {
        "id": 7,
        "name": "rule_chest_pain",
        "condition": "cp == 0",
        "indicator": "Asymptomatic chest pain",
        "description": "Asymptomatic chest pain (type 0) is paradoxically associated with higher disease risk."
    },
    {
        "id": 8,
        "name": "rule_ca",
        "condition": "ca >= 2",
        "indicator": "Multiple blocked vessels",
        "description": "2 or more major vessels colored by fluoroscopy indicates significant coronary blockage."
    },
    {
        "id": 9,
        "name": "rule_thal",
        "condition": "thal == 3",
        "indicator": "Fixed thalassemia defect",
        "description": "A fixed defect in thalassemia scan indicates permanent myocardial damage."
    },
    {
        "id": 10,
        "name": "rule_male_age",
        "condition": "sex == 1 AND age > 50",
        "indicator": "Male over 50",
        "description": "Males over 50 face significantly higher heart disease risk due to hormonal factors."
    },
    {
        "id": 11,
        "name": "rule_fbs",
        "condition": "fbs == 1",
        "indicator": "High fasting blood sugar",
        "description": "Fasting blood sugar above 120 mg/dl is a diabetes indicator linked to heart disease."
    },
    {
        "id": 12,
        "name": "rule_restecg",
        "condition": "restecg == 2",
        "indicator": "Abnormal ECG",
        "description": "LV hypertrophy on resting ECG (restecg=2) indicates structural heart abnormality."
    },
]

RISK_THRESHOLD = 4  # score >= 4 → High Risk (target=0 / disease)


def print_rules():
    print("=" * 60)
    print("  HEART DISEASE EXPERT SYSTEM — RULES REFERENCE")
    print("=" * 60)
    print(f"  Risk threshold: score >= {RISK_THRESHOLD} → High Risk\n")
    for r in RULES:
        print(f"  Rule {r['id']:02d}: {r['condition']}")
        print(f"          → {r['description']}")
        print()
    print("=" * 60)


if __name__ == "__main__":
    print_rules()
