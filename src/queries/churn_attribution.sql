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
