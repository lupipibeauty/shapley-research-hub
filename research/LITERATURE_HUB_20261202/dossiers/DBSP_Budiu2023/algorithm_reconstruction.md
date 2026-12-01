# DBSP 算法重建

1. 将 SQL/关系代数计划翻译为 stream circuit。
2. 用积分和微分定义快照与 delta 的互换。
3. 对每个 primitive operator 使用增量化规则；JOIN 是双线性算子，DISTINCT 使用维护历史权重的专门规则。
4. 组合得到增量查询计划，逐事务输入变化并输出视图变化。
5. 若用于动态 Shapley，需要在玩家更新层外再维护 Shapley 相关统计，不能把视图 delta 直接解释为支付 delta。
