# 02 · House Price Modelling: Econometrics vs. Machine Learning

Predicts Ames, Iowa house sale prices and compares a carefully diagnosed **linear (econometric) model** with **machine-learning regressors**.

**Notebook:** [`house_price_modeling.ipynb`](house_price_modeling.ipynb) · **Stack:** Python, pandas, statsmodels, scikit-learn, seaborn

## Data

Kaggle [House Prices: Advanced Regression Techniques](https://www.kaggle.com/c/house-prices-advanced-regression-techniques) `train.csv` (1,460 houses × 81 variables; De Cock, 2011). Place it in this folder (CSV files are git-ignored).

## Method

| Part | Work |
|---|---|
| A | Missing-value audit, correlation analysis, outlier check, feature engineering (`TotalSF`, `HouseAge`, ordinal `KitchenQual`), 80/20 split with imputation and scaling fitted on the training set only |
| B | OLS with 11 predictors and full diagnostics: residual plots, Q–Q plot, **VIF**, **Breusch–Pagan** (heteroskedasticity), **Jarque–Bera** (normality) |
| C | Feature selection (11 → 6 predictors), log transform of `SalePrice`, interaction (`OverallQual × TotalSF`), polynomial term |
| D | Decision Tree (default and grid-searched), Ridge, Lasso, Random Forest (300 trees) |
| E | Test-set comparison (R², RMSE, MAE), overfit gap, bias–variance discussion |

## Key findings

- **Price drivers:** `OverallQual` (r = 0.79 with price) and living area (`GrLivArea`, r = 0.71) are the strongest single predictors. In the OLS model, quality and `GarageCars` add the most per unit, and each extra year of age lowers price by about $286, holding the rest fixed. Random Forest importance is led by `TotalSF` and `OverallQual`.
- **Diagnostics matter:** the 11-predictor OLS (R² = 0.779) has severe multicollinearity (VIF ≈ 128 for `GrLivArea`, 94 for `TotalBsmtSF`, 317 for `TotalSF`), non-constant residual variance (Breusch–Pagan p ≈ 2.5e-75) and non-normal residuals. Dropping the collinear predictors loses almost no accuracy (Test R² 0.809 vs 0.810).
- **Log transform helps:** back-transformed Test R² rises from 0.809 to 0.876 because errors are multiplicative.
- **Random Forest is the most accurate model; the log-price OLS is the best interpretable one.**

| Model | Train R² | Test R² | Test RMSE (≈ $) |
|---|---|---|---|
| Random Forest | 0.977 | 0.886 | 29,600 |
| Decision Tree (default) | 1.000 | 0.841 | 34,900 |
| Decision Tree (tuned) | 0.851 | 0.817 | 37,400 |
| OLS / Ridge / Lasso (6 predictors) | 0.772 | 0.808–0.809 | 38,300 |
| OLS on log(price) | n/a | 0.876 | see notebook |

RMSE is computed from the reported test MSE; the notebook also reports MAE per model.

## Limitations

Single random split (only the tree is cross-validated), two known Ames outliers kept, hand-set Ridge/Lasso penalties, and no categorical predictors such as neighbourhood.

## Run

```bash
pip install -r ../requirements.txt
jupyter lab house_price_modeling.ipynb
```

**Reference:** De Cock, D. (2011). Ames, Iowa: Alternative to the Boston Housing data as an end of semester regression project. *Journal of Statistics Education, 19*(3).
