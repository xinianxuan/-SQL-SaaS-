
# SaaS Business Health SQL Analysis Project

This project provides a comprehensive backend system for analyzing the business health of a SaaS company using a SQL database. It includes data loading, security setup, performance optimizations, and multiple layers of analysis.

## Features

- **Database Setup:** Automatically creates the database schema and loads data from a CSV file.
- **Secure Configuration:** Uses environment variables to manage database credentials securely, preventing passwords from being hardcoded.
- **Role-Based Access Control (RBAC):** Includes scripts to create 'Manager' and 'Sales' roles with different permission levels in the database.
- **Transactional Data Loading:** Implements a robust data loading process with `SAVEPOINT`s to ensure data integrity even if parts of the import fail.
- **Core Metric Analysis:** Provides SQL queries to calculate key SaaS metrics like MRR, Churn Rate, and ARPU.
- **In-depth Analysis:** A Python script uses `pandas` and `matplotlib`/`seaborn` to perform deeper analysis on the drivers of churn (e.g., by customer tenure and services) and saves the results as plots.
- **Performance Caching:** Demonstrates how to use function caching (`@lru_cache`) to store the results of expensive queries, so they don't need to be re-run.
- **SQL Views:** Includes a script to create permanent SQL Views from the analysis queries for easy and direct access to metrics.

## Technology Stack

- **Database:** MySQL
- **Backend/Scripting:** Python 3
- **Key Python Libraries:**
  - `mysql-connector-python` (for database connection)
  - `pandas` (for data manipulation)
  - `SQLAlchemy` (to bridge pandas and the database)
  - `matplotlib` & `seaborn` (for plotting)

## File Structure

```
.
├── advanced_db_setup.py      # Main script for secure, transactional DB setup and data loading.
├── analysis_functions.py     # Demonstrates function caching for analysis.
├── analysis_report.md        # A summary of the analysis findings.
├── create_views.py           # Creates permanent SQL Views from the analysis queries.
├── deeper_analysis.py        # Performs in-depth analysis and generates plots.
├── manage_roles.py           # A Python runner to set up database roles and users.
├── scripts/
│   └── setup_roles.sql       # The core SQL script that defines user roles and permissions.
├── src/
│   └── queries/              # Contains all the individual SQL analysis queries.
└── ... (and other project files)
```

## How to Set Up and Run the Project

### 1. Prerequisites

- Python 3 installed.
- MySQL server installed and running.

### 2. Install Python Libraries

Install all the necessary libraries using pip:
```bash
pip install mysql-connector-python pandas sqlalchemy matplotlib seaborn
```

### 3. Configure Database Credentials

This project reads your MySQL password from an environment variable for security. You must set this in your terminal before running the scripts.

**On macOS/Linux:**
```bash
export DB_PASSWORD='your_mysql_password'
```

**On Windows (Command Prompt):**
```cmd
set DB_PASSWORD=your_mysql_password
```
*You can also set `DB_USER`, `DB_HOST`, and `DB_NAME` if they are different from the defaults (`root`, `127.0.0.1`, `sql_practise`).*

### 4. Run the Database Setup

This is the main setup script. It will create the database, create the tables, and load all the data from the CSV file. It uses the advanced `SAVEPOINT` logic.

```bash
python3 advanced_db_setup.py
```

### 5. Set Up User Roles (Optional)

If you want to create the `sales_user` and `manager_user` with different permissions, run the roles management script.

```bash
python3 manage_roles.py
```

### 6. Run the Analysis

Once the database is set up, you can run the various analysis scripts.

**To run the in-depth analysis and generate plots:**
```bash
python3 deeper_analysis.py
```
*This will create `churn_by_tenure.png` and `churn_by_services.png`.*

**To see the caching demonstration:**
```bash
python3 analysis_functions.py
```

**To create the SQL Views:**
```bash
python3 create_views.py
```
*After running this, you can connect to your database with any SQL client and run `SELECT * FROM v_calculate_mrr;` to get the latest MRR.* 
