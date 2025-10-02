
import mysql.connector
from mysql.connector import errorcode
import os

# --- Database Configuration ---
DB_USER = os.environ.get("DB_USER", "root")
DB_PASSWORD = os.environ.get("DB_PASSWORD")
DB_HOST = os.environ.get("DB_HOST", "127.0.0.1")
DB_NAME = os.environ.get("DB_NAME", "sql_practise")

def demonstrate_savepoints():
    """
    Demonstrates the use of SAVEPOINT for partial rollbacks within a transaction.
    """
    if not DB_PASSWORD:
        print("Error: DB_PASSWORD environment variable is not set.")
        return

    try:
        cnx = mysql.connector.connect(user=DB_USER, password=DB_PASSWORD, host=DB_HOST, database=DB_NAME)
        cursor = cnx.cursor()
        print("Successfully connected to the database.")

        # --- Start of Transaction ---
        print("\n--- Starting a new transaction ---")
        
        # For this demo, let's first clean up any data from previous runs
        print("Cleaning up demo data from previous runs...")
        cursor.execute("DELETE FROM fact_subscriptions WHERE customer_id IN ('demo_user_1', 'demo_user_2_fail');")
        cursor.execute("DELETE FROM dim_customers WHERE customer_id IN ('demo_user_1', 'demo_user_2_fail');")
        print("Cleanup complete.")

        # Step 1: Insert a new customer. This part should succeed.
        print("\nStep 1: Inserting a new valid customer ('demo_user_1')...")
        customer_sql = "INSERT INTO dim_customers (customer_id, gender, is_senior_citizen, has_partner, has_dependents) VALUES (%s, %s, %s, %s, %s)"
        customer_data = ('demo_user_1', 'Male', 0, 1, 1)
        cursor.execute(customer_sql, customer_data)
        print("Successfully inserted 'demo_user_1' into 'dim_customers'.")

        # Step 2: Create a SAVEPOINT.
        # This marks a point in the transaction that we can roll back to.
        print("\nStep 2: Creating SAVEPOINT 'before_subscription_insert'.")
        cursor.execute("SAVEPOINT before_subscription_insert")

        # Step 3: Attempt to insert subscription data. We will simulate an error here.
        print("\nStep 3: Attempting to insert subscription data. This part will fail.")
        try:
            # This first insert is fine
            sub_sql_1 = "INSERT INTO fact_subscriptions (customer_id, tenure_months, monthly_charges) VALUES (%s, %s, %s)"
            sub_data_1 = ('demo_user_1', 1, 50.0)
            cursor.execute(sub_sql_1, sub_data_1)
            print("   - Successfully inserted subscription for 'demo_user_1'.")

            # This second insert will cause an error.
            # We'll simulate a data validation error by raising an exception.
            print("   - Simulating an error during the insert of 'demo_user_2_fail'...")
            raise ValueError("Simulated data validation error")

        except Exception as e:
            # Step 4: An error occurred. Roll back to the savepoint.
            print(f"\nStep 4: Caught an error ('{e}').")
            print("Rolling back to SAVEPOINT 'before_subscription_insert'...")
            cursor.execute("ROLLBACK TO SAVEPOINT before_subscription_insert")
            print("Partial rollback complete. The failed subscription insert is undone, but the new customer remains.")

        # Step 5: Commit the transaction.
        # This will permanently save all changes made since the transaction started,
        # except for the parts that were rolled back.
        print("\nStep 5: Committing the transaction.")
        cnx.commit()
        print("Transaction committed.")

        # --- Verification ---
        print("\n--- Verifying final database state ---")
        
        # Check for the customer created in Step 1. It should exist.
        cursor.execute("SELECT customer_id FROM dim_customers WHERE customer_id = 'demo_user_1'")
        result1 = cursor.fetchone()
        if result1:
            print(f"Verification PASSED: 'demo_user_1' exists in 'dim_customers'.")
        else:
            print(f"Verification FAILED: 'demo_user_1' does not exist in 'dim_customers'.")

        # Check for the subscription from Step 3. It should NOT exist due to the rollback.
        cursor.execute("SELECT customer_id FROM fact_subscriptions WHERE customer_id = 'demo_user_1'")
        result2 = cursor.fetchone()
        if not result2:
            print(f"Verification PASSED: Subscription for 'demo_user_1' does not exist (rollback was successful).")
        else:
            print(f"Verification FAILED: Subscription for 'demo_user_1' exists (rollback failed).")


    except mysql.connector.Error as err:
        print(f"A database error occurred: {err}")
        if 'cnx' in locals() and cnx.is_connected():
            print("Rolling back the entire transaction.")
            cnx.rollback()
    finally:
        if 'cnx' in locals() and cnx.is_connected():
            cursor.close()
            cnx.close()
            print("\nMySQL connection is closed.")


if __name__ == "__main__":
    demonstrate_savepoints()
