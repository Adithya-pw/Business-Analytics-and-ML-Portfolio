# 05 · Exploratory Data Analysis & Data Cleaning: Hospital Appointments

Cleans a deliberately messy 1,000-row hospital-appointments extract, documents each decision, and explores what is linked to a **follow-up appointment being required**.

**Notebook:** [`eda_and_data_cleaning.ipynb`](eda_and_data_cleaning.ipynb) (fully executed, outputs included) · **Stack:** Python, pandas, seaborn, SciPy, scikit-learn

## Data

Course-provided file `Group_G.csv` (10 columns: patient ID/name, age, gender, department, doctor, appointment and booking dates, billing amount, follow-up flag). It is not committed (CSV files are git-ignored and the file contains patient-level records); place it in this folder to re-run.

## Cleaning pipeline

| Problem in the raw data | Treatment |
|---|---|
| `follow_up_required` in six spellings (`1`, `0`, `Y`, `N`, `Yes`, `No`) | Mapped to 0/1 |
| `gender` in mixed labels with 50 missing | Standardised; missing kept as `Unknown` |
| Four date formats stored as text | Parsed to `datetime64`; `lead_days` engineered |
| Billing as text with four currency symbols, 50 missing | Converted to USD (assumed rates); missing imputed with department median |
| `patient_id` repeats (101 IDs in 1,000 rows); names and doctors near-unique | Not used as keys; names, doctors dropped |

A **before-vs-after table** (missing values, data types, distinct labels, IQR outliers) is in the notebook: no rows lost, no missing values left, no IQR outliers in age or billing. The notebook then applies one-hot, ordinal and cyclical (sin/cos) encoding, Min-Max normalisation and a correlation/collinearity analysis.

## Top insights

- About **51%** of appointments require a follow-up, and the rate stays within a few percentage points across department (49–54%), age band (47–55%) and gender. None of the differences is statistically significant (chi-square tests, point-biserial r for age).
- Every feature's correlation with the target is below 0.05 in absolute value: **no variable in this dataset meaningfully predicts follow-up.**
- **Data-quality flag:** amounts under all four currency symbols share the same scale (≈ 50–500), so the assumed `Rs → USD` rate turns about a quarter of billing values into near-zero numbers. Confirm the currency semantics with the data owner before using `billing_usd`.
- Booking lead times reach up to 728 days, which should be verified against the source system.

## Run

```bash
pip install -r ../requirements.txt
jupyter lab eda_and_data_cleaning.ipynb   # needs Group_G.csv in this folder
```
