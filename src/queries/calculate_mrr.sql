-- Calculate Monthly Recurring Revenue (MRR)
-- This query sums the monthly charges for all active customers.
SELECT SUM(monthly_charges) AS mrr
FROM fact_subscriptions
WHERE churn_status = 0;
