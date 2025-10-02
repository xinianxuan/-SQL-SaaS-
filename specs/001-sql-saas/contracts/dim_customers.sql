CREATE TABLE dim_customers (
    customer_id VARCHAR(255) PRIMARY KEY, -- 客户唯一标识
    gender VARCHAR(10),                   -- 性别
    is_senior_citizen INT,                -- 是否为老年人 (1 for Yes, 0 for No)
    has_partner INT,                      -- 是否有伴侣 (1 for Yes, 0 for No)
    has_dependents INT                    -- 是否有家属 (1 for Yes, 0 for No)
);