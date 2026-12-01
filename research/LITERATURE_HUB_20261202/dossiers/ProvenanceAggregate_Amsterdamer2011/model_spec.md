# Provenance for Aggregate Queries 模型专题

## 研究对象

论文研究带 aggregation 的正关系代数查询。普通 tuple-level semiring provenance 对聚合不够，因为聚合结果既依赖哪些 tuple 存在，也依赖这些 tuple 的值如何组合。作者把值和 provenance 一起表示，使用 K-semimodule/tensor-product 风格的 annotated aggregate expressions。

## 主要语义

- SUM/PRODUCT 等非幂等聚合更自然地与 bag 语义结合；
- MIN/MAX 等幂等聚合可与 set 语义结合；
- 对聚合结果继续做选择、连接或比较时，需要把形式化比较表达式保留下来；
- 目标是保持 homomorphism commutation 和 polynomial-size overhead。

## 与当前项目的关系

这是当前 COUNT/SUM、DISTINCT、NULL 及比例评分来源状态设计的重要理论背景，但它不是 Shapley 算法，不能直接产出记录支付。
