
import mysql.connector
from mysql.connector import errorcode
import os

# --- Privileged User Configuration ---
# This script must run as a user with permissions to create other users and roles (e.g., 'root').
# It securely reads credentials from environment variables.
DB_USER = os.environ.get("DB_USER", "root")
DB_PASSWORD = os.environ.get("DB_PASSWORD")
DB_HOST = os.environ.get("DB_HOST", "127.0.0.1")
DB_NAME = os.environ.get("DB_NAME", "sql_practise")

# Path to the SQL script that defines the roles and permissions
ROLES_SQL_SCRIPT = "scripts/setup_roles.sql"

def execute_sql_from_file(cursor, filepath):
    """
    Reads and executes a multi-statement SQL script.
    """
    print(f"Reading SQL commands from {filepath}...")
    with open(filepath, 'r') as f:
        # The multi=True argument is essential for executing a script with multiple statements.
        results = cursor.execute(f.read(), multi=True)
        statement_count = 0
        for result in results:
            statement_count += 1
            # This loop is necessary to ensure all statements in the script are executed.
        print(f"Executed {statement_count} SQL statements.")

def main():
    """
    Connects to MySQL as a privileged user and runs the role setup script.
    """
    if not DB_PASSWORD:
        print("Error: DB_PASSWORD environment variable is not set for the admin user.")
        print("Please set it before running the script: export DB_PASSWORD='your_password'")
        return

    try:
        # Connect to the specific database
        cnx = mysql.connector.connect(user=DB_USER, password=DB_PASSWORD, host=DB_HOST, database=DB_NAME)
        cursor = cnx.cursor()
        print(f"Successfully connected to database '{DB_NAME}' as privileged user '{DB_USER}'.")

        # Execute the role and permission setup script
        execute_sql_from_file(cursor, ROLES_SQL_SCRIPT)

        print("\nRole and user setup complete.")
        print("You can now test the permissions by connecting with 'sales_user' or 'manager_user'.")

    except mysql.connector.Error as err:
        print(f"A database error occurred: {err}")
    finally:
        if 'cnx' in locals() and cnx.is_connected():
            cursor.close()
            cnx.close()
            print("MySQL connection is closed.")


if __name__ == "__main__":
    main()
