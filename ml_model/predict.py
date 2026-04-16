import joblib
import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from pathlib import Path

# Base directory = project root (two levels up from ml_model/)
BASE_DIR = Path(__file__).resolve().parent.parent

NUMERIC_COLS = ["age", "trestbps", "chol", "thalach", "oldpeak"]

CATEGORICAL_COLS = ["cp", "restecg", "slope", "thal"]

model = joblib.load(BASE_DIR / "ml_model" / "heart_model.pkl")

def get_scaler():
    """Fit scaler on raw data — must match how cleaned_data.csv was produced."""
    raw_df = pd.read_csv(BASE_DIR / "data" / "heart.csv")
    raw_df = raw_df.fillna(raw_df.median(numeric_only=True))
    scaler = MinMaxScaler()
    scaler.fit(raw_df[NUMERIC_COLS])
    return scaler

def one_hot_encode(df):
    """Apply one-hot encoding to categorical columns."""
    # One-Hot Encoding
    df_encoded = pd.get_dummies(df, columns=CATEGORICAL_COLS, drop_first=True)
    
    expected_columns = model.feature_names_in_
    
    for col in expected_columns:
        if col not in df_encoded.columns:
            df_encoded[col] = 0
    
    df_encoded = df_encoded[expected_columns]
    
    return df_encoded

def predict(patient_data: dict):
    """
    Predict heart disease risk for a single patient.

    Args:
        patient_data: dict with raw (unscaled) patient values.

    Returns:
        0 = High Risk (disease), 1 = Low Risk (no disease)
    """
    scaler = get_scaler()
    
    df = pd.DataFrame([patient_data])
    
    df[NUMERIC_COLS] = scaler.transform(df[NUMERIC_COLS])
    
    df = one_hot_encode(df)
    
    return int(model.predict(df)[0])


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
    predict_sample_patient = {
        "age": int(input('Enter Age -> ')),
        "sex": get_gender_input(),
        "cp": int(input("Enter Chest Pain Type (cp) -> ")),
        "trestbps": int(input("Enter Resting Blood Pressure (trestbps) -> ")),
        "chol": int(input("Enter Cholesterol (chol) -> ")),
        "fbs":get_binary_input("Enter Fasting Blood Sugar (fbs) [0/1] -> "),
        "restecg": int(input("Enter Resting ECG Results (restecg) -> ")),
        "thalach": int(input("Enter Max Heart Rate Achieved (thalach) -> ")),
        "exang": get_binary_input("Enter Exercise Induced Angina (exang) [0/1] -> "),
        "oldpeak": float(input("Enter ST Depression (oldpeak) -> ")),
        "slope": int(input("Enter Slope of Peak Exercise ST Segment (slope) -> ")),
        "ca": int(input("Enter Number of Major Vessels (ca) -> ")),
        "thal": int(input("Enter Thalassemia (thal) -> "))
    }

    print("--Running prediction on sample patient--")
    prediction = predict(predict_sample_patient)
    print("Prediction:", "High Risk" if prediction == 0 else "Low Risk")