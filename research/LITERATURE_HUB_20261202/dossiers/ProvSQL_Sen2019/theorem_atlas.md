# ProvSQL 理论和系统证据表

|证据位置|内容|对当前研究的意义|
|---|---|---|
|p.1–2|系统目标、SQL/bag/聚合范围|可作为来源编译基线，不是 Shapley 求解器|
|p.3–8|扩展关系代数、semiring/semimodule、聚合语义|说明 COUNT/SUM/MIN 等需要不同代数结构|
|p.9–14|provenance 电路存储、查询改写、知识编译|支持把 SQL 结果转成可计数来源表示|
|p.15–24|TPC-H benchmark、scale factor 1–10、查询级性能|提供来源构造和电路规模的工程参考|
|p.24–27|局限、内存和查询相关扩展|明确复杂聚合和大电路的资源瓶颈|

## 审计结论

ProvSQL 的理论对象是 provenance/probability，不是固定收入整表价值。若用于 D1-P，必须额外证明记录包绑定、联盟语义和价值函数等价。
