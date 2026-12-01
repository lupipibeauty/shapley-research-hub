# Credit Distribution in Relational Scientific Databases：模型规格

论文研究数据引用产生的 credit 如何分配给负责生成被引用结果的数据库部分。对象是关系数据库中的 tuple，查询为 bag semantics 下的 Select-Project-Join（SPJ）查询；数据集是 IUPHAR/BPS Guide to Pharmacology（GtoPdb）。

论文定义三类 Distribution Strategy：基于 lineage/how-provenance 的均分、基于 responsibility 的策略，以及将 tuple 作为合作博弈玩家的 Shapley 策略。信用总量由外部引用给定，策略把信用分配回输入 tuple 及其 curator。

## 与当前主线的关系

它提供了“固定查询输出收入—底层关系记录归因”的现实场景和玩家级对照，但其 credit 分配对象、查询粒度和实验价值不等同于 D1-P 的完整35坐标整表价值。不能把其中的 Shapley 结果直接当成多层报表算法复现。
