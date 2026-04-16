from experta import *


class PatientData(Fact):
    """Fact to hold patient health indicators."""
    pass


class HeartDiseaseExpert(KnowledgeEngine):
    def __init__(self):
        super().__init__()
        self.risk_score = 0
        self.reasons = []

    # Rule 1: Age > 55
    @Rule(PatientData(age=P(lambda x: x > 55)))
    def rule_age(self):
        self.risk_score += 1
        self.reasons.append("Age > 55")

    # Rule 2: High Cholesterol
    @Rule(PatientData(chol=P(lambda x: x > 240)))
    def rule_cholesterol(self):
        self.risk_score += 1
        self.reasons.append("Cholesterol > 240")

    # Rule 3: High Blood Pressure
    @Rule(PatientData(trestbps=P(lambda x: x > 140)))
    def rule_blood_pressure(self):
        self.risk_score += 1
        self.reasons.append("Blood Pressure > 140")

    # Rule 4: Low Max Heart Rate
    @Rule(PatientData(thalach=P(lambda x: x < 120)))
    def rule_low_heart_rate(self):
        self.risk_score += 1
        self.reasons.append("Max Heart Rate < 120")

    # Rule 5: High Oldpeak (ST depression)
    @Rule(PatientData(oldpeak=P(lambda x: x > 2)))
    def rule_oldpeak(self):
        self.risk_score += 1
        self.reasons.append("ST Depression (oldpeak) > 2")

    # Rule 6: Exercise Induced Angina
    @Rule(PatientData(exang=P(lambda x: x == 1)))
    def rule_exang(self):
        self.risk_score += 1
        self.reasons.append("Exercise Induced Angina = Yes")

    # Rule 7: Asymptomatic Chest Pain
    @Rule(PatientData(cp=P(lambda x: x == 0)))
    def rule_chest_pain(self):
        self.risk_score += 1
        self.reasons.append("Chest Pain Type = Asymptomatic")

    # Rule 8: Multiple blocked vessels
    @Rule(PatientData(ca=P(lambda x: x >= 2)))
    def rule_ca(self):
        self.risk_score += 1
        self.reasons.append("Major vessels (ca) >= 2")

    # Rule 9: Thal = Fixed Defect
    @Rule(PatientData(thal=P(lambda x: x == 3)))
    def rule_thal(self):
        self.risk_score += 1
        self.reasons.append("Thal = Fixed Defect")

    # Rule 10: Male > 50
    @Rule(PatientData(sex=P(lambda x: x == 1), age=P(lambda x: x > 50)))
    def rule_male_age(self):
        self.risk_score += 1
        self.reasons.append("Male patient over 50")

    # Rule 11: High fasting blood sugar
    @Rule(PatientData(fbs=P(lambda x: x == 1)))
    def rule_fbs(self):
        self.risk_score += 1
        self.reasons.append("Fasting Blood Sugar > 120 mg/dl")

    # Rule 12: Abnormal ECG
    @Rule(PatientData(restecg=P(lambda x: x == 2)))
    def rule_restecg(self):
        self.risk_score += 1
        self.reasons.append("Abnormal ECG result")


def run_expert_system(patient: dict):
    """
    Run the expert system on a patient dict.
    Returns: (prediction: int, risk_score: int, reasons: list)
    """
    engine = HeartDiseaseExpert()
    engine.reset()
    engine.declare(PatientData(**patient))
    engine.run()

    # In this dataset: target=0 means HAS disease, target=1 means NO disease
    prediction = 1 if engine.risk_score >= 4 else 0
    return prediction, engine.risk_score, engine.reasons

def get_gender_input():
    mapping = {
    '1': 1, 'male': 1, 'm': 1,
    '0': 0, 'female': 0, 'f': 0}
    
    while True:
        user_input = input("Enter gender (0/1, male/female, m/f): ").strip().lower()
            
        if user_input in mapping:
            return mapping[user_input]
        else:
            print("Invalid input, try again.")

def get_binary_input(prompt):
    while True:
        value = input(prompt).strip()
        
        if value in ['0', '1']:
            return int(value)
        else:
            print("Invalid input! Please enter 0 or 1.")

if __name__ == "__main__":
    sample_patient = {
        "age": int(input('Enter Age -> ')),
        "sex": get_gender_input(),
        "cp": int(input("Enter Chest Pain Type (cp) -> ")),
        "trestbps": int(input("Enter Resting Blood Pressure (trestbps) -> ")),
        "chol": int(input("Enter Cholesterol (chol) -> ")),
        "fbs": get_binary_input("Enter Fasting Blood Sugar (fbs) [0/1] -> "),
        "restecg": int(input("Enter Resting ECG Results (restecg) -> ")),
        "thalach": int(input("Enter Max Heart Rate Achieved (thalach) -> ")),
        "exang": get_binary_input("Enter Exercise Induced Angina (exang) [0/1] -> "),
        "oldpeak": float(input("Enter ST Depression (oldpeak) -> ")),
        "slope": int(input("Enter Slope of Peak Exercise ST Segment (slope) -> ")),
        "ca": int(input("Enter Number of Major Vessels (ca) -> ")),
        "thal": int(input("Enter Thalassemia (thal) -> "))
    }

    prediction, score, reasons = run_expert_system(sample_patient)

    print("=" * 45)
    print("     HEART DISEASE EXPERT SYSTEM RESULT")
    print("=" * 45)
    print(f"Risk Score : {score} / 12")
    print(f"Prediction : {'High Risk' if prediction == 1 else 'Low Risk'}")
    print("\nTriggered Rules:")
    for i, r in enumerate(reasons, 1):
        print(f"  {i}. {r}")
    print("=" * 45)