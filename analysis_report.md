# SaaS Business Health Analysis Report

This report summarizes the findings from the SQL queries used to analyze the SaaS business health.

## Key Metrics

### Monthly Recurring Revenue (MRR)

MRR is a key metric that represents the predictable recurring revenue a company can expect to receive every month.

**Query:**
```sql
-- Calculate Monthly Recurring Revenue (MRR)
-- This query sums the monthly charges for all active customers.
SELECT SUM(monthly_charges) AS mrr
FROM fact_subscriptions
WHERE churn_status = 0;
```

### Customer Churn Rate

The churn rate is the percentage of customers who have stopped using the service in a given period.

**Query:**
```sql
-- Calculate Customer Churn Rate
-- This query calculates the percentage of churned customers.
SELECT (SUM(CASE WHEN churn_status = 1 THEN 1 ELSE 0 END) / COUNT(*)) * 100 AS churn_rate
FROM fact_subscriptions;
```

### Average Revenue Per User (ARPU)

ARPU is the average revenue generated per user.

**Query:**
```sql
-- Calculate Average Revenue Per User (ARPU)
-- This query calculates the average monthly charges for all active customers.
SELECT AVG(monthly_charges) AS arpu
FROM fact_subscriptions
WHERE churn_status = 0;
```

## Deeper Analysis

### Churn Attribution Analysis

This analysis helps to understand the drivers of churn by looking at the churn rate for different customer segments.

**Query:**
```sql
-- Churn Attribution Analysis by Contract Type
-- This query calculates the churn rate for each contract type.
-- This is an example, and similar analysis can be done for other attributes like payment_method, internet_service_type, etc.
SELECT
    contract_type,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN churn_status = 1 THEN 1 ELSE 0 END) AS churned_customers,
    (SUM(CASE WHEN churn_status = 1 THEN 1 ELSE 0 END) / COUNT(*)) * 100 AS churn_rate
FROM
    fact_subscriptions
GROUP BY
    contract_type
ORDER BY
    churn_rate DESC;
```

### Customer Segmentation

This analysis segments customers into different value tiers based on their monthly charges.

**Query:**
```sql
-- Customer Segmentation by Monthly Charges
-- This query segments customers into High, Medium, and Low value tiers based on their monthly charges.
WITH customer_tiers AS (
    SELECT
        customer_id,
        monthly_charges,
        NTILE(4) OVER (ORDER BY monthly_charges DESC) as quartile
    FROM
        fact_subscriptions
    WHERE
        churn_status = 0
)
SELECT
    customer_id,
    monthly_charges,
    CASE
        WHEN quartile = 1 THEN 'High Value'
        WHEN quartile = 2 THEN 'Medium Value'
        WHEN quartile = 3 THEN 'Medium Value'
        WHEN quartile = 4 THEN 'Low Value'
    END AS customer_segment
FROM
    customer_tiers;
```
