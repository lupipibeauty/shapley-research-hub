# ProvSQL 模型专题

## 研究对象

ProvSQL 是 PostgreSQL 扩展，目标是对 SQL 查询保留 provenance，并在 tuple-independent 数据库上计算概率。其查询模型覆盖关系代数、bag/multiset 语义、聚合和部分非单调操作。输入元组带有 provenance token，查询执行被改写为在 semiring 或 semimodule 上传播标注。

## 与 Shapley 的关系

论文本身不是 Shapley 论文，而是来源/概率基础设施。它可以为事实级 Boolean lineage、d-D 电路和模型计数提供工程入口，但不会自动计算当前逻辑记录包玩家的标准 Shapley。

## 关键边界

- Provenance token 通常对应物理 tuple，不等于逻辑记录包。
- bag 语义和 aggregation 由系统显式区分；COUNT、SUM、DISTINCT 不能混为 Boolean 存在性。
- provenance 电路的构造和概率求解分别计时；电路可构造不代表 Shapley 目标已经支持。
