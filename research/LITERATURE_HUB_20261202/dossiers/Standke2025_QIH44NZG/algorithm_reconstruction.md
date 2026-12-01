# 算法重建与适配边界

## 通用动态规划模板（p.8–10）

作者定义 `sum_k(A,D)`：所有恰含 `k` 个 endogenous facts 的子数据库上的聚合结果之和。对 all-hierarchical 查询，按 root variable 分区；若无 root variable，则拆成 cross product。核心是为每个子查询和子数据库设计 `P[Q',D']`，并实现 `combine_union` 与 `combine_product`，再由 `sum_k` 按 Shapley 权重汇总。

## COUNT DISTINCT / MIN / MAX

COUNT DISTINCT 可分解成每个取值的存在性指示器之和（Lemma 4.3, p.11），转化为 Boolean hierarchical CQ。MAX/MIN 使用按值和联盟大小索引的状态映射，维护最大值分布；all-hierarchical 下可通过 union/product 组合精确求解（p.11–12）。

## AVG / quantile

AVG 需要记录总和、数量以及小于/等于/大于某值的计数状态；论文给出 q-hierarchical 下的 DP（p.13–14）。这与当前 V1 的比例评分在结构上有相似处，但论文的 τ 是局部答案值函数，不能直接等同于跨坐标整表比例评分。

## 复现边界

本文复杂度是固定查询下的数据复杂度，且玩家是 endogenous facts。D1-P 的逻辑记录包、Basic/OptionalAttribute 绑定、多层报表和 V2 统计族联合评分都需要额外的联盟等价与状态充分性证明。不能仅凭“查询是层次的”宣称整表 V2 已被覆盖。
