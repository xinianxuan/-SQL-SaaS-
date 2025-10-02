# 任务：SaaS业务健康度诊断与增长策略分析

**输入**：来自 `/specs/001-sql-saas/` 的设计文档
**先决条件**：plan.md, research.md, data-model.md, contracts/

## 阶段 3.1：设置
- [ ] T001 [P] 创建MySQL数据库 `saas_analytics`。
- [ ] T002 [P] 使用 `specs/001-sql-saas/contracts/dim_customers.sql` 创建 `dim_customers` 表。
- [ ] T003 [P] 使用 `specs/001-sql-saas/contracts/fact_subscriptions.sql` 创建 `fact_subscriptions` 表。
- [ ] T004 创建脚本 `scripts/load_data.sh`，用于将CSV文件中的数据加载到MySQL数据库。

## 阶段 3.2：核心实现与测试 (TDD)

### MRR计算
- [ ] T005 创建测试脚本 `tests/test_mrr.sql`，用于验证MRR计算。
- [ ] T006 创建SQL查询 `src/queries/calculate_mrr.sql`，用于计算月度经常性收入 (MRR)。

### 流失率计算
- [ ] T007 创建测试脚本 `tests/test_churn_rate.sql`，用于验证流失率计算。
- [ ] T008 创建SQL查询 `src/queries/calculate_churn_rate.sql`，用于计算客户流失率。

### ARPU计算
- [ ] T009 创建测试脚本 `tests/test_arpu.sql`，用于验证ARPU计算。
- [ ] T010 创建SQL查询 `src/queries/calculate_arpu.sql`，用于计算每用户平均收入 (ARPU)。

### 深度分析
- [ ] T011 创建SQL查询 `src/queries/churn_attribution.sql`，用于流失归因分析。
- [ ] T012 创建SQL查询 `src/queries/customer_segmentation.sql`，用于客户细分。

## 阶段 3.3：完善
- [ ] T013 [P] 为 `src/queries/` 中的所有SQL脚本添加注释。
- [ ] T014 [P] 编写最终分析报告 `analysis_report.md`，总结SQL查询的结果。

## 依赖关系
- 设置任务 (T001-T004) 必须在所有其他任务之前完成。
- 对于每个功能 (MRR, 流失, ARPU)，测试任务 (例如, T005) 必须在实现任务 (例如, T006) 之前完成。
- 核心实现任务 (T006, T008, T010, T011, T012) 应该在完善任务 (T013, T014) 之前完成。

## 并行示例
```
# 设置任务 T001, T002 和 T003 可以并行运行：
任务: "创建MySQL数据库 saas_analytics。"
任务: "使用 specs/001-sql-saas/contracts/dim_customers.sql 创建 dim_customers 表。"
任务: "使用 specs/001-sql-saas/contracts/fact_subscriptions.sql 创建 fact_subscriptions 表。"
```