# Abramovich 等（2025）模型专题

## 输入与玩家

数据库查询采用 endogenous/exogenous fact 划分。事实变量进入 Boolean lineage；查询结果由 groundings 形成公式。论文支持 SPJUA（Select-Project-Join-Union-Aggregate），玩家是 lineage 中的 endogenous facts，而不是自动等同于 owner 或逻辑记录包。

## 来源与聚合表示

论文使用 Boolean formula、`#φ` 与 `#_kφ` 模型计数，并将聚合查询写成 `<α, γ, Q>`。COUNT/SUM 可用 Boolean⊗Number Pairs（BNP）和 semimodule 表达式；MIN/MAX 也有基于可能值集合的 semimodule d-tree 递推。GROUP BY 是按组扩展，AVG 在论文中列为未来工作（p.9、p.12）。

## 与当前项目的关系

对 D1-P，来源编译层可能覆盖逐坐标 COUNT/SUM，且可在同一 d-tree 上做全玩家 Banzhaf/Shapley 梯度。V1 比例评分和 V2 联合评分不是论文已经证明支持的任意非线性整表价值；必须先将评分表示为论文支持的聚合/半模结构，或明确记录为数学等价但接口未支持。
