# Computing Shapley Values for Dynamic Data：模型规格

论文把数据点集合 D 作为玩家集合，utility `U(S)` 可由模型/任务评价。数据更新包括添加 `D_add`、删除 `D_del` 以及混合更新；目标是在已有 Shapley 估计或预计算 utility 的基础上更新新数据集的 Shapley 值，而不是从零重算。

它研究的是动态数据集下的近似效率，不限定关系数据库 SQL，也没有把玩家绑定到逻辑记录包或多层报表坐标。

## 与当前主线的关系

这是批次4中最直接的动态 Shapley 竞争文献，但要适配 D1-P，必须证明更新前后的联盟数据库、SQL 语义和 V1/V2 价值满足论文算法使用的 utility 访问条件。
