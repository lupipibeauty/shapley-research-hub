# DBSP 模型专题

DBSP 将数据库快照和事务变化表示为 streams，用积分 I 累积变化、微分 D 产生变化，并定义增量查询 \(Q_Δ=D\circ↑Q\circ I\)。它支持关系代数、set/bag、嵌套关系、聚合、flatmap、递归和流式查询，论文给出 Lean 形式化和 Rust 实现。

## 与当前研究的关系

DBSP 可作为动态 SQL 报表维护框架，尤其适合记录加入/删除后维护 COUNT、SUM、DISTINCT 等视图状态。但 Shapley 需要对玩家联盟函数求支付；DBSP 本身维护的是一个数据库视图流，不是所有联盟的支付流。
