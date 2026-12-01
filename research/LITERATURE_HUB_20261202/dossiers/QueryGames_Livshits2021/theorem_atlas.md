# Query Games in Databases：定理与复杂度图谱

| 原文位置 | 结论 | 适用条件 | 对当前研究的含义 |
|---|---|---|---|
| PDF p.4，Theorem 4.1 | 固定、无 self-join 的 Boolean CQ：hierarchical 时目标元组 Shapley 可在数据库大小多项式时间计算；否则为 #P-complete | Boolean CQ、无 self-join；hierarchical 按变量所出现原子集合的包含/不交条件定义 | 只能用于满足同一玩家与同一 Boolean 查询目标的子问题 |
| PDF p.5，算法段 | hierarchical 情形归约为按联盟大小统计满足查询的元组子集数，再按 Shapley 权重加总 | 仍是上述 CQ 条件 | 暗示“按统计状态计数”是经典基线，但需证明状态保持充分 |
| PDF p.6，Corollary 4.3 | 对 `sum{{x | Q'(D)}}`，若底层 CQ hierarchical 且无 self-join，Shapley 可多项式时间计算 | 非负/数值加和可用线性期望分解；底层 CQ 条件不变 | 对 V1 的逐坐标线性部分有直接参考，但整表 V2 不能自动适用 |
| PDF p.6，Proposition 4.4 / Corollary 4.5 | 固定 UCQ 满足 gap property，因此存在加法和乘法 FPRAS | Boolean UCQ；无须 self-join 假设 | 只说明近似可行，不等于完整整表价值的精确算法 |
| PDF p.7，Proposition 4.6 | 允许安全否定的固定 UCQ 仍有 additive FPRAS，但 gap property 可能失效 | 含安全否定 | HAVING、NULL 和差分评分不能直接视作正 UCQ |
| PDF p.5–7 | 论文明确指出 aggregate query 的一般层次情形仍有开放问题；单原子 MAX/MIN 有特殊可处理例子 | 聚合函数和底层 CQ 必须分别核对 | 不能把 hierarchical 语法直接推广到比例、几何平均或门槛整表评分 |

## 重要边界

论文示例说明：`q()` 与 `q(x)` 的复杂度语义不同；self-join 的查询不落入 Theorem 4.1 的直接前提，作者只能用归约另行说明某些情形的困难。
