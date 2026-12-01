# Relation-Stratified Sampling：算法重建

1. 识别查询涉及的关系及其 endogenous tuple 集合。
2. 对 coalition 计算关系组成向量 `s`，按 `s` 形成 strata。
3. 在每个 strata 内抽样 coalition/排列，使用相应的 Shapley 边际贡献估计层内均值，并按 strata 大小权重汇总。
4. ARSS 首轮获得各 strata 的方差估计，再按方差/成本重新分配后续样本。
5. 通过缓存已访问 coalition、物化查询视图和可选分位数分箱降低每次 SQL 评价成本。

论文把 RSS/ARSS 与 MCS、size-based SS 比较；它不把完整联盟真值编码进输入，也不主张可以消除指数搜索。
