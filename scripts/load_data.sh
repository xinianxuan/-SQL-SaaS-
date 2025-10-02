#!/bin/bash

# This script loads data from the Telco Customer Churn CSV file into the saas_analytics database.

# Usage: ./scripts/load_data.sh <mysql_user> <mysql_password>

USER=$1
PASSWORD=$2
DB="saas_analytics"
CSV_PATH="/Users/qiyuanchen/Downloads/WA_Fn-UseC_-Telco-Customer-Churn.csv"

# The LOAD DATA LOCAL INFILE command is used to read the file from the client's machine.
# You may need to enable it on both the client and server.

# Create a temporary table to load the raw data
mysql -u $USER -p$PASSWORD $DB -e "
CREATE TEMPORARY TABLE raw_data (
    customerID VARCHAR(255),
    gender VARCHAR(255),
    SeniorCitizen INT,
    Partner VARCHAR(255),
    Dependents VARCHAR(255),
    tenure INT,
    PhoneService VARCHAR(255),
    MultipleLines VARCHAR(255),
    InternetService VARCHAR(255),
    OnlineSecurity VARCHAR(255),
    OnlineBackup VARCHAR(255),
    DeviceProtection VARCHAR(255),
    TechSupport VARCHAR(255),
    StreamingTV VARCHAR(255),
    StreamingMovies VARCHAR(255),
    Contract VARCHAR(255),
    PaperlessBilling VARCHAR(255),
    PaymentMethod VARCHAR(255),
    MonthlyCharges DECIMAL(10, 2),
    TotalCharges VARCHAR(255),
    Churn VARCHAR(255)
);
"

# Load the data from the CSV file into the temporary table
mysql --local-infile=1 -u $USER -p$PASSWORD $DB -e "
LOAD DATA LOCAL INFILE '$CSV_PATH'
INTO TABLE raw_data
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;
"

# Insert the data from the temporary table into the final tables, converting 'Yes'/'No' to 1/0
mysql -u $USER -p$PASSWORD $DB -e "
INSERT INTO dim_customers (customer_id, gender, is_senior_citizen, has_partner, has_dependents)
SELECT
    customerID,
    gender,
    SeniorCitizen,
    CASE WHEN Partner = 'Yes' THEN 1 ELSE 0 END,
    CASE WHEN Dependents = 'Yes' THEN 1 ELSE 0 END
FROM raw_data;
"

mysql -u $USER -p$PASSWORD $DB -e "
INSERT INTO fact_subscriptions (
    customer_id,
    tenure_months,
    contract_type,
    payment_method,
    paperless_billing,
    monthly_charges,
    total_charges,
    churn_status,
    has_phone_service,
    has_multiple_lines,
    internet_service_type,
    has_online_security,
    has_online_backup,
    has_device_protection,
    has_tech_support,
    has_streaming_tv,
    has_streaming_movies
)
SELECT
    customerID,
    tenure,
    Contract,
    PaymentMethod,
    CASE WHEN PaperlessBilling = 'Yes' THEN 1 ELSE 0 END,
    MonthlyCharges,
    -- Handle empty TotalCharges
    CASE WHEN TotalCharges = ' ' THEN 0 ELSE TotalCharges END,
    CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END,
    CASE WHEN PhoneService = 'Yes' THEN 1 ELSE 0 END,
    CASE WHEN MultipleLines = 'Yes' THEN 1 ELSE 0 END,
    InternetService,
    CASE WHEN OnlineSecurity = 'Yes' THEN 1 ELSE 0 END,
    CASE WHEN OnlineBackup = 'Yes' THEN 1 ELSE 0 END,
    CASE WHEN DeviceProtection = 'Yes' THEN 1 ELSE 0 END,
    CASE WHEN TechSupport = 'Yes' THEN 1 ELSE 0 END,
    CASE WHEN StreamingTV = 'Yes' THEN 1 ELSE 0 END,
    CASE WHEN StreamingMovies = 'Yes' THEN 1 ELSE 0 END
FROM raw_data;
"

# Drop the temporary table
mysql -u $USER -p$PASSWORD $DB -e "DROP TEMPORARY TABLE raw_data;"

echo "Data loading complete."
