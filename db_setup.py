import mysql.connector
from mysql.connector import errorcode
import pandas as pd
from sqlalchemy import create_engine
import os

# --- Environment-based Configuration ---
# The script now reads credentials from environment variables for security.
DB_USER = os.environ.get("DB_USER", "root")
DB_PASSWORD = os.environ.get("DB_PASSWORD") # It's essential to set this environment variable
DB_HOST = os.environ.get("DB_HOST", "127.0.0.1")
DB_NAME = os.environ.get("DB_NAME", "sql_practise")

CSV_PATH = "/Users/qiyuanchen/Downloads/WA_Fn-UseC_-Telco-Customer-Churn.csv"

def create_database(cursor, db_name):
    """Creates a database if it does not exist."""
    try:
        cursor.execute(f"CREATE DATABASE {db_name} DEFAULT CHARACTER SET 'utf8'")
        print(f"Database '{db_name}' created successfully.")
    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_DB_CREATE_EXISTS:
            print(f"Database '{db_name}' already exists.")
        else:
            print(f"Error creating database: {err.msg}")
            exit(1)

def execute_sql_file(cursor, filepath):
    """Executes an SQL file to create tables."""
    with open(filepath, 'r') as f:
        sql_file = f.read()
    sql_commands = sql_file.split(';')
    for command in sql_commands:
        try:
            if command.strip() != '':
                cursor.execute(command)
        except mysql.connector.Error as err:
            if err.errno != errorcode.ER_TABLE_EXISTS_ERROR:
                print(f"Error creating tables: {err.msg}")

def load_data_transactional(engine):
    """Truncates tables and loads data from a CSV file in a single transaction."""
    print("\nStarting transactional data load...")
    try:
        with engine.begin() as connection: # This block is a single transaction.
            # Get the underlying DBAPI connection to execute raw SQL for truncate
            raw_conn = connection.connection
            cursor = raw_conn.cursor()
            
            print("Step 1: Truncating existing tables...")
            cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")
            cursor.execute("TRUNCATE TABLE fact_subscriptions;")
            cursor.execute("TRUNCATE TABLE dim_customers;")
            cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")
            cursor.close()
            print("Tables truncated successfully.")

            print("Step 2: Reading and transforming CSV data...")
            df = pd.read_csv(CSV_PATH)
            df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce').fillna(0)
            service_cols = [
                'Partner', 'Dependents', 'PaperlessBilling', 'PhoneService', 'Churn',
                'MultipleLines', 'OnlineSecurity', 'OnlineBackup', 'DeviceProtection',
                'TechSupport', 'StreamingTV', 'StreamingMovies'
            ]
            for col in service_cols:
                if col in df.columns:
                    df[col] = df[col].replace({'Yes': 1, 'No': 0, 'No phone service': 0, 'No internet service': 0})
            
            dim_customers = df[['customerID', 'gender', 'SeniorCitizen', 'Partner', 'Dependents']].copy()
            dim_customers.rename(columns={'customerID': 'customer_id', 'SeniorCitizen': 'is_senior_citizen', 'Partner': 'has_partner', 'Dependents': 'has_dependents'}, inplace=True)

            fact_subscriptions = df.drop(columns=['gender', 'SeniorCitizen', 'Partner', 'Dependents']).copy()
            fact_subscriptions.rename(columns={
                'customerID': 'customer_id', 'tenure': 'tenure_months', 'Contract': 'contract_type',
                'PaymentMethod': 'payment_method', 'PaperlessBilling': 'paperless_billing',
                'MonthlyCharges': 'monthly_charges', 'TotalCharges': 'total_charges', 'Churn': 'churn_status',
                'PhoneService': 'has_phone_service', 'MultipleLines': 'has_multiple_lines',
                'InternetService': 'internet_service_type', 'OnlineSecurity': 'has_online_security',
                'OnlineBackup': 'has_online_backup', 'DeviceProtection': 'has_device_protection',
                'TechSupport': 'has_tech_support', 'StreamingTV': 'has_streaming_tv', 'StreamingMovies': 'has_streaming_movies'
            }, inplace=True)
            print("Data transformation complete.")

            print("Step 3: Loading data into database...")
            dim_customers.to_sql('dim_customers', connection, if_exists='append', index=False)
            fact_subscriptions.to_sql('fact_subscriptions', connection, if_exists='append', index=False)
            print("Data successfully loaded into both tables.")
        
        # If the 'with' block completes without error, the transaction is automatically committed.
        print("\nTransaction committed successfully!")

    except Exception as e:
        # If any error occurs within the 'with' block, the transaction is automatically rolled back.
        print(f"\nAn error occurred: {e}")
        print("Transaction has been rolled back. The database is in its original state.")

def main():
    """Main function to set up the database and load data."""
    if not DB_PASSWORD:
        print("Error: DB_PASSWORD environment variable is not set.")
        print("Please set it before running the script: export DB_PASSWORD='your_password'")
        return

    try:
        cnx = mysql.connector.connect(user=DB_USER, password=DB_PASSWORD, host=DB_HOST)
        cursor = cnx.cursor()
        print("Successfully connected to MySQL server.")

        create_database(cursor, DB_NAME)
        cnx.database = DB_NAME

        print("\nCreating tables if they do not exist...")
        execute_sql_file(cursor, 'specs/001-sql-saas/contracts/dim_customers.sql')
        execute_sql_file(cursor, 'specs/001-sql-saas/contracts/fact_subscriptions.sql')
        print("Table check complete.")
        cursor.close()
        cnx.close()

        engine = create_engine(f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}")
        load_data_transactional(engine)

    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("\nAuthentication Error: Something is wrong with your user name or password.")
            print("Please check your DB_USER and DB_PASSWORD environment variables.")
        else:
            print(f"A database error occurred: {err}")
    finally:
        print("\nScript finished.")

if __name__ == "__main__":
    main()
