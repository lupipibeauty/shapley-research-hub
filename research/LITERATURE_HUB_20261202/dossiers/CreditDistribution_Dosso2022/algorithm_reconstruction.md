# Credit Distribution：方法重建

1. 给定科学数据库实例 I、引用查询 Q 和信用总量 k。
2. 计算 Q(I) 的 provenance，记录哪些输入 tuple 参与了输出。
3. 对 lineage 策略按相关 tuple 数量均分；对 responsibility 策略按反事实必要性/最小 contingency 计算；对 Shapley 策略以 bag-SPJ 查询值作为联盟效用并按排列/联盟权重分配。
4. 在 GtoPdb 真实查询和合成复杂查询上比较三种策略产生的 credit 排名与敏感性。

此流程可作为“来源构造—支付规则—结果校验”的文献模板，但论文没有给出对 D1-P 35 坐标和 V2 联合评分的原生实现。
