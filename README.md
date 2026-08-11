# Customer Cohort & Retention Analysis

SQL-based cohort retention analysis on 800K+ e-commerce transactions, identifying when and how sharply customers drop off after their first purchase and where retention efforts could have the most impact.

## Objective

Understand customer retention behavior over time: how many customers return after their first purchase, when the biggest drop-off occurs, and whether a stable core of repeat customers emerges. The analysis reflects the type of recurring business-metric reporting used to monitor customer health and support retention decisions.

## Dataset

[Online Retail II](https://www.kaggle.com/datasets/mashlyn/online-retail-ii-uci) — UK-based online retailer transactions from December 2009 to December 2011.

After removing transactions with missing customer IDs and non-purchase rows with negative quantities, the analysis contains:

- **805,620 transactions**
- **5,881 unique customers**

## Approach

1. **SQL Cohort Assignment** — Each customer is assigned to a cohort based on the month of their first purchase.
2. **SQL Retention Matrix** — Customer activity is tracked across subsequent months to calculate cohort retention.
3. **Excel Heatmap** — Retention percentages are visualized using conditional formatting to highlight drop-off patterns.
4. **Insight Summary** — Key findings are translated into a business-focused retention recommendation.

No machine learning is used. This project intentionally focuses on SQL, business metrics, and Excel-based analysis to demonstrate practical analytics and stakeholder reporting skills.

## Key Findings

| # | Finding |
|---|---|
| 1 | Cohorts experience their largest customer drop-off between the first and second observed months, with retention declining substantially during this period. |
| 2 | After the initial drop-off, retention rates generally become more stable, suggesting a smaller but relatively consistent group of repeat customers. |
| 3 | The December 2009 cohort is affected by the dataset's starting boundary, since customers whose first recorded purchase occurs in the first available month may not represent true acquisition behavior. |
| 4 | Later cohorts contain fewer customers, making their retention percentages more sensitive to individual customer activity and therefore noisier. |

## Recommendation

The period immediately following a customer's first purchase represents the most important retention opportunity because the largest drop-off occurs during this stage.

Businesses could test targeted post-purchase engagement strategies such as second-purchase incentives, follow-up communication, or short-term offers to encourage customers to return.

## Repository Structure

```text
customer-cohort-retention/
├── README.md
├── sql/
│   └── cohort_queries.sql
├── notebooks/
│   └── cohort_analysis.py
├── report/
│   └── insights_summary.docx
└── data/
    └── retention_matrix.xlsx