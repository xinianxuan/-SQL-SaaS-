-- Calculate Average Revenue Per User (ARPU)
-- This query calculates the average monthly charges for all active customers.
SELECT AVG(monthly_charges) AS arpu
FROM fact_subscriptions
WHERE churn_status = 0;
