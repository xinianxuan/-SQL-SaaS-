# Data Model for SaaS Business Health Analysis

This document describes the data model for the project, which follows a simplified star schema with a dimension table for customers and a fact table for subscriptions.

## `dim_customers`

This table stores demographic information about customers.

**SQL Schema:**
```sql
CREATE TABLE dim_customers (
    customer_id VARCHAR(255) PRIMARY KEY, -- 客户唯一标识
    gender VARCHAR(10),                   -- 性别
    is_senior_citizen INT,                -- 是否为老年人 (1 for Yes, 0 for No)
    has_partner INT,                      -- 是否有伴侣 (1 for Yes, 0 for No)
    has_dependents INT                    -- 是否有家属 (1 for Yes, 0 for No)
);
```

## `fact_subscriptions`

This table stores information related to customer subscriptions, charges, and churn status.

**SQL Schema:**
```sql
CREATE TABLE fact_subscriptions (
    customer_id VARCHAR(255) PRIMARY KEY,
    tenure_months INT,                    -- 在网时长（月）
    contract_type VARCHAR(50),            -- 合同类型 (e.g., 'Month-to-month', 'One year')
    payment_method VARCHAR(50),           -- 支付方式
    paperless_billing INT,                -- 是否无纸化账单 (1 for Yes, 0 for No)
    monthly_charges DECIMAL(10, 2),       -- 月度费用 (MRR的核心)
    total_charges DECIMAL(10, 2),         -- 总费用
    churn_status INT,                     -- 是否流失 (1 for Yes, 0 for No)
    -- 以下是增值服务字段
    has_phone_service INT,
    has_multiple_lines INT,
    internet_service_type VARCHAR(50),
    has_online_security INT,
    has_online_backup INT,
    has_device_protection INT,
    has_tech_support INT,
    has_streaming_tv INT,
    has_streaming_movies INT,
    FOREIGN KEY (customer_id) REFERENCES dim_customers(customer_id)
);
```
