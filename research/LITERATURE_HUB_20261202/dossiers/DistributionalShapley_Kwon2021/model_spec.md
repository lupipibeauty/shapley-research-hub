# Distributional Shapley：模型规格

Distributional Shapley 将固定训练集中的 Data Shapley 推广到从总体分布 `P_{X,Y}` 抽样的数据集。对目标点 `(x*,y*)`，utility 是在随机训练子集上训练模型后得到的期望预测性能；DShapley 对不同子集规模的边际贡献再取分布期望。

论文在 ridge/linear regression、binary classification 和 non-parametric density estimation 下给出解析式或上下界，利用数据分布、协方差、Gaussian/sub-Gaussian 假设和 Sherman–Morrison 等工具。

## 关系

它的随机性来自数据生成分布和学习算法，不是 SQL 联盟数据库。不能用它替代当前 D1-P 的精确联盟 Shapley，但可作为“记录增量在总体分布下的价值”对照。
