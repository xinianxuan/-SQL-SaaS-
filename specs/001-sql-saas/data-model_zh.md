# SaaS业务健康度分析数据模型

本文档描述了项目的数据模型，该模型遵循简化的星型模式，其中包含一个客户维度表和一个订阅事实表。

## `dim_customers`

此表存储客户的人口统计信息。

**SQL 模式：**
```sql
CREATE TABLE dim_customers (
    customer_id VARCHAR(255) PRIMARY KEY, -- 客户唯一标识
    gender VARCHAR(10),                   -- 性别
    is_senior_citizen INT,                -- 是否为老年人 (1 表示是, 0 表示否)
    has_partner INT,                      -- 是否有伴侣 (1 表示是, 0 表示否)
    has_dependents INT                    -- 是否有家属 (1 表示是, 0 表示否)
);
```

## `fact_subscriptions`

此表存储与客户订阅、费用和流失状态相关的信息。

**SQL 模式：**
```sql
CREATE TABLE fact_subscriptions (
    customer_id VARCHAR(255) PRIMARY KEY REFERENCES dim_customers(customer_id),
    tenure_months INT,                    -- 在网时长（月）
    contract_type VARCHAR(50),            -- 合同类型 (例如, 'Month-to-month', 'One year')
    payment_method VARCHAR(50),           -- 支付方式
    paperless_billing INT,                -- 是否无纸化账单 (1 表示是, 0 表示否)
    monthly_charges DECIMAL(10, 2),       -- 月度费用 (MRR的核心)
    total_charges DECIMAL(10, 2),         -- 总费用
    churn_status INT,                     -- 是否流失 (1 表示是, 0 表示否)
    -- 以下是增值服务字段
    has_phone_service INT,
    has_multiple_lines INT,
    internet_service_type VARCHAR(50),
    has_online_security INT,
    has_online_backup INT,
    has_device_protection INT,
    has_tech_support INT,
    has_streaming_tv INT,
    has_streaming_movies INT
);
```