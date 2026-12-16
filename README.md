# Business Analytics & ML Portfolio

Six projects from a Business Analytics / Decision Science degree, spanning supervised and unsupervised machine learning, econometrics, multivariate statistics, data cleaning and operations research.

**Languages:** Python · R  |  **Libraries:** pandas, scikit-learn, imbalanced-learn, XGBoost, statsmodels, SciPy, seaborn · R: MASS, pls, psych, car, MVN, pROC

## Projects

| # | Project | Domain | Techniques | Language |
|---|---|---|---|---|
| 1 | [Stroke Risk Prediction](01-Stroke-Risk-Prediction-ML/) | Healthcare · classification | Replication of a published study, SMOTE leakage analysis, 16 models, stratified CV, PR/ROC evaluation | Python |
| 2 | [House Price Econometrics & ML](02-House-Price-Econometrics-and-ML/) | Real estate · regression | OLS diagnostics (VIF, Breusch–Pagan, Jarque–Bera), log transform, Ridge/Lasso, Decision Tree, Random Forest | Python |
| 3 | [Customer Segmentation](03-Customer-Segmentation-Clustering/) | Retail · unsupervised learning | K-Means, elbow and silhouette, scaling check, marketing personas | Python |
| 4 | [Multivariate Statistical Analysis](04-Multivariate-Statistical-Analysis-R/) | Statistics | PCA, factor analysis, PCR, LDA, Hotelling T², MANOVA, normality tests (10 exercises) | R |
| 5 | [EDA & Data Cleaning](05-Exploratory-Data-Analysis-and-Cleaning/) | Healthcare operations · data wrangling | Cleaning pipeline, before/after audit, encoding, normalisation, correlation analysis | Python |
| 6 | [0-1 Knapsack Solver](06-Operations-Research-Knapsack-DP/) | Operations research | Dynamic programming, backtracking, brute-force validation (standard library only) | Python |

## Highlights

- **Stroke prediction:** shows that SMOTE applied before cross-validation inflates AUC: Random Forest falls from 99.2% to 75.3% (3-NN from 95.5% to 59.3%) when SMOTE is moved inside the folds.
- **House prices:** a log-transformed linear model reaches Test R² 0.876 and stays interpretable; Random Forest reaches 0.886.
- **Segmentation:** K = 5 is supported by both the elbow and the silhouette score (0.554) and yields five named personas with concrete marketing actions.

## Repository layout

```text
Business-Analytics-and-ML-Portfolio/
├── 01-Stroke-Risk-Prediction-ML/        notebook + README
├── 02-House-Price-Econometrics-and-ML/  notebook + README
├── 03-Customer-Segmentation-Clustering/ notebook + README
├── 04-Multivariate-Statistical-Analysis-R/  README + exercises/*.Rmd
├── 05-Exploratory-Data-Analysis-and-Cleaning/ notebook + README
├── 06-Operations-Research-Knapsack-DP/  solver + README
├── requirements.txt
└── .gitignore
```

## Local setup

```bash
git clone https://github.com/<your-username>/Business-Analytics-and-ML-Portfolio.git
cd Business-Analytics-and-ML-Portfolio

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

jupyter lab                        # open any notebook
python 06-Operations-Research-Knapsack-DP/knapsack_dp_solver.py --demo
```

For the R exercises, install R and RStudio, install the packages listed in [project 4's README](04-Multivariate-Statistical-Analysis-R/README.md), and knit any file in `04-Multivariate-Statistical-Analysis-R/exercises/`.

### Data

CSV and data files are git-ignored. Each project README says which dataset to download and where to put it (Kaggle for projects 1–3, UCI/ISLR/course material for project 4, the course-provided `Group_G.csv` for project 5). Project 6 needs no data.

## Author

A. P. Wijesinghe · Faculty of Business, University of Moratuwa
