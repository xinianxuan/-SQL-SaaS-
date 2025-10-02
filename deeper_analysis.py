
import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt
import seaborn as sns

# --- Database Configuration ---
DB_CONFIG = {
    "user": "root",
    "host": "127.0.0.1",
    "password": "8852222Cqy",
    "database": "sql_practise"
}

def get_data(engine):
    """Fetches data from the database by joining the two tables."""
    print("Fetching data from the database...")
    query = """
    SELECT *
    FROM fact_subscriptions fs
    JOIN dim_customers dc ON fs.customer_id = dc.customer_id;
    """
    df = pd.read_sql(query, engine)
    print("Data fetched successfully.")
    return df

def analyze_tenure_churn(df):
    """Analyzes the relationship between customer tenure and churn."""
    print(
"--- Analyzing Tenure vs. Churn ---"
)

    # Create tenure bins
    bins = [0, 12, 24, 36, 48, 60, 72]
    labels = ['0-12', '13-24', '25-36', '37-48', '49-60', '61-72']
    df['tenure_group'] = pd.cut(df['tenure_months'], bins=bins, labels=labels, right=False)

    # Calculate churn rate per tenure group
    # Using .copy() to avoid SettingWithCopyWarning
    churn_by_tenure = df.groupby('tenure_group')['churn_status'].value_counts(normalize=True).unstack().copy()
    churn_by_tenure = churn_by_tenure.rename(columns={0: 'No Churn', 1: 'Churn'})
    churn_by_tenure['Churn Rate'] = churn_by_tenure['Churn'] * 100

    print("Churn Rate by Customer Tenure Group:")
    print(churn_by_tenure[['Churn Rate']])

    # Plotting the results
    plt.figure(figsize=(10, 6))
    sns.barplot(x=churn_by_tenure.index, y=churn_by_tenure['Churn Rate'], palette='viridis')
    plt.title('Churn Rate by Customer Tenure')
    plt.xlabel('Tenure Group (Months)')
    plt.ylabel('Churn Rate (%)')
    plt.savefig('churn_by_tenure.png')
    print("Plot saved to churn_by_tenure.png")


def analyze_services_churn(df):
    """Analyzes how having tech support or online security affects churn."""
    print("\n--- Analyzing Add-on Services vs. Churn ---")

    # Analyze churn for customers with and without Tech Support
    churn_by_tech_support = df.groupby('has_tech_support')['churn_status'].value_counts(normalize=True).unstack().copy()
    churn_by_tech_support['Churn Rate'] = churn_by_tech_support[1] * 100

    print("Churn Rate by Tech Support Subscription:")
    print(churn_by_tech_support[['Churn Rate']])

    # Analyze churn for customers with and without Online Security
    churn_by_online_security = df.groupby('has_online_security')['churn_status'].value_counts(normalize=True).unstack().copy()
    churn_by_online_security['Churn Rate'] = churn_by_online_security[1] * 100

    print("\nChurn Rate by Online Security Subscription:")
    print(churn_by_online_security[['Churn Rate']])

    # Plotting the results
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    sns.barplot(x=['No Tech Support', 'Has Tech Support'], y=churn_by_tech_support['Churn Rate'], ax=ax1, palette='plasma')
    ax1.set_title('Churn Rate by Tech Support')
    ax1.set_ylabel('Churn Rate (%)')

    sns.barplot(x=['No Online Security', 'Has Online Security'], y=churn_by_online_security['Churn Rate'], ax=ax2, palette='magma')
    ax2.set_title('Churn Rate by Online Security')
    ax2.set_ylabel('Churn Rate (%)')

    plt.tight_layout()
    plt.savefig('churn_by_services.png')
    print("Plot saved to churn_by_services.png")


def main():
    """
    Connects to the database, fetches data, and performs in-depth analysis.
    """
    try:
        engine = create_engine(f"mysql+mysqlconnector://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}/{DB_CONFIG['database']}")
        df = get_data(engine)

        # Perform and plot analyses
        analyze_tenure_churn(df)
        analyze_services_churn(df)

        print("\nIn-depth analysis complete. Check the console output and the generated .png files for results.")

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
