# 定理与证明审计

| 位置 | 结果 | 关键内容 | 对当前研究的含义 |
|---|---|---|---|
| Definition 1, PDF p.3 | Boolean 变量 Banzhaf 定义 | 对所有不含 x 的赋值求边际差 | 目标函数与标准 Shapley 不同，不能混用 |
| Definition 8, pp.5–6 | d-tree | AND/OR 子函数独立，或 OR 子函数互斥；Shannon 展开保证完备编译 | 可作为来源电路强基线；最坏展开仍可能指数级 |
| ExaBan, Sec. 3, pp.5–9 | 精确 Banzhaf | 在 d-tree 上递归合并 Banzhaf 与 model count | 证明“给定 d-tree 后可共享计算”，不保证编译低成本 |
| AdaBan, Sec. 3.2, pp.9–12 | 确定性 anytime 区间 | d-tree 增量展开，维护 Banzhaf 和 model count 的上下界 | 适合停止规则与资源审计，不提供 Shapley 精确支付 |
| IchiBan/RankBanQ, Sec. 4, pp.12–14 | 排名/top-k | 区间分离后停止；非层次查询排名困难依赖无 #BIS FPTAS 猜想 | 不能把排名结果外推到收益分配算法 |
| Appendix C/D, pp.25–38 | 完整证明与上下界 | 正 DNF 上下界、d-tree递归和复杂度/实验支持 | 可用于分析来源结构，但需保持 Banzhaf 口径 |

## 审计判断

论文明确区分精确值、确定性区间近似和排序问题；“算法可处理”依赖正 DNF lineage 与 d-tree 分解条件。对 DISTINCT/HAVING/V2，必须先证明能保持同一 Boolean 目标，否则只能算软件适配失败或目标变化。
