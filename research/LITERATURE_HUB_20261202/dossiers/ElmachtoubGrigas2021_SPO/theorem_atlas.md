# 定理与证明地图

| 位置 | 结果 | 已核验内容 | 边界 |
|---|---|---|---|
| p.12 | Proposition 1 | 在 `S=[-1/2,1/2]、c∈{-1,1}` 的特例，SPO 损失退化为 0--1 分类损失。 | 仅特例。 |
| p.16 | Proposition 2 | SPO 可写作含标量 `α` 的对偶/极限表示。 | 依赖紧凸 `S` 与强对偶。 |
| p.18 | Proposition 3 | SPO+ 上界 SPO、对预测凸，给出次梯度。 | 一般非光滑。 |
| p.18 | Proposition 4 | 同一二分类特例中 SPO+ 为 hinge loss。 | 仅特例。 |
| p.21,40--42 | Theorem 1 | 在唯一最优、条件分布以均值中心对称且连续、`S` 有内部等条件下，SPO+ 对 SPO Fisher 一致，风险最小者为 `E[c|x]`。 | 不满足任一分布条件时不保证。 |
| p.22--23,41--42 | Propositions 5--6 | 描述 SPO/SPO+ 风险最小者；连续和中心对称都不可省略。 | 文中附反例。 |
| p.25,43 | Proposition 7 | 多面体 `S={w:Aw≥b}` 下，线性预测的正则化 SPO+ ERM 可用 LP 对偶重构。 | 需显式约束描述。 |
| p.44 | Proposition 8 / Algorithm 1 | 随机次梯度及其收敛口径。 | 每迭代须调用 oracle。 |
