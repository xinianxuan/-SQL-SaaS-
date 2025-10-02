-- Test for ARPU calculation
-- This script is a conceptual test and needs to be adapted to a testing framework.

-- 1. Setup: Insert some sample data into fact_subscriptions
INSERT INTO fact_subscriptions (customer_id, monthly_charges, churn_status) VALUES ('test_customer_1', 100, 0);
INSERT INTO fact_subscriptions (customer_id, monthly_charges, churn_status) VALUES ('test_customer_2', 50, 0);
INSERT INTO fact_subscriptions (customer_id, monthly_charges, churn_status) VALUES ('test_customer_3', 200, 1); -- churned customer
INSERT INTO fact_subscriptions (customer_id, monthly_charges, churn_status) VALUES ('test_customer_4', 150, 0);

-- 2. Execution: Run the ARPU calculation query
-- The query is in src/queries/calculate_arpu.sql
-- SELECT AVG(monthly_charges) AS arpu FROM fact_subscriptions WHERE churn_status = 0;

-- 3. Verification: The expected result is 100.
-- (100 + 50 + 150) / 3 = 100
-- The test would compare the result of the query with 100.

-- 4. Teardown: Clean up the sample data
DELETE FROM fact_subscriptions WHERE customer_id LIKE 'test_customer_%';
