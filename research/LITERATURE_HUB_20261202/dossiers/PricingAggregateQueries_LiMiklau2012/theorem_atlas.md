# Pricing Aggregate Queries：定理与复杂度

| PDF位置 | 内容 | 适用条件 |
|---|---|---|
| p.1–2，Definition 1–3 | 数据向量、线性查询和查询矩阵；COUNT/SUM/AVG、分组/直方图可表示为线性组合 | 单关系、固定 cell 条件、线性聚合 |
| p.2，Definition 4–6 | 条件价格、查询 span 和 rank | 查询答案可通过线性组合导出 |
| p.3，Theorem 2 | 从基础价格函数推导任意查询的价格，对任意查询计算该价格为 NP-complete | 论文给定的价格推导规则 |
| p.4，Theorem 4 | Price deduction 产生无套利价格 | 已知查询集及其价格，span 约束 |
| p.4–5，Theorem 5 | 检查给定价格是否与推导价格一致、计算条件价格均为 NP-complete | 一般查询集 |
| p.5，Theorem 6 / 8 | 连续价格函数下的估计算法，以及基于 rank 的归纳定价复杂度 | 特定价格结构/基础查询集 |
| p.6，Theorem 9 | 判断是否存在同时无遗憾、无套利且符合给定价格的函数为 NP-complete | 给定若干查询和价格 |
