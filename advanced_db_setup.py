
import mysql.connector
from mysql.connector import errorcode
import pandas as pd
import os

# --- Database Configuration ---
DB_USER = os.environ.get("DB_USER", "root")
DB_PASSWORD = os.environ.get("DB_PASSWORD")
DB_HOST = os.environ.get("DB_HOST", "127.0.0.1")
DB_NAME = os.environ.get("DB_NAME", "sql_practise")
CSV_PATH = "/Users/qiyuanchen/Downloads/WA_Fn-UseC_-Telco-Customer-Churn.csv"

def load_data_with_savepoint():
    """
    Loads data using a SAVEPOINT to ensure customer data is saved 
    even if the more complex subscription data fails to load.
    This version uses cursor.executemany for full transactional control.
    """
    if not DB_PASSWORD:
        print("Error: DB_PASSWORD environment variable is not set.")
        return

    cnx = None # Ensure cnx is defined in the outer scope
    try:
        cnx = mysql.connector.connect(user=DB_USER, password=DB_PASSWORD, host=DB_HOST, database=DB_NAME)
        cursor = cnx.cursor()
        print("Successfully connected to the database.")

        # --- Start of Transaction ---
        print("\n--- Starting a new transaction with SAVEPOINT logic ---")
        
        # Step 1: Truncate tables
        print("Step 1: Truncating existing tables...")
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")
        cursor.execute("TRUNCATE TABLE fact_subscriptions;")
        cursor.execute("TRUNCATE TABLE dim_customers;")
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")
        print("Tables truncated successfully.")

        # Step 2: Prepare data with pandas
        print("\nStep 2: Reading and transforming CSV data...")
        df = pd.read_csv(CSV_PATH)
        df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce').fillna(0)
        service_cols = ['Partner', 'Dependents', 'PaperlessBilling', 'PhoneService', 'Churn', 'MultipleLines', 'OnlineSecurity', 'OnlineBackup', 'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies']
        for col in service_cols:
            if col in df.columns:
                df[col] = df[col].replace({'Yes': 1, 'No': 0, 'No phone service': 0, 'No internet service': 0})
        
        dim_customers_df = df[['customerID', 'gender', 'SeniorCitizen', 'Partner', 'Dependents']].copy()
        fact_subscriptions_df = df.drop(columns=['gender', 'SeniorCitizen', 'Partner', 'Dependents']).copy()
        
        customer_records = [tuple(x) for x in dim_customers_df.to_numpy()]
        subscription_records = [tuple(x) for x in fact_subscriptions_df.to_numpy()]
        print("Data preparation complete.")

        # Step 3: Insert core customer data
        print("\nStep 3: Inserting data into 'dim_customers'...")
        customer_sql = "INSERT INTO dim_customers (customer_id, gender, is_senior_citizen, has_partner, has_dependents) VALUES (%s, %s, %s, %s, %s)"
        cursor.executemany(customer_sql, customer_records)
        print(f"{cursor.rowcount} records prepared for 'dim_customers'.")

        # Step 4: Create a SAVEPOINT
        print("\nStep 4: Creating SAVEPOINT 'after_customers_loaded'.")
        cursor.execute("SAVEPOINT after_customers_loaded")

        # Step 5: Attempt to insert the more complex subscription data
        print("\nStep 5: Attempting to insert data into 'fact_subscriptions'...")
        try:
            # To demonstrate the savepoint, we will intentionally corrupt one record
            # to make this step fail. In the real world, this could be any data error.
            print("   - Intentionally corrupting one record to simulate a failure...")
            subscription_records[20][18] = 'invalid_decimal' # Corrupt 'monthly_charges' for the 21st record

            sub_sql = "INSERT INTO fact_subscriptions (customer_id, tenure_months, has_phone_service, has_multiple_lines, internet_service_type, has_online_security, has_online_backup, has_device_protection, has_tech_support, has_streaming_tv, has_streaming_movies, contract_type, paperless_billing, payment_method, monthly_charges, total_charges, churn_status) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
            cursor.executemany(sub_sql, subscription_records)
            print(f"{cursor.rowcount} records prepared for 'fact_subscriptions'.")

        except mysql.connector.Error as err:
            print(f"\nStep 6: CAUGHT EXPECTED ERROR during subscription insert: {err}")
            print("Rolling back to SAVEPOINT 'after_customers_loaded'...")
            cursor.execute("ROLLBACK TO SAVEPOINT after_customers_loaded")
            print("Partial rollback complete. Only 'dim_customers' data will be saved.")

        # Step 7: Commit the transaction
        print("\nStep 7: Committing the transaction.")
        cnx.commit()
        print("Transaction committed successfully.")

        # --- Verification ---
        print("\n--- Verifying final database state ---")
        cursor.execute("SELECT COUNT(*) FROM dim_customers")
        print(f"Record count in 'dim_customers': {cursor.fetchone()[0]} (Should be > 0)")
        cursor.execute("SELECT COUNT(*) FROM fact_subscriptions")
        print(f"Record count in 'fact_subscriptions': {cursor.fetchone()[0]} (Should be 0)")

    except mysql.connector.Error as err:
        print(f"\nA critical database error occurred: {err}")
        if cnx:
            print("Rolling back the entire transaction.")
            cnx.rollback()
    finally:
        if cnx and cnx.is_connected():
            cursor.close()
            cnx.close()
            print("\nMySQL connection is closed.")

if __name__ == "__main__":
    load_data_with_savepoint()
