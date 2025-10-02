-- Test for MRR calculation
-- This script is a conceptual test and needs to be adapted to a testing framework.

-- 1. Setup: Insert some sample data into fact_subscriptions
-- For this test, we assume the dim_customers table is populated or the foreign key constraint is disabled.
-- Let's assume we have a customer 'test_customer_1' in dim_customers.
INSERT INTO fact_subscriptions (customer_id, monthly_charges, churn_status) VALUES ('test_customer_1', 100, 0);
INSERT INTO fact_subscriptions (customer_id, monthly_charges, churn_status) VALUES ('test_customer_2', 50, 0);
INSERT INTO fact_subscriptions (customer_id, monthly_charges, churn_status) VALUES ('test_customer_3', 200, 1); -- churned customer

-- 2. Execution: Run the MRR calculation query
-- The query is in src/queries/calculate_mrr.sql
-- SELECT SUM(monthly_charges) AS mrr FROM fact_subscriptions WHERE churn_status = 0;

-- 3. Verification: The expected result is 150.
-- The test would compare the result of the query with 150.

-- 4. Teardown: Clean up the sample data
DELETE FROM fact_subscriptions WHERE customer_id LIKE 'test_customer_%';
