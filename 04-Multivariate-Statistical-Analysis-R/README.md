# 04 · Multivariate Statistical Analysis in R

Ten R Markdown exercises from a *Multivariate Methods in Business* course: nine weekly exercises and a practical exam, covering descriptive multivariate statistics, distance measures, dimension reduction, regression and classification, normality, and multivariate hypothesis tests.

**Stack:** R, R Markdown · packages: `MASS`, `pls`, `psych`, `car`, `MVN`, `ggplot2`, `reshape2`, `corrplot`, `GPArotation`, `pROC`, `gridExtra`, `dplyr`

## Exercise index

| # | File | Method | Data | Takeaway |
|---|---|---|---|---|
| 1 | [`01_Descriptive_Statistics_Seeds_Data.Rmd`](exercises/01_Descriptive_Statistics_Seeds_Data.Rmd) | Summary statistics, missing-value check, histograms, boxplots, pairs plot, mean vector, covariance and correlation matrices | Wheat Seeds (UCI, loaded from URL) | Baseline multivariate summary: counts, missing values, distributions, mean vector, covariance and correlation |
| 2 | [`02_Distance_Measures_Euclidean_and_Mahalanobis.Rmd`](exercises/02_Distance_Measures_Euclidean_and_Mahalanobis.Rmd) | Scatterplot matrix, covariance/correlation, Euclidean and Mahalanobis distance | Small inline dataset | Mahalanobis distance accounts for variable scale and correlation, which Euclidean distance ignores |
| 3 | [`03_PCA_NY_Stock_Returns.Rmd`](exercises/03_PCA_NY_Stock_Returns.Rmd) | PCA (`prcomp`), scree plot, biplot, Kaiser criterion | `NYStocks.csv` (5 stocks) | Two components capture 76.9% of the variance: an overall market factor and a banking-vs-energy contrast |
| 4 | [`04_MLR_vs_PCR_White_Wine_Quality.Rmd`](exercises/04_MLR_vs_PCR_White_Wine_Quality.Rmd) | Multiple linear regression vs. principal component regression (`pls`, cross-validated RMSEP), outlier screening | `winequality-white.csv` (4,898 wines, 11 predictors) | No missing values; chlorides, citric acid and volatile acidity have many IQR outliers; CV error is lowest with all 11 components |
| 5 | [`05_Factor_Analysis_Sales_Performance.Rmd`](exercises/05_Factor_Analysis_Sales_Performance.Rmd) | Factor analysis (`factanal`, `psych::fa`), principal-component and ML solutions, rotations | `T9-12.DAT` (3 sales measures, 4 test scores) | Variables standardised first; the two-factor ML solution gives a fairly clean loading structure |
| 6 | [`06_LDA_vs_Logistic_Regression_Auto_MPG.Rmd`](exercises/06_LDA_vs_Logistic_Regression_Auto_MPG.Rmd) | LDA vs. logistic regression on a high/low-mileage flag, 70/30 split | `Auto.csv` (ISLR) | Cylinders, displacement, horsepower and weight separate the classes best; logistic regression beats LDA (9.32% vs 11.86% test error) |
| 7 | [`07_Multivariate_Normality_and_Box_Cox.Rmd`](exercises/07_Multivariate_Normality_and_Box_Cox.Rmd) | Q–Q plots, Shapiro–Wilk, chi-square plot of Mahalanobis distances, `MVN`, Box-Cox (`car::powerTransform`) | `T4-6.DAT` | Checks univariate and multivariate normality and whether power transforms repair departures |
| 8 | [`08_Hotelling_T2_and_MANOVA.Rmd`](exercises/08_Hotelling_T2_and_MANOVA.Rmd) | Hotelling's T², simultaneous confidence intervals, outlier handling, one-way MANOVA | `T6-11`, `T5-12`, `T6-13` (bird and skull measurements) | One extreme observation masks a real male–female difference (tail length); skull measurements differ across three periods (Wilks' Λ = 0.830, p = 0.044, borderline) |
| 9 | [`09_Multivariate_Multiple_Regression_Pulp_Paper.Rmd`](exercises/09_Multivariate_Multiple_Regression_Pulp_Paper.Rmd) | Multivariate multiple regression, VIF, AIC backward selection, residual diagnostics, Cook's distance | `T7-7.dat` (62 pulp/paper samples, 4 responses, 4 predictors) | The four paper properties are highly correlated (r = 0.87–0.99); collinearity among fibre predictors is moderate (VIF ≤ 6) |
| 10 | [`10_Practical_Exam_PCA_FA_Logistic_Breast_Cancer.Rmd`](exercises/10_Practical_Exam_PCA_FA_Logistic_Breast_Cancer.Rmd) | Data audit, scaling, PCA, factor analysis, logistic regression with ROC/AUC | `wdbc.data` (UCI Breast Cancer Wisconsin Diagnostic, 30 features) | Heavy multicollinearity in 30 features; the first component behaves like an overall tumour size-and-irregularity score |

## Data

Datasets are not committed (they are git-ignored). Download them from their original sources (UCI Machine Learning Repository, the ISLR `Auto` data, and the data files accompanying Johnson & Wichern's *Applied Multivariate Statistical Analysis* for the `T*.dat` tables) or from the course material, and place them next to the `.Rmd` file you want to knit.

## Knitting so plots render on GitHub

Each file is set to `output: github_document`. Knitting produces a Markdown file with embedded plots that GitHub renders natively:

```r
install.packages(c("MASS", "pls", "psych", "car", "MVN", "ggplot2", "reshape2",
                   "corrplot", "GPArotation", "pROC", "gridExtra", "dplyr"))
rmarkdown::render("exercises/03_PCA_NY_Stock_Returns.Rmd")   # writes 03_PCA_NY_Stock_Returns.md
```

Commit the resulting `.md` and its `*_files/` figure folder to show results without readers running R. (The repository `.gitignore` excludes `*_files/` by default; remove that line if you want to commit rendered figures.)
