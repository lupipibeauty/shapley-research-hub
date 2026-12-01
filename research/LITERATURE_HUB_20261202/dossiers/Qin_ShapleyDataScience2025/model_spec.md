# Qin 等（2025）综述的知识结构

综述从标准合作博弈`(N,v)`和四个公理出发，按“模型无关近似—模型特定精确/快速方法—扩展指标—应用”组织文献。标准Shapley式(1)对每个玩家枚举不含该玩家的联盟，权重为`|S|!(n-|S|-1)!/n!`。

## 方法分类

- 模型无关：随机排列/Random Order Value、Monte Carlo、KernelSHAP/Least Squares Value、多线性扩展采样。
- 模型特定：线性模型LinearSHAP（式(5)闭式）、树模型TreeSHAP、深度模型DeepSHAP和梯度路径近似G-Shapley。
- 数据价值扩展：Data Shapley、Distributional Shapley、Beta Shapley、Weighted Shapley。
- 交互扩展：Shapley–Taylor、Faith-Shap。

## 当前课题定位

综述的“模型特定”指机器学习模型结构，不等于SQL来源电路或整表统计状态。它可支持研究协议中的标准Shapley、排列MC、线性分解和近似误差概念，但不能替代数据库领域定理。
