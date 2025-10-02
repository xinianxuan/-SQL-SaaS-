# SaaS业务健康度分析快速入门指南

本指南提供了如何设置数据库和加载项目数据的说明。

## 先决条件

*   PostgreSQL已安装并正在运行。
*   PostgreSQL客户端（例如 `psql` 或 DBeaver）可用。
*   原始数据集（例如 `telecom_customer_churn.csv`）可用。

## 设置步骤

1.  **创建数据库：**

    ```sql
    CREATE DATABASE saas_analytics;
    ```

2.  **连接到数据库：**

    ```bash
    psql -d saas_analytics
    ```

3.  **创建表：**

    运行 `contracts` 目录中的SQL脚本，创建 `dim_customers` 和 `fact_subscriptions` 表。

    ```bash
    psql -d saas_analytics -f specs/001-sql-saas/contracts/dim_customers.sql
    psql -d saas_analytics -f specs/001-sql-saas/contracts/fact_subscriptions.sql
    ```

4.  **加载数据：**

    加载数据的过程将取决于原始数据集的格式。假设数据是CSV文件，您可以使用PostgreSQL中的 `COPY` 命令。

    **注意：** 以下是一个概念性示例。实际脚本需要根据具体的CSV结构进行调整。

    ```sql
    -- 创建一个临时表来加载原始数据
    CREATE TEMPORARY TABLE raw_data (...);

    -- 将数据从CSV文件复制到临时表
    COPY raw_data FROM '/path/to/telecom_customer_churn.csv' WITH (FORMAT CSV, HEADER);

    -- 将数据从临时表插入到最终表中
    INSERT INTO dim_customers (customer_id, gender, is_senior_citizen, has_partner, has_dependents)
    SELECT ... FROM raw_data;

    INSERT INTO fact_subscriptions (...)
    SELECT ... FROM raw_data;
    ```