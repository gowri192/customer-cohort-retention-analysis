-- =========================================================
-- Customer Cohort & Retention Analysis
-- Dataset: Online Retail II (805,620 cleaned transactions, 5,881 customers)
-- =========================================================

-- 1. Assign each customer to a cohort based on their first purchase month
SELECT
    "Customer ID" AS customer_id,
    MIN(strftime('%Y-%m', InvoiceDate)) AS cohort_month
FROM transactions
GROUP BY "Customer ID";


-- 2. Monthly new-customer counts (cohort sizes)
-- Note: 2009-12 is inflated — it's the first month in the dataset, so it
-- captures everyone whose first recorded purchase happens to fall there,
-- not a genuine acquisition spike.
SELECT
    MIN(strftime('%Y-%m', InvoiceDate)) AS cohort_month,
    COUNT(*) AS new_customers
FROM transactions
GROUP BY "Customer ID"
-- (grouped again below by cohort_month once pulled into pandas)
;


-- 3. All customer activity by month (used to build the retention matrix in pandas)
-- Each row = one customer active in one calendar month
SELECT
    "Customer ID" AS customer_id,
    strftime('%Y-%m', InvoiceDate) AS activity_month
FROM transactions
GROUP BY "Customer ID", activity_month;

-- The retention matrix itself (cohort x months-since-joining, % retained)
-- is built in Python by merging query 1 and query 3, then pivoting.
-- See notebooks/cohort_analysis.py for the full pivot logic.
