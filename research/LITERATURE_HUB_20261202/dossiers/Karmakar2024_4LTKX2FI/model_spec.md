# Karmakar 等（2024）模型专题

## Boolean 与概率模型

Boolean function `φ:2^V→{0,1}` 的变量是玩家；每个变量有独立选择概率 `p_x`。普通 Shapley-like score 用系数 `c(|V|,|E|)` 加权边际；expected score 再对随机选出的玩家子集 `Z` 取期望（定义位于 p.2–4）。

## 研究对象

作者研究 `EScore_c(F)` 与 `EV(F)` 的复杂度关系，并把概率数据库中的事实 provenance 作为 Boolean function。核心目标不是当前 D1-P 的确定性整表收益，而是“随机数据库状态下的期望 Shapley/Banzhaf”。
