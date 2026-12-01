# 知识编译算法重建

1. 从来源 Boolean circuit 构造 tree/path decomposition。
2. 对每个分解袋枚举局部 gate valuation，并保留可由输入证明的状态。
3. 自底向上生成 uOBDD 或 d-SDNNF。
4. 利用确定性和可分解性执行模型计数、枚举或量化。
5. 若结合 Kara 2024 的 Shapley-model-counting 归约，可得到 Boolean Shapley 基线；该组合仍不覆盖任意实值 V1/V2。
