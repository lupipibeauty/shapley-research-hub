# IUSV 算法重建

1. 按 coalition plan 执行关系组装；对每个输出 tuple 记录所有 synthesis。
2. 删除真超集，保留 minimal syntheses。
3. 若只有 single-owner syntheses，使用定理3；若只有唯一 multi-owner synthesis，使用定理4。
4. 一般情形按焦点 owner 划分 `W_u` 与 `W̄_u`，用 SC 的 `ν-τ` 容斥或 SL 的子集查表。
5. 用 `γ` 比较 `|U_t|` 与 `max(m_u,m_u m̄_u)`，选择更小的指数项。
6. 按定理1将所有 tuple 的支付相加，得到 owner 的整表支付。

禁止事项：不能先枚举整表 Shapley 再构造 synthesis；不能把重复 grounding 自动当成独立结果 tuple；不能把 owner 游戏结果改写成记录玩家结果。
