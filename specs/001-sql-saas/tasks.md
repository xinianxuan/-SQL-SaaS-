# Tasks: SaaS Business Health Diagnosis and Growth Strategy Analysis

**Input**: Design documents from `/specs/001-sql-saas/`
**Prerequisites**: plan.md, research.md, data-model.md, contracts/

## Phase 3.1: Setup
- [ ] T001 [P] Create the MySQL database `saas_analytics`.
- [ ] T002 [P] Create the `dim_customers` table using `specs/001-sql-saas/contracts/dim_customers.sql`.
- [ ] T003 [P] Create the `fact_subscriptions` table using `specs/001-sql-saas/contracts/fact_subscriptions.sql`.
- [ ] T004 Create a script `scripts/load_data.sh` to load data from a CSV file into the MySQL database.

## Phase 3.2: Core Implementation & Testing (TDD)

### MRR Calculation
- [ ] T005 Create a test script `tests/test_mrr.sql` to verify the MRR calculation.
- [ ] T006 Create the SQL query `src/queries/calculate_mrr.sql` to calculate Monthly Recurring Revenue (MRR).

### Churn Rate Calculation
- [ ] T007 Create a test script `tests/test_churn_rate.sql` to verify the churn rate calculation.
- [ ] T008 Create the SQL query `src/queries/calculate_churn_rate.sql` to calculate the Customer Churn Rate.

### ARPU Calculation
- [ ] T009 Create a test script `tests/test_arpu.sql` to verify the ARPU calculation.
- [ ] T010 Create the SQL query `src/queries/calculate_arpu.sql` to calculate the Average Revenue Per User (ARPU).

### Deeper Analysis
- [ ] T011 Create the SQL query `src/queries/churn_attribution.sql` for churn attribution analysis.
- [ ] T012 Create the SQL query `src/queries/customer_segmentation.sql` for customer segmentation.

## Phase 3.3: Polish
- [ ] T013 [P] Add comments to all SQL scripts in `src/queries/`.
- [ ] T014 [P] Write a final analysis report `analysis_report.md` summarizing the findings from the SQL queries.

## Dependencies
- Setup tasks (T001-T004) must be completed before any other tasks.
- For each feature (MRR, Churn, ARPU), the test task (e.g., T005) must be completed before the implementation task (e.g., T006).
- Core implementation tasks (T006, T008, T010, T011, T012) should be completed before the polish tasks (T013, T014).

## Parallel Example
```
# The setup tasks T001, T002, and T003 can be run in parallel:
Task: "Create the MySQL database saas_analytics."
Task: "Create the dim_customers table using specs/001-sql-saas/contracts/dim_customers.sql."
Task: "Create the fact_subscriptions table using specs/001-sql-saas/contracts/fact_subscriptions.sql."
```
