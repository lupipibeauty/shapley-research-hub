# Distributional Shapley：定理图谱

| 原文位置 | 结果 | 假设 |
|---|---|---|
| 正文 p.3–5，Proposition 1 | 用 ridge estimator 的矩阵更新表达加入目标点后的期望效用差 | ridge、数据分布和可积性 |
| 正文 p.5–7，Theorem 2 | 线性回归/Gaussian 输入下给出 DShapley 的解析累加表达 | Gaussian 输入、最小样本规模、ridge 参数 |
| 正文 p.7–9，Theorem 3 / Corollary 4 | 对一般 sub-Gaussian/二分类给出 DShapley 上下界 | 特征协方差谱、sub-Gaussian、模型条件 |
| 正文 p.9–10，Theorem 5 | 非参数密度估计的 DShapley 表达和计算形式 | 密度估计设置 |
| PDF p.11–15 | 算法3–5与合成/真实数据实验 | 仅 ML 任务，不是关系查询 |
