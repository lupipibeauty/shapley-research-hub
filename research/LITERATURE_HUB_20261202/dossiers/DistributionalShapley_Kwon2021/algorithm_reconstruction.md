# Distributional Shapley：方法重建

1. 指定数据分布、目标点、学习器和 utility。
2. 对每个 coalition size j 计算/估计目标点加入后的期望 marginal contribution。
3. 对 j=0,…,m−1 求平均，得到 DShapley。
4. 在线性回归中用矩阵逆更新和分布矩计算；二分类和密度估计使用上下界或 Monte Carlo。
5. 实验把解析/近似 DShapley 与采样估计在合成及真实数据上比较。

此方法不是数据库来源编译算法，且不使用 D1-P 的 SQL 联盟语义。
