# F-IVM 模型专题

## 研究对象

F-IVM 研究关系数据库在插入/删除更新下的增量分析。输入是带 JOIN、GROUP BY 和聚合的关系查询，更新以 delta 表示。系统把查询分解成 variable order 和层次化 views，在 key space 做连接与变量消去，在 payload space 用 ring 运算维护聚合。

## 主要示例和数据

论文用 R(A,B)、S(A,C,E)、T(C,D) 的三表 SUM JOIN 作为贯穿示例；实验覆盖 group-by 聚合、协方差矩阵、线性回归、Chow–Liu 树、矩阵链乘法以及不同长度的 path query。比较 F-IVM、DBToaster、传统一阶 IVM 等的时间和内存。

## 与 Shapley 的关系

F-IVM 可以维护“每个联盟/来源状态下的统计量”或动态报表状态，但论文没有把更新来源转成 Shapley 玩家支付。它更适合后续动态报表增量维护基线。
