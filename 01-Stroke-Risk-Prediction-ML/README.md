# 01 · Stroke Risk Prediction with Machine Learning

A critical replication of *Dritsas & Trigka (2022)*, who report 97–99% AUC for stroke prediction. This project rebuilds their pipeline, shows that their evaluation design leaks information, and re-benchmarks 16 classifiers with a **leakage-free** protocol.

**Notebook:** [`stroke_risk_prediction.ipynb`](stroke_risk_prediction.ipynb) · **Stack:** Python, pandas, scikit-learn, imbalanced-learn, XGBoost

## Problem

Predict whether an adult has had a stroke from ten routine attributes (age, gender, hypertension, heart disease, marital status, work type, residence type, average glucose, BMI, smoking status). Only about 6% of adults in the data are positive, so recall and precision–recall behaviour matter more than accuracy.

**Data:** [Kaggle Stroke Prediction Dataset](https://www.kaggle.com/datasets/fedesoriano/stroke-prediction-dataset) (5,110 rows). Download `healthcare-dataset-stroke-data.csv` and place it in this folder (CSV files are git-ignored).

## Method

1. **Cleaning:** keep age > 18 (4,194 rows; 4,193 after dropping the single `Other` gender row), impute missing BMI (180 values) by age-bin median, encode categoricals. The paper reports 3,254 rows after the same filter, which could not be reproduced.
2. **Leakage demonstration:** SMOTE applied *before* 10-fold CV (as in the paper) versus SMOTE *inside* each training fold.
3. **Leakage-free benchmark:** `imblearn.pipeline.Pipeline` (scaling → SMOTE → classifier) in stratified 5-fold CV on an 80% training split, 16 models: 9 from the paper plus SVMs (linear, polynomial, RBF), Bagging, AdaBoost, Gradient Boosting and XGBoost.
4. **Selection and tuning** on CV F1 (stroke class) only; the 20% stratified test set (true ~6% prevalence) is used once.
5. **Evaluation:** accuracy, precision, recall, F1, ROC-AUC, PR-AUC, ROC and PR curves, confusion matrix, permutation importance.

## Key results

**The paper's headline numbers are largely an artefact of leakage.** AUC (%) under the paper-style protocol vs. SMOTE inside CV:

| Model | Leaky (SMOTE before CV) | Correct (SMOTE inside CV) | Inflation (pts) |
|---|---|---|---|
| Naive Bayes | 80.86 | 78.06 | 2.80 |
| Logistic Regression | 82.59 | 80.71 | 1.88 |
| 3-NN | 95.48 | 59.33 | 36.15 |
| Decision Tree | 89.88 | 56.85 | 33.03 |
| Random Forest | 99.18 | 75.34 | 23.84 |

High-capacity models memorise synthetic neighbours of validation patients and are inflated most; simple models barely change.

**Best models on the held-out test set** (stroke class, ~49 positives of 839 patients):

| Model | Precision | Recall | F1 | ROC-AUC | Accuracy |
|---|---|---|---|---|---|
| Logistic Regression (tuned, C = 0.1) | 14.40 | 73.47 | 24.08 | 80.76 | 72.94 |
| SVM (Polynomial) | 16.27 | 69.39 | 26.36 | 78.31 | 77.35 |
| Naive Bayes | 15.25 | 69.39 | 25.00 | 77.55 | 75.69 |
| Random Forest | 15.00 | 12.24 | 13.48 | 77.18 | 90.82 |
| Stacking | 12.50 | 8.16 | 9.88 | 74.74 | 91.30 |

Simple linear models win on stroke-class recall and F1; ensembles reach 90%+ accuracy mostly by predicting "no stroke". Under the correct protocol, Stacking and Random Forest, the paper's best models (AUC 98.9% and 98.6%), reach test AUCs of about 75% and 77%. The test set contains only ~49 strokes, so differences of a few F1 points are within noise.

## Limitations

- Precision stays low (about 14–16%): catching most strokes means many false alarms.
- The public dataset has few clinical features; age dominates.
- Single train/test split; the paper's exact preprocessing is not fully documented.
- BMI imputation (age-bin medians) is applied before the train/test split, a small leak that a stricter pipeline would move inside the CV folds.

## Run

```bash
pip install -r ../requirements.txt
jupyter lab stroke_risk_prediction.ipynb   # Run All (the full model comparison takes several minutes)
```

## Reference

Dritsas, E., & Trigka, M. (2022). Stroke risk prediction with machine learning techniques. *Sensors, 22*(13), 4670. https://doi.org/10.3390/s22134670
