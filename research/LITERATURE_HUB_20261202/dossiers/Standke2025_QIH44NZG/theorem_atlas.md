# Standke 与 Kimelfeld（2025）定理索引

| 位置 | 结论 | 适用条件 | 对当前项目的意义 |
|---|---|---|---|
| Fig.1, p.3–4 | 聚合函数对应不同可处理前沿：SUM/COUNT 为 ∃-hierarchical；MIN/MAX/CDist 为 all-hierarchical；AVG/quantile 为 q-hierarchical；has-duplicates 为 sq-hierarchical | 无自连接 CQ、局部 τ | 直接说明 COUNT DISTINCT、AVG 不能沿用 COUNT 的层次条件 |
| Theorem 3.1, p.8 | 非 ∃-hierarchical CQ 上，任意非平凡 AggCQ 的 Shapley 为 FP#P-complete | 无自连接；非恒定聚合 | 继承 Livshits 的基础困难边界 |
| Proposition 3.2 / Theorem 3.3, p.8 | 常值 τ 且聚合对单例恒定时，可归约到 Boolean Shapley；非 all-hierarchical 对 Min/Max/CDist 等导致困难 | `α({c})≠0` | 可用于最小反例构造，但不能跳过玩家语义核验 |
| Theorem 4.1, p.10 | Min/Max/COUNT DISTINCT 在 all-hierarchical CQ 上对所有局部 τ 多项式可解，外部则存在 FP#P-hard τ | 无自连接、局部 τ | 说明 DISTINCT 与 MIN/MAX 需要更强查询结构 |
| Theorem 5.1, p.12 | AVG/quantile 的精确前沿是 q-hierarchical；非 q-hierarchical 存在 FP#P-hard 局部 τ | `q∈(0,1)`、无自连接、局部 τ | 对比例/平均型评分是重要审计参照 |
| Section 6, p.15–16 | has-duplicates 的前沿进一步收紧到 sq-hierarchical | 特定重复检测聚合 | 与 HAVING/重复路径的语义边界相关 |
