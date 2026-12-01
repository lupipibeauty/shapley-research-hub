# Beta Shapley：定理/算法图谱

| 原文位置 | 结果 | 条件 |
|---|---|---|
| PDF p.3，Definition 1 | 以 coalition size j 定义目标数据点的 marginal contribution | 训练数据集合和 utility 固定 |
| PDF p.4，Definition 2 / Theorem 2 | semivalue 可由满足线性归一化的 size-weight 表示 | 放松 Shapley efficiency 后的权重框架 |
| PDF p.4–5，Proposition 3 | 不同 semivalue 权重在一般情形下可区分，Beta 权重形成统一族 | 线性/对称性条件 |
| PDF p.5–7，Theorem 4/5 | Beta Shapley 在渐近上降低噪声，并可选择有利于 subsampling 的权重 | 正则性、Hadamard differentiability 等统计条件 |
| PDF p.8–15 | Algorithm 1 与 MC 估计，噪声检测、子样本学习和增删点实验 | ML utility、训练/验证集和随机重复 |
