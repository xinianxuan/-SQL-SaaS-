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
