# Quickstart Guide for SaaS Business Health Analysis

This guide provides instructions on how to set up the database and load the data for this project.

## Prerequisites

*   MySQL is installed and running.
*   A MySQL client, such as `mysql` or DBeaver, is available.
*   The raw dataset (e.g., `telecom_customer_churn.csv`) is available.

## Setup Steps

1.  **Create the database:**

    ```sql
    CREATE DATABASE saas_analytics;
    ```

2.  **Connect to the database:**

    ```bash
    mysql -u your_user -p saas_analytics
    ```

3.  **Create the tables:**

    Run the SQL scripts in the `contracts` directory to create the `dim_customers` and `fact_subscriptions` tables.

    ```bash
    mysql -u your_user -p saas_analytics < specs/001-sql-saas/contracts/dim_customers.sql
    mysql -u your_user -p saas_analytics < specs/001-sql-saas/contracts/fact_subscriptions.sql
    ```

4.  **Load the data:**

    The process for loading the data will depend on the format of the raw dataset. Assuming the data is in a CSV file, you can use the `LOAD DATA INFILE` command in MySQL.

    **Note:** The following is a conceptual example. The actual script will need to be adapted to the specific CSV structure. You may also need to configure MySQL's secure_file_priv setting.

    ```sql
    -- Create a temporary table to load the raw data
    CREATE TEMPORARY TABLE raw_data (...);

    -- Copy the data from the CSV file to the temporary table
    LOAD DATA INFILE '/path/to/telecom_customer_churn.csv'
    INTO TABLE raw_data
    FIELDS TERMINATED BY ','
    ENCLOSED BY '"'
    LINES TERMINATED BY '\n'
    IGNORE 1 ROWS;

    -- Insert the data from the temporary table into the final tables
    INSERT INTO dim_customers (customer_id, gender, is_senior_citizen, has_partner, has_dependents)
    SELECT ... FROM raw_data;

    INSERT INTO fact_subscriptions (...)
    SELECT ... FROM raw_data;
    ```
