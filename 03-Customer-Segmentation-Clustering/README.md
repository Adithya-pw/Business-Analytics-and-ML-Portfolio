# 03 · Customer Segmentation with K-Means

Segments 200 mall customers by **annual income** and **spending score**, justifies the number of clusters, and turns each cluster into a marketing persona.

**Notebook:** [`customer_segmentation.ipynb`](customer_segmentation.ipynb) · **Stack:** Python, pandas, scikit-learn, seaborn

## Data

Public *Mall Customers* dataset (`Mall_Customers.csv`: `CustomerID`, `Gender`, `Age`, `Annual Income (k$)`, `Spending Score (1-100)`). Place it in this folder (CSV files are git-ignored). The data has no missing or duplicate records.

## Workflow

1. Data-quality checks and EDA (distributions, income-vs-spending scatter, gender split).
2. **Feature scaling check:** income and spending score have almost the same standard deviation, so raw features are used; the notebook verifies this by comparing K-Means on raw and standardised features (silhouette and Adjusted Rand Index).
3. **Choosing K:** elbow method plus average silhouette. The silhouette peaks at **K = 5** (0.554; K = 6 gives 0.540) and the elbow agrees.
4. K-Means (`random_state=42`, `n_init=10`), cluster visualisation and profiling.
5. Personas named from each cluster's income/spending description, so the table stays correct if cluster numbers change.

## Segments (K = 5)

| Persona | Customers | Avg. income (k$) | Avg. spending score | Avg. age | Suggested action |
|---|---|---|---|---|---|
| Mainstream Shoppers | 81 (40%) | 55.3 | 49.5 | 42.7 | Seasonal campaigns, bundles to lift basket size |
| Affluent Spenders | 39 (20%) | 86.5 | 82.1 | 32.7 | VIP / loyalty programme, early access |
| Affluent Savers | 35 (18%) | 88.2 | 17.1 | 41.1 | Personalised premium offers: biggest untapped opportunity |
| Frugal Browsers | 23 (12%) | 26.3 | 20.9 | 45.2 | Low-cost digital promotions only |
| Budget Enthusiasts | 22 (11%) | 25.7 | 79.4 | 25.3 | Discounts, instalments, loyalty points |

## Commercial takeaways

- Protect the high-income, high-spending group; they are the most valuable segment.
- The high-income, low-spending group has the means but is not engaged, so it offers the largest potential upside.
- Avoid heavy promotional spend on the low-income, low-spending group.

**Caveat:** two variables and 200 customers describe *how much* people spend, not *why*, and no revenue or profit data is available per segment.

## Run

```bash
pip install -r ../requirements.txt
jupyter lab customer_segmentation.ipynb
```
