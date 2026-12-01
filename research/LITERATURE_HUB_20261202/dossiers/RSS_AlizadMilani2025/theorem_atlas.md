# Relation-Stratified Sampling：理论/算法结果

| 原文位置 | 内容 | 边界 |
|---|---|---|
| PDF p.1–2 | 说明 MCS/size-stratified sampling 在多关系 JOIN 下会大量采到结构上无效或零贡献 coalition | 这是采样方差动机，不是精确复杂度定理 |
| PDF p.2–3 | RSS 按关系组成向量分层；ARSS 使用观测到的层内方差重新分配预算 | 仍是估计器，非完整 Shapley 精确算法 |
| PDF p.4 | 关系组成向量的组合数由各关系 endogenous tuple 数决定，存在潜在指数增长 | 仅说明分层空间可能爆炸；不能直接当作 D1-P 状态复杂度下界 |
| PDF p.5–8 | TPC-H 低/高成本设置比较 MCS、SS、RSS、ARSS | 结果支持关系感知分层降低误差/方差，不支持跨价值函数外推 |
| PDF p.9–10 | 讨论物化视图、缓存和 quantile-based stratification 作为扩展方向 | 工程优化/未来工作，不是已验证的新精确方法 |
