
import mysql.connector
from mysql.connector import errorcode
import os
import glob

# --- Database Configuration ---
DB_USER = os.environ.get("DB_USER", "root")
DB_PASSWORD = os.environ.get("DB_PASSWORD")
DB_HOST = os.environ.get("DB_HOST", "127.0.0.1")
DB_NAME = os.environ.get("DB_NAME", "sql_practise")

# The directory containing the analysis queries
QUERIES_DIR = "src/queries/"

def create_views_from_queries(cursor):
    """
    Finds all .sql files in the queries directory and creates a 
    corresponding SQL View for each one in the database.
    """
    print(f"Searching for query files in '{QUERIES_DIR}'...")
    
    # Find all .sql files in the specified directory
    query_files = glob.glob(os.path.join(QUERIES_DIR, '*.sql'))
    
    if not query_files:
        print("No .sql files found in the directory.")
        return

    for filepath in query_files:
        try:
            with open(filepath, 'r') as f:
                # Read the SQL query, removing any trailing semicolons or whitespace
                query_sql = f.read().strip().rstrip(';')

            # Create a descriptive view name from the filename
            # e.g., 'calculate_mrr.sql' -> 'v_calculate_mrr'
            base_name = os.path.basename(filepath)
            view_name = "v_" + os.path.splitext(base_name)[0]

            print(f"Creating or replacing view: '{view_name}'...")

            # Construct the CREATE OR REPLACE VIEW statement
            # This will create the view if it doesn't exist, or update it if it does.
            view_sql = f"CREATE OR REPLACE VIEW {view_name} AS\n{query_sql}"
            
            cursor.execute(view_sql)
            print(f"Successfully created/replaced view '{view_name}'.")

        except mysql.connector.Error as err:
            print(f"Error creating view from {filepath}: {err}")
        except Exception as e:
            print(f"An unexpected error occurred with {filepath}: {e}")


def main():
    """
    Connects to the database and runs the view creation process.
    """
    if not DB_PASSWORD:
        print("Error: DB_PASSWORD environment variable is not set.")
        print("Please set it before running the script: export DB_PASSWORD='your_password'")
        return

    try:
        cnx = mysql.connector.connect(user=DB_USER, password=DB_PASSWORD, host=DB_HOST, database=DB_NAME)
        cursor = cnx.cursor()
        print(f"Successfully connected to database '{DB_NAME}'.")

        create_views_from_queries(cursor)

        print("\nView creation process complete.")

    except mysql.connector.Error as err:
        print(f"A database error occurred: {err}")
    finally:
        if 'cnx' in locals() and cnx.is_connected():
            cursor.close()
            cnx.close()
            print("MySQL connection is closed.")


if __name__ == "__main__":
    main()
