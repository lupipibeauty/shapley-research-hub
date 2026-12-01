# 算法重建

## 1. 概率查询归约

将每个内生事实设为概率 z/(1+z)，外生事实概率设为 1。概率查询结果是关于 z 的多项式，其系数是不同联盟大小的成功联盟数 #Slices。对 n+1 个不同 z 调用 PQE，解 Vandermonde 线性系统，得到所有 #Slices，再代入 Shapley 权重。这个结果适用于任意 Boolean query，但实际效率取决于 PQE 引擎。

## 2. d-D 电路算法

先获得 query lineage 并编译为 deterministic and decomposable Boolean circuit。对不在电路中的内生变量补上恒真项 f∨¬f；对目标事实 f 生成 C1（f=1）和 C2（f=0）。分别计算每个电路门的 \(#SAT_k\) 数组：decomposable AND 对子门数组做按变量数卷积，deterministic OR 直接相加；输出门数组差值再按 Shapley 权重求和。

## 3. CNF Proxy 与混合策略

CNF Proxy 将 lineage 转换为 CNF，用事实出现的子句数及其替代项构造排序代理。它没有精确值保证；作者还提出“精确算法先运行，超时后改用 CNF Proxy”的混合策略，实验中使用 2.5 秒阈值。

## 4. 复杂度边界

应区分：来源表达生成、d-DNNF/d-D 电路编译、门上 #SAT_k 动态规划、Shapley 求解。论文 Proposition 4.4 只保证给定电路后的多项式时间；编译步骤可能指数爆炸或内存耗尽。
