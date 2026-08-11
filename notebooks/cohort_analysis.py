import pandas as pd
import sqlite3

conn = sqlite3.connect("retail.db")

query_cohort = """
SELECT 
    "Customer ID" AS customer_id,
    MIN(strftime('%Y-%m', InvoiceDate)) AS cohort_month
FROM transactions
GROUP BY "Customer ID";
"""
cohort_df = pd.read_sql_query(query_cohort, conn)
print(cohort_df.head())
print(cohort_df['cohort_month'].value_counts().sort_index())


# Get every transaction with its month, plus the customer's cohort month
query_activity = """
SELECT 
    "Customer ID" AS customer_id,
    strftime('%Y-%m', InvoiceDate) AS activity_month
FROM transactions
GROUP BY "Customer ID", activity_month;
"""
activity_df = pd.read_sql_query(query_activity, conn)

# Merge with cohort assignment
merged = activity_df.merge(cohort_df, on='customer_id')

# Calculate period number: how many months after their cohort start is this activity?
merged['cohort_month'] = pd.to_datetime(merged['cohort_month'])
merged['activity_month'] = pd.to_datetime(merged['activity_month'])
merged['period_number'] = (
    (merged['activity_month'].dt.year - merged['cohort_month'].dt.year) * 12 +
    (merged['activity_month'].dt.month - merged['cohort_month'].dt.month)
)

# Count unique customers per cohort per period
cohort_pivot = merged.groupby(['cohort_month', 'period_number'])['customer_id'].nunique().reset_index()
cohort_pivot = cohort_pivot.pivot(index='cohort_month', columns='period_number', values='customer_id')

print(cohort_pivot.iloc[:8, :8])  # first 8 cohorts, first 8 months
# Cohort sizes = period 0 values (everyone starts at 100%)
cohort_sizes = cohort_pivot.iloc[:, 0]

retention_matrix = cohort_pivot.divide(cohort_sizes, axis=0) * 100
retention_matrix = retention_matrix.round(1)

print(retention_matrix.iloc[:8, :8])

retention_matrix.to_csv("retention_matrix.csv")
cohort_pivot.to_csv("cohort_counts.csv")

conn.close()