import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import MinMaxScaler
from rule_based_system.expert_system import run_expert_system

# ── Page Config ──────────────────────────────────────────────
st.set_page_config(
    page_title="Heart Disease Detection",
    page_icon="🫀",
    layout="wide"
)

def one_hot_encode_patient(df, model):
    """Apply one-hot encoding to match model expectations."""
    categorical_cols = ["cp", "restecg", "slope", "thal"]
    
    # One-Hot Encoding
    df_encoded = pd.get_dummies(df, columns=categorical_cols, drop_first=True)
    
    expected_columns = model.feature_names_in_
    
    for col in expected_columns:
        if col not in df_encoded.columns:
            df_encoded[col] = 0
    
    df_encoded = df_encoded[expected_columns]
    
    return df_encoded

# ── Load Model & Data ─────────────────────────────────────────
@st.cache_resource
def load_model():
    return joblib.load("ml_model/heart_model.pkl")

@st.cache_data
def load_data():
    return pd.read_csv("data/cleaned_data.csv")

model = load_model()
df = load_data()

# ── Title ─────────────────────────────────────────────────────
st.title("Heart Disease Detection System")
st.markdown("Enter patient health indicators to get a prediction from **both** systems.")
st.divider()

# ── Input Form ────────────────────────────────────────────────
st.subheader("Patient Information")

col1, col2, col3 = st.columns(3)

with col1:
    age        = st.slider("Age", 20, 80, 50)
    sex        = st.selectbox("Sex", [0, 1], format_func=lambda x: "Male" if x == 1 else "Female")
    cp         = st.selectbox("Chest Pain Type", [0, 1, 2, 3],
                              format_func=lambda x: {0:"Asymptomatic",1:"Atypical Angina",
                                                      2:"Non-Anginal",3:"Typical Angina"}[x])
    trestbps   = st.slider("Resting Blood Pressure", 80, 200, 120)
    fbs        = st.selectbox("Fasting Blood Sugar > 120", [0, 1],
                               format_func=lambda x: "Yes" if x == 1 else "No")

with col2:
    chol       = st.slider("Cholesterol (mg/dl)", 100, 400, 200)
    restecg    = st.selectbox("Rest ECG", [0, 1, 2],
                               format_func=lambda x: {0:"Normal",1:"ST-T Abnormality",
                                                       2:"LV Hypertrophy"}[x])
    thalach    = st.slider("Max Heart Rate", 60, 220, 150)
    exang      = st.selectbox("Exercise Angina", [0, 1],
                               format_func=lambda x: "Yes" if x == 1 else "No")

with col3:
    oldpeak    = st.slider("Oldpeak (ST Depression)", 0.0, 6.0, 1.0)
    slope      = st.selectbox("Slope", [0, 1, 2],
                               format_func=lambda x: {0:"Downsloping",1:"Flat",2:"Upsloping"}[x])
    ca         = st.selectbox("Major Vessels (CA)", [0, 1, 2, 3, 4])
    thal       = st.selectbox("Thal", [0, 1, 2, 3],
                               format_func=lambda x: {0:"Normal",1:"Normal",
                                                       2:"Reversible Defect",3:"Fixed Defect"}[x])

st.divider()

# ── Prediction ────────────────────────────────────────────────
if st.button("Run Prediction", use_container_width=True):

    patient = {
        "age": age, "sex": sex, "cp": cp, "trestbps": trestbps,
        "chol": chol, "fbs": fbs, "restecg": restecg, "thalach": thalach,
        "exang": exang, "oldpeak": oldpeak, "slope": slope, "ca": ca, "thal": thal
    }

    # ── ML Model Prediction ───────────────────────────────────
    numeric_cols = ["age", "trestbps", "chol", "thalach", "oldpeak"]
    scaler = MinMaxScaler()
    raw_df = pd.read_csv("data/heart.csv").fillna(pd.read_csv("data/heart.csv").median(numeric_only=True))
    scaler.fit(raw_df[numeric_cols])
    
    input_df = pd.DataFrame([patient])
    input_df[numeric_cols] = scaler.transform(input_df[numeric_cols])
    
    input_df = one_hot_encode_patient(input_df, model)
    
    ml_pred = model.predict(input_df)[0]

    # ── Expert System Prediction ──────────────────────────────
    es_pred, risk_score, reasons = run_expert_system(patient)

    # ── Results ───────────────────────────────────────────────
    st.subheader("Prediction Results")
    col_ml, col_es = st.columns(2)

    with col_ml:
        st.markdown("### ML Model (Decision Tree)")
        if ml_pred == 1:
            st.error("🔴 HIGH RISK")
        else:
            st.success("🟢 LOW RISK")

    with col_es:
        st.markdown("### Expert System (Experta)")
        if es_pred == 1:
            st.error(f"🔴 HIGH RISK  —  Score: {risk_score}/12")
        else:
            st.success(f"🟢 LOW RISK  —  Score: {risk_score}/12")

    # ── Agreement ─────────────────────────────────────────────
    st.divider()
    if ml_pred == es_pred:
        st.info(f"Both systems **agree**: {'High Risk' if ml_pred == 1 else 'Low Risk'}")
    else:
        st.warning(" The two systems **disagree** — consult a medical professional.")

    # ── Expert System Reasons ─────────────────────────────────
    if reasons:
        with st.expander(" Expert System — Triggered Rules"):
            for i, r in enumerate(reasons, 1):
                st.write(f"{i}. {r}")

# ── Dataset Insights ──────────────────────────────────────────
st.divider()
st.subheader(" Dataset Insights")

tab1, tab2, tab3 = st.tabs(["Target Distribution", "Correlation Heatmap", "Feature Distributions"])

with tab1:
    fig, ax = plt.subplots(figsize=(5, 3))
    counts = df["target"].value_counts()
    ax.bar(["Low Risk (0)", "High Risk (1)"], counts.values, color=["#2ecc71", "#e74c3c"])
    ax.set_ylabel("Count")
    ax.set_title("Target Distribution")
    st.pyplot(fig)

with tab2:
    fig, ax = plt.subplots(figsize=(10, 7))
    sns.heatmap(df.corr(numeric_only=True), annot=True, fmt=".2f", cmap="coolwarm", ax=ax)
    ax.set_title("Feature Correlation Heatmap")
    st.pyplot(fig)

with tab3:
    feature = st.selectbox("Select Feature", df.drop("target", axis=1).columns.tolist())
    fig, ax = plt.subplots(figsize=(6, 3))
    df[feature].hist(bins=20, ax=ax, color="#3498db", edgecolor="white")
    ax.set_title(f"Distribution of {feature}")
    st.pyplot(fig)