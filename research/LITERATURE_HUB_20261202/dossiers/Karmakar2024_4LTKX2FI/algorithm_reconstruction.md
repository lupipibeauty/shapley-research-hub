# 算法重建

## Boolean reduction

对变量 `x` 构造 `φ+x` 与 `φ−x`，用固定大小嵌套期望 `ENV_{k,ℓ}` 表示“随机联盟大小为 k、其内层子集大小为 ℓ 且满足 φ”的加权计数。Equation (1) 将 expected score 写成 `ENV(φ+x)-ENV(φ−x)` 的系数组合（p.5–6）。通过改变概率并做多项式插值，得到 `EScore_c(F) ≤P EV(F)`。

## d-D circuit Algorithm 1

先将 d-D circuit tight 化；对每个 gate 计算 `δ_k`，再计算 `β_{k,ℓ}` 与 `γ_{k,ℓ}`，分别对应把焦点变量设为 1/0 后的嵌套计数。AND 使用可分解子电路的卷积，OR 使用确定性相加，NOT 使用补集变换。最后按系数函数加权输出 expected score（Algorithm 1, p.12）。

## 复杂度审计

论文明确给出 `O(|C|·|V|^5 + T_c(|V|)·|V|^2)`，忽略大整数运算；若考虑概率分数位数，还需乘以位长因子（Theorem 4.3 与 Appendix B, p.11、p.22–24）。当所有概率为 1 时退化为普通 Shapley，复杂度可降到 `O(|C|·|V|^3)`。
