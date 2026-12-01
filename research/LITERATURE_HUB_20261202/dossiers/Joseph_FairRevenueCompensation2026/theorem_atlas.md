# Joseph 等（2026）定理与算法证据

|结果|PDF页码|结论|审计状态|
|---|---:|---|---|
|Fair-Revenue-Max定义|1–2|收入最大化+每个卖家最低补偿阈值的线性规划|全文核对|
|Theorem 1|2|即使只有一种买方且所有`τ_j`相同，Fair-Revenue-Max精确求解仍为NP-hard|正文明确，证明细节未在3页扩展摘要展开|
|Theorem 2|2|若买方效用submodular，可用PST框架在多对数因子内同时近似收入与公平；`η∈O~(log m)`，平台收入至少`OPT/η`，卖家至少`τ_j/η`|正文核对，算法构造细节未完全展开|

## 语义边界

Theorem 1的NP-hard对象是“同时选择数据分配和补偿”的市场优化，不是给定固定`V(S)`后计算一条标准Shapley向量。Theorem 2的保证依赖submodular买方效用、PST线性规划框架及效用oracle，不能直接作为D1-P的非线性整表Shapley困难定理。
