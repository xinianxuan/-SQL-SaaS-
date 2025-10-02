-- Calculate Customer Churn Rate
-- This query calculates the percentage of churned customers.
SELECT (SUM(CASE WHEN churn_status = 1 THEN 1 ELSE 0 END) / COUNT(*)) * 100 AS churn_rate
FROM fact_subscriptions;
