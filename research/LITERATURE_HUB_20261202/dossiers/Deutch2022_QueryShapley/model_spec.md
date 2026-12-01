# Deutch 等（2022）：模型重建

## 1. 数据库、玩家与查询

论文研究关系数据库查询答案中的事实归因。数据库分成外生事实 D_x 与内生事实 D_n；内生事实是玩家。对 Boolean 查询 q，联盟把 D_n 的子集加入固定的 D_x，价值是 q(D_x∪S) 是否为真。非 Boolean 查询通过把输出元组固定为常量，转化为 residual Boolean query（PDF pp.2–4）。

## 2. Shapley 目标

对事实 f∈D_n，Shapley 值按所有 S⊆D_n\{f} 的边际答案变化加权。论文将答案依赖写成正 Boolean lineage \(\varphi_{q,D}\)：每个 grounding 产生一个合取子句，存在多个 grounding 时用析取连接；外生事实被替换为 1，缺失事实为 0（PDF pp.3–4）。

## 3. 适用前提

论文的复杂度分析固定查询、研究数据复杂度；对自连接无关的 Boolean CQ，层次化查询可处理，非层次化查询 FP#P-hard。论文进一步把 Shapley 归约到 tuple-independent probabilistic query evaluation，或在已有 d-D（deterministic and decomposable）电路上计算。该对象是单个查询答案的事实 Shapley，不是多坐标整表价值。

## 4. 对当前项目的映射风险

D1-P 的逻辑记录包可能同时绑定多个物理事实；若直接把每个物理 tuple 当变量，会改变玩家定义。Basic/OptionalAttribute、LEFT JOIN、COUNT/DISTINCT/HAVING 及 V1/V2 也不自动落入 Boolean lineage 游戏。必须先证明“逻辑玩家变量绑定”和“联盟价值等价”。
