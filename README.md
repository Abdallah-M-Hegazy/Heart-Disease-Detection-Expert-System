# 🫀 Heart Disease Detection System

A heart disease risk prediction system that combines a **Rule-Based Expert System** (Experta) and a **Machine Learning Model** (Decision Tree) — with an interactive Streamlit UI.

---

## 📁 Project Structure

```
Heart_Disease_Detection/
├── data/
│   ├── heart.csv                  # Raw dataset
│   └── cleaned_data.csv           # Preprocessed dataset
├── notebooks/
│   ├── data_analysis.ipynb        # EDA & visualizations
│   └── model_training.ipynb       # Model training & evaluation
├── rule_based_system/
│   ├── expert_system.py           # Experta rule-based engine (12 rules)
│   └── rules.py                   # Rule definitions reference
├── ml_model/
│   ├── train_model.py             # Decision Tree training + GridSearchCV
│   ├── predict.py                 # Run prediction on new patient
│   └── heart_model.pkl            # Saved trained model
├── utils/
│   └── data_processing.py         # Data cleaning & normalization
├── reports/
│   └── accuracy_comparison.md     # ML vs Expert System comparison
├── ui/
│   └── app.py                     # Streamlit web application
├── README.md
└── requirements.txt
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/Heart_Disease_Detection.git
cd Heart_Disease_Detection
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Fix Experta compatibility with Python 3.10+
```bash
# Find frozendict path
python -c "import frozendict; print(frozendict.__file__)"

# Then patch it
sed -i 's/collections.Mapping/collections.abc.Mapping/g' <path_to_frozendict/__init__.py>
```

---

## 🚀 Usage

### Step 1 — Preprocess the data
```bash
python utils/data_processing.py
```
Reads `data/heart.csv`, handles missing values, normalizes features, and saves `data/cleaned_data.csv`.

### Step 2 — Train the ML model
```bash
python ml_model/train_model.py
```
Trains a Decision Tree with GridSearchCV and saves the model to `ml_model/heart_model.pkl`.

### Step 3 — Run a single prediction (ML)
```bash
python ml_model/predict.py
```

### Step 4 — Run the Expert System
```bash
python rule_based_system/expert_system.py
```

### Step 5 — Launch the Streamlit UI
```bash
streamlit run ui/app.py
```

---

## 🧠 Expert System Rules

The expert system uses **12 clinical rules** to assess heart disease risk. A patient is classified as **High Risk** if 4 or more rules are triggered.

| # | Rule | Indicator |
|---|------|-----------|
| 1 | Age > 55 | Age risk factor |
| 2 | Cholesterol > 240 mg/dl | High cholesterol |
| 3 | Blood Pressure > 140 mmHg | Hypertension |
| 4 | Max Heart Rate < 120 bpm | Low cardiac output |
| 5 | ST Depression (oldpeak) > 2 | ECG abnormality |
| 6 | Exercise Induced Angina = Yes | Exertional chest pain |
| 7 | Chest Pain Type = Asymptomatic | Silent ischemia |
| 8 | Major Vessels (ca) ≥ 2 | Blocked arteries |
| 9 | Thal = Fixed Defect | Permanent heart damage |
| 10 | Male + Age > 50 | Gender/age combined risk |
| 11 | Fasting Blood Sugar > 120 mg/dl | Diabetes indicator |
| 12 | Abnormal ECG (restecg = 2) | LV hypertrophy |

---

## 📊 Model Performance

| Metric | Decision Tree | Expert System |
|--------|--------------|---------------|
| Accuracy | **98.54%** | 77.56% |
| Precision | **100.00%** | 78.57% |
| Recall | **97.09%** | 75.49% |
| F1-Score | **98.52%** | 77.00% |

> See `reports/accuracy_comparison.md` for full analysis.

---

## 🖥️ Streamlit UI Features

- Input patient health indicators via sliders and dropdowns
- Get predictions from **both** systems simultaneously
- See which Expert System rules were triggered
- View dataset visualizations (distribution, heatmap, histograms)

---

## 📦 Dependencies

```
pandas
numpy
scikit-learn
matplotlib
seaborn
streamlit
joblib
experta
```

---

## 📋 Dataset

**Cleveland Heart Disease Dataset**
- 1,025 patient records
- 13 features (age, sex, chest pain type, blood pressure, cholesterol, etc.)
- Target: `0` = Heart Disease Present, `1` = No Heart Disease

---

## 👨‍💻 Course

Expert Systems — Heart Disease Detection Project