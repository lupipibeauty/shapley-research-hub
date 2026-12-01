# Dynamic Shapley Computation：定理/算法图谱

| 位置 | 结果 | 适用条件 |
|---|---|---|
| PDF p.3–4，Definition 1 | 形式化添加/删除数据点后的动态 Shapley 目标 | utility 可评价；数据点是玩家 |
| PDF p.5–7，Lemma 1 / Theorem 1 | pivot-based 方法复用添加前后的边际贡献；新增点通过插入随机排列估计 | 已有排列样本/边际贡献缓存；给出 `(ε,δ)` 近似保证 |
| PDF p.7–9，Lemma 2 / Theorem 2–3 | delta-based 方法直接估计 Shapley 值变化；差分边际贡献无偏，收敛率按样本数为 `O(1/√τ)` | 更新前估计/utility 可复用；差分范围影响样本复杂度 |
| PDF p.10–12，Theorem 4–5 | 批量添加的 delta-based 方法无偏并给出 `(ε,δ)` 采样界 | 批量新增点、可访问更新前 utility 统计 |
| PDF p.13–16 | 删除点的 YN-NN 和 delta-based 方法，使用多维缓存处理删除后的新 Shapley | 删除数量 k 影响空间，正文给出 `O(n^{k})` 级别的缓存描述 |

论文的复杂度表达依赖 utility 单次评价时间、样本数、数据规模和差分范围；本档案不把 PDF 双栏抽取中损坏的排版公式重写成未经核验的精确常数。
