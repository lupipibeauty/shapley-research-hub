# Relation-Stratified Sampling：模型规格

论文研究关系数据库查询的 tuple-level Shapley-like value 估计。玩家是各基础关系中的 endogenous tuple；coalition 是选中的 tuple 子集；utility 是查询结果（示例为 TPC-H Q3 的 SUM revenue）。

核心观察是：仅按 coalition 总大小分层会忽略 JOIN 结构。论文把每个样本按关系组成向量 `s=(s1,…,sr)` 分层，其中 `sj` 表示来自第 j 个关系的 tuple 数量。

## 与当前主线的关系

RSS/ARSS 是关系结构感知的近似采样基线。它默认玩家按物理 tuple 分属关系，未证明对逻辑记录包、跨表共享玩家或 V1/V2 完整报表价值保持无偏；适配 D1-P 时必须重新定义关系计数向量和抽样目标。
