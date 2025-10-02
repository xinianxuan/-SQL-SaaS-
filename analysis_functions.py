
import mysql.connector
from mysql.connector import errorcode
import os
from functools import lru_cache
import time

# --- Database Configuration ---
# Reads credentials from environment variables for security.
DB_USER = os.environ.get("DB_USER", "root")
DB_PASSWORD = os.environ.get("DB_PASSWORD")
DB_HOST = os.environ.get("DB_HOST", "127.0.0.1")
DB_NAME = os.environ.get("DB_NAME", "sql_practise")

def get_db_connection():
    """Establishes and returns a database connection."""
    if not DB_PASSWORD:
        raise ValueError("DB_PASSWORD environment variable is not set.")
    try:
        cnx = mysql.connector.connect(user=DB_USER, password=DB_PASSWORD, host=DB_HOST, database=DB_NAME)
        return cnx
    except mysql.connector.Error as err:
        print(f"Error connecting to database: {err}")
        return None

@lru_cache(maxsize=None)
def calculate_retention_rate():
    """
    Calculates the customer retention rate from the database.
    The @lru_cache decorator automatically caches the result. The first time
    this function is called, it will connect to the database and run the query.
    Subsequent calls will return the cached result instantly without
    hitting the database again.
    """
    print("\n--- EXECUTING: calculate_retention_rate() ---")
    print("Connecting to the database and running query (this should only happen once)...")
    
    retention_rate = None
    cnx = get_db_connection()
    if not cnx:
        return "Database connection failed."

    try:
        cursor = cnx.cursor()
        # Retention Rate = (Number of Active Customers / Total Customers) * 100
        query = """
        SELECT (SUM(CASE WHEN churn_status = 0 THEN 1 ELSE 0 END) / COUNT(*)) * 100
        FROM fact_subscriptions;
        """
        cursor.execute(query)
        result = cursor.fetchone()
        if result:
            retention_rate = result[0]
        
        cursor.close()
    except mysql.connector.Error as err:
        print(f"SQL Error: {err}")
    finally:
        if cnx.is_connected():
            cnx.close()
            
    # Simulate a delay to emphasize the caching effect
    time.sleep(2) 
    
    print("--- Calculation complete ---")
    return retention_rate

def main():
    """
    Demonstrates the use of the cached analysis function.
    """
    print("--- Caching Demonstration ---")
    
    # First call: This will be slow as it connects to the DB and runs the query.
    print("\n1. First call to the function:")
    start_time = time.time()
    rate1 = calculate_retention_rate()
    end_time = time.time()
    if rate1 is not None:
        print(f"   Result: Customer Retention Rate is {rate1:.2f}%")
    print(f"   Time taken: {end_time - start_time:.2f} seconds.")

    # Second call: This should be almost instantaneous as it will use the cache.
    print("\n2. Second call to the function:")
    start_time = time.time()
    rate2 = calculate_retention_rate()
    end_time = time.time()
    if rate2 is not None:
        print(f"   Result: Customer Retention Rate is {rate2:.2f}% (from cache)")
    print(f"   Time taken: {end_time - start_time:.4f} seconds (result was cached).")
    
    # The cache can be inspected
    print("\nCache Info:", calculate_retention_rate.cache_info())


if __name__ == "__main__":
    if not DB_PASSWORD:
        print("Error: DB_PASSWORD environment variable is not set.")
        print("Please set it before running the script: export DB_PASSWORD='your_password'")
    else:
        main()
