# Livshits 等（2021）定理与复杂度索引

| 位置 | 结论 | 适用条件 | 对当前项目的意义 |
|---|---|---|---|
| p.9, Theorem 9 | 无自连接 Boolean CQ：层次查询可多项式计算；非层次查询 FP#P-complete | endogenous facts 按元组，Boolean 目标 | 可作为来源结构基线；不能越过玩家重定义直接套用 |
| p.10–11, Eq. (4), Theorem 11 | 通过各联盟大小的满足子集计数 `|Sat(D',q,k)|` 计算 Shapley；层次 CQ 的 `CntSat` 动态规划为多项式 | Boolean CQ，层次条件成立 | 说明来源计数和 Shapley 权重可以分离 |
| p.12–13, Lemma 12 | `q_RST` 可归约到二部图独立集计数 | 非层次 CQ | 是交叉 JOIN 结构的理论警示，不是任意 bag COUNT 的自动困难证明 |
| p.14, Theorem 13 | 非层次 CQ 上的 aggregate-relational query（除常数聚合外）FP#P-complete | 无自连接、特定聚合语义 | 与 DISTINCT/HAVING/整表价值需要分别核对 |
| p.14, Corollary 15 | 层次 CQ + `sum<phi>`（含 COUNT）多项式可处理 | 层次 CQ，局部单调求和 | 直接支持部分 COUNT/SUM 来源层 |
| p.14, Proposition 16 | 单原子 MAX/MIN 多项式可处理 | 单原子 | 不能推出多层联合报表的 MAX/MIN 复杂度 |
| p.15–16, Cor. 18–19 | 对单调 Boolean、固定 CQ 及同号 sum<phi> 给出 FPRAS | 近似计算条件 | 可作为大规模近似基线，不等同于精确算法 |
