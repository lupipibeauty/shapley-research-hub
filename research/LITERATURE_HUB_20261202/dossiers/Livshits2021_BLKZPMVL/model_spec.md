# Livshits 等（2021）模型专题

## 研究对象

玩家是数据库中的 endogenous facts（元组事实），而不是 owner 或逻辑记录包。给定数据库 `D`、查询 `q` 和聚合/答案函数 `α`，联盟通过删除未选中的 endogenous facts 得到 `E∪D_x`，价值写作 `v(E)=α(E∪D_x)-α(D_x)`（p.7）。exogenous facts 固定存在，不参与 Shapley。

## 查询类别

- 无自连接的 conjunctive query（CQ）；层次性要求任意两个存在量化变量的原子集合满足嵌套或不相交（p.5）。
- 最小非层次反例为 `q_RST() :- R(x), S(x,y), T(y)`（p.5）。
- 数值/聚合关系查询在 CQ 之上使用 SUM、COUNT、MAX、MIN；COUNT 可视作每个满足元组贡献 1 的求和，空 MAX/MIN 约定为 0（p.5–6）。

## 与本项目的直接差异

当前项目的逻辑记录包可能绑定 Basic 与 OptionalAttribute 多个物理事实；本文默认 fact-level endogenous players。本文的核心适用对象是单个答案或 tuple 的 Shapley，而当前目标是多坐标完整报表的整表价值，后者还包含 V1 比例和 V2 联合非线性评分。因此，本文的 tractability 结论不能直接当作 D1-P V1/V2 的算法结论。
