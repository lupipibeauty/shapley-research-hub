# Beta Shapley：模型规格

玩家是机器学习训练数据点，utility `U(S)` 是在子集 S 上训练模型后的验证/测试性能。标准 Data Shapley 对每个 coalition size 使用均匀权重；Beta Shapley 用 Beta(α,β) 诱导的 coalition-size 权重替代均匀权重，放松 efficiency axiom，以降低估计噪声并适配不同任务。

它统一 Data Shapley、Banzhaf-like 和其他 semivalue；效率性不再强制要求所有数据值之和等于总 utility。

## 与当前主线的关系

它提醒我们必须先固定标准 Shapley 还是其他 semivalue。当前项目的 R=1000 整表收益要求效率性，因此不能把 Beta Shapley 的更换权重直接作为同目标算法。
