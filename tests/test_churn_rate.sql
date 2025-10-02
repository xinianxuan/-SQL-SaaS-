-- Test for Churn Rate calculation
-- This script is a conceptual test and needs to be adapted to a testing framework.

-- 1. Setup: Insert some sample data into fact_subscriptions
INSERT INTO fact_subscriptions (customer_id, churn_status) VALUES ('test_customer_1', 0);
INSERT INTO fact_subscriptions (customer_id, churn_status) VALUES ('test_customer_2', 0);
INSERT INTO fact_subscriptions (customer_id, churn_status) VALUES ('test_customer_3', 1);
INSERT INTO fact_subscriptions (customer_id, churn_status) VALUES ('test_customer_4', 1);
INSERT INTO fact_subscriptions (customer_id, churn_status) VALUES ('test_customer_5', 0);

-- 2. Execution: Run the Churn Rate calculation query
-- The query is in src/queries/calculate_churn_rate.sql
-- SELECT (SUM(CASE WHEN churn_status = 1 THEN 1 ELSE 0 END) / COUNT(*)) * 100 AS churn_rate FROM fact_subscriptions;

-- 3. Verification: The expected result is 40.0.
-- (2 churned customers / 5 total customers) * 100 = 40
-- The test would compare the result of the query with 40.0.

-- 4. Teardown: Clean up the sample data
DELETE FROM fact_subscriptions WHERE customer_id LIKE 'test_customer_%';
