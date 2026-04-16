# Accuracy Comparison Report
## Heart Disease Detection — Expert System vs Decision Tree

---

## 1. Overview

This report compares two approaches used to detect heart disease risk:

- **Rule-Based Expert System** built with Experta (12 hand-crafted clinical rules)
- **Decision Tree Classifier** built with Scikit-Learn (hyperparameter-tuned with GridSearchCV)

Both systems were evaluated on the same held-out test set (20% of the dataset, 205 patients, `random_state=42`).

> ⚠️ **Note on target encoding:** In this dataset, `target = 0` means the patient **has** heart disease, and `target = 1` means **no disease**. All metrics below treat `0` (disease) as the positive class.

---

## 2. Dataset

| Property | Value |
|----------|-------|
| Source | Cleveland Heart Disease Dataset |
| Total Samples | 1,025 |
| Features | 13 |
| Train / Test Split | 80% / 20% |
| Test Set Size | 205 patients |

---

## 3. Performance Metrics

| Metric | Decision Tree (ML) | Expert System |
|--------|--------------------|---------------|
| **Accuracy** | **98.54%** | 77.56% |
| **Precision** | **100.00%** | 78.57% |
| **Recall** | **97.09%** | 75.49% |
| **F1-Score** | **98.52%** | 77.00% |

---

## 4. Confusion Matrices

### 4.1 Decision Tree
```
                  Predicted: No Disease  Predicted: Disease
Actual: No Disease        102                  0
Actual: Disease             3                100
```

### 4.2 Expert System
```
                  Predicted: No Disease  Predicted: Disease
Actual: No Disease         82                 20
Actual: Disease            25                 78
```

---

## 5. Analysis

### 5.1 Decision Tree — Strengths & Weaknesses
**Strengths:**
- Very high accuracy (98.54%) after hyperparameter tuning
- Zero false positives — never misclassified a healthy patient as sick
- Learned complex non-linear feature interactions from data

**Weaknesses:**
- Acts as a black box — hard to explain individual decisions to a doctor
- Depends heavily on data quality and distribution
- Risk of overfitting if not tuned carefully

---

### 5.2 Expert System — Strengths & Weaknesses
**Strengths:**
- Fully transparent — every decision is traceable to a specific rule
- Works without training data — rules come from medical knowledge
- Provides human-readable explanations (triggered rules list)
- Easy to update: adding a new rule takes one function

**Weaknesses:**
- Lower accuracy (77.56%) — hand-crafted rules can't capture all patterns
- Rules are binary thresholds — doesn't handle gradual risk well
- Requires domain expert input to define and maintain rules

---

## 6. Explainability Comparison

| Aspect | Decision Tree | Expert System |
|--------|--------------|---------------|
| Why did it predict this? | Hard to trace | Shows exact triggered rules |
| Can a doctor verify it? | Partially | Yes, easily |
| Transparency | Medium | High |
| Adaptability to new data | High (retrain) | Low (manual update) |

---

## 7. When to Use Which?

| Scenario | Recommended System |
|----------|--------------------|
| Maximum accuracy needed | Decision Tree |
| Explanation required (clinical setting) | Expert System |
| No labeled training data available | Expert System |
| Fast prototyping with domain knowledge | Expert System |
| Large dataset with complex patterns | Decision Tree |

---

## 8. Conclusion

The **Decision Tree** significantly outperforms the Expert System in raw accuracy (98.54% vs 77.56%). However, the **Expert System** provides clear, rule-based reasoning that is more interpretable in a medical context.

A hybrid approach — using the Expert System for explainability and the Decision Tree for final prediction — is the most practical solution, which is exactly what the Streamlit UI implements.

---

*Report generated for: Heart Disease Detection Project — Expert Systems Course*