# 定理与证明审计

| 位置 | 结果 | 证明核心 | 对当前研究的含义 |
|---|---|---|---|
| Proposition 3.1, PDF p.4 | 对任意 Boolean query，Shapley(q) 可多项式时间归约到概率查询评估 PQE(q) | 按联盟大小分组得到 #Slices；给内生事实概率 z/(1+z)，用 n+1 个不同 z 构造 Vandermonde 方程恢复各层 #Slices | 支持“若同目标查询的 TID 概率计算可处理，则 Shapley 可处理”；不直接覆盖 V1/V2 |
| Corollary 3.2, p.4 | safe UCQ 的 Shapley 数据复杂度为多项式 | 结合安全 UCQ 的 PQE 可处理性 | 需要证明当前 SQL 及玩家绑定属于同一 safe UCQ 类 |
| Proposition 4.4, p.6 | 给定表示 lineage 的 d-D 电路，可在电路大小多项式时间计算事实 Shapley | 对目标事实分别置 1/0，按电路门计算 #SAT_k，再带入 Shapley 权重 | 可作来源编译基线；复杂度以已编译电路大小计，不包含编译必然多项式 |
| Lemma 4.5, p.6–7 | d-D 电路的 #SAT_k 可多项式计算 | 对每个门维护各联盟大小的满足赋值数；可分解 AND 用卷积，deterministic OR 用加法 | 解释来源电路为何可共享统计，但仍是 Boolean 目标 |
| Section 5, pp.7–9 | CNF Proxy 只做排序启发式 | 由 CNF 子句出现次数和替代项数构造代理值 | 不能将排序代理当作精确 Shapley |

证明证据：PDF p.4 给出 Proposition 3.1 的 #Slices/Vandermonde 归约；p.6–7 给出 d-D 电路、#SAT_k 动态规划和 Proposition 4.4 的证明骨架；正文明确说明算法对电路大小多项式，但 lineage 编译可能内存爆炸（pp.1–2、8–9）。
