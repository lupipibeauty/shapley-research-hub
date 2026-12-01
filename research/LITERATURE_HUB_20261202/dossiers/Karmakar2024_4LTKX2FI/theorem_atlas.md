# Karmakar 等（2024）定理索引

|位置|结论|适用条件|对当前项目意义|
|---|---|---|---|
| Theorem 3.1, p.4–5 | expected Shapley-like score 可多项式归约到 Boolean expected value | 系数函数 tractable | 将 Shapley 计算连接到模型计数/概率查询 |
| Corollary 3.7, p.9 | 对 reasonable Boolean function 类，expected Shapley 与 expected value 多项式等价 | `φ(∅)` 可多项式计算 | 强化“来源电路是核心计算对象”判断 |
| Corollary 3.12, p.9 | 在闭包条件下，expected Banzhaf 与 expected value 等价 | 对条件化及新变量 conjunction/disjunction 闭包 | 不直接适用任意 SQL 整表评分 |
| Theorem 4.3, p.11 | d-D circuit 上 Algorithm 1 精确计算 expected score，复杂度 `O(|C|·|V|^5 + T_c(|V|)·|V|^2)`（忽略算术成本） | tight d-D circuit、tractable coefficient | 记录状态维度和电路规模，不可只报告联盟数 |
| Theorem 4.5, p.11 | expected Banzhaf 在 d-D 上 `O(|C|·|V|)` | d-D circuit | 与 Shapley 的高次多项式成本区分 |
| Theorem 5.2/Cor.5.3, p.14 | 概率数据库 expected Shapley 与概率查询评估多项式等价 | Boolean query provenance | 可作 ProvSQL/知识编译审计基线 |
