# Abramovich 等（2025）定理与算法索引

| 位置 | 结论/算法 | 适用条件 | 对当前项目的意义 |
|---|---|---|---|
| p.2 | LExaBan/LExaShap：lifting + gradient；支持 SPJUA 和 COUNT/SUM/MIN/MAX | lineage 可编译为 tractable d-tree | 是来源编译与全玩家共享计算的强基线 |
| p.5–6, Algorithm 1/2 | `Lift` 与 `LiftedCompile`；cofactor-equivalent/interchangeable 变量可提升 | 需要独立 OR/AND 或 Shannon 分解；保持 equisatisfiability | 可能压缩重复记录类型，但须验证逻辑记录玩家等价 |
| p.7, Theorem 3.6 | 给定 d-tree，全部变量 Banzhaf 为 `O(|T|)`，Shapley 为 `O(|T|·|vars(T)|²)` | Boolean d-tree 与其梯度递推 | 不包含来源构造和整表价值评价成本 |
| p.7, Proposition 3.7/Algorithm 3 | Banzhaf 梯度可在 1/2 点精确求得 | Boolean lineage | 仅是 Banzhaf/部分 Shapley 子程序 |
| p.8, Proposition 4.1–4.2 | MIN/MAX 用可能值集合与 d-tree DP；COUNT/SUM 用 BNP 线性性 | 聚合语义满足 semimodule 表达 | V1/V2 需单独证明可表示 |
| p.9 | GROUP BY 可组内扩展，AVG 留作未来工作 | 分组值可独立处理 | 完整多坐标整表联合不自动落入此范围 |
