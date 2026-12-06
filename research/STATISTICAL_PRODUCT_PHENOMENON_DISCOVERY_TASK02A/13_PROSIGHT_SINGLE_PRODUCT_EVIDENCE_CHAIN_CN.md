# ProSight 同一完整产品：报送、发布功能、出售与买方使用的证据链

核验日期：2026-12-06。此页服务 TASK02A-V2 的现象发现，不是银行业效果评估，也不建立机构分账机制。

## 为什么改用此案例核对路线 A

此前 NALP/Industry Insights 的同一产品 FAQ 可以证明 5 家报送后发布均值、7 家后发布分位，并向参与者提供报告，但在该页面上未核到面向外部买方的**同一完整产品**出售及具体使用行为。另一份 NALP 加拿大薪酬报告虽有买方用途陈述，却是不同调查产品，不可拼接。

ProSight *Annual Statement Studies: Financial Ratio Benchmarks, 2025–2026* 在同一产品系列内给出更完整的生产与使用链条。不过其印刷书、线上订阅和数据授权包含的年份、地区及指标不同，下面只将 2025–2026 Financial Ratio Benchmarks 书中的发布规则用于这个版本，不把线上套餐的所有功能视为书内功能。

## 原始证据表

| 环节 | 官方原文支持 | 层级与界限 |
|---|---|---|
| 来源和加工 | [ProSight 2025 合作说明](https://www.prosightfa.org/insights/benchmarks-and-automation-a-partnership-built-on-transparency-trust-and-engagement/)称成员银行和信用合作社提供匿名财报，平台审核、标准化并编制行业比率。 | 机构是报送者，借款企业是原始信息主体；一机构可报多份财报，不能把机构数等同样本数。 |
| 发布门槛 | [2025–2026 官方产品说明](https://www.prosightfa.org/wp-content/uploads/2025/11/2025_FRB-Defenition_of_Ratios.pdf)引言第 viii–ix 页：行业至少 **30 份有效财报**才展示；特定资产或销售规模分组少于 **10 份财报**时该分组综合数据不展示，但行业 `All Sizes` 仍可展示；具体比率可用样本数还会因相关字段缺失而变化。 | 30、10 均为**财报条数**门槛。只要该产业总体已达发布条件，某规模组缺数据不意味着整个行业完全没有数据。不能把这两个门槛套用于 NALP 或 ProSight 线上其他模块。 |
| 出售与访问 | 同一官方说明第 iii 页明确可购买书或线上数据、再售衍生产品需许可；[产品页面](https://www.prosightfa.org/decision-support-solutions/statement-studies/)列出书、按行业下载、线上订阅及授权等选项；[报送资源中心](https://www.prosightfa.org/decision-support-solutions/statement-studies/statement-studies-submissions/)称合格参与可获免费访问。 | 已有销售形式和非现金参与回报；未获得实际 `R`、报送机构分账合同或参与者按贡献获得现金的证据。 |
| 买方任务 | [ProSight–Cync 合作案例](https://www.prosightfa.org/insights/benchmarks-and-automation-a-partnership-built-on-transparency-trust-and-engagement/)称同业基准进入放贷人审查流程、支持适当同业群比较；[RMA/nCino 访谈](https://www.prosightfa.org/insights/how-ncino-enables-bankers-to-perform-better-industry-analysis-with-annual-statement-studies-data/)说明分析员可按借款人 NAICS 同屏比较财务比率与行业基准，用于贷款备忘录及核贷流程。 | 这是供应商及平台公开的实际工作流说明，强于抽象“可能有用”，但没有独立对照数据证明贷款决策变好多少。nCino 访谈对应较早的 RMA/ProSight 产品系列，不能作为 2025–2026 某项新发布门槛产生特定行为变化的直接证据。 |
| 统计可靠性 | 官方产品说明第 ix 页直言成员自愿提交，样本**非随机**；行业、规模、财务口径和极端报表可能影响代表性，建议仅作一般参照而非绝对规范。第 iii 页声明本产品不提供贷款建议。 | 展示条件满足不等于统计无偏，更不等于某笔贷款应批准或拒绝。产品价值要与具体分析任务和其他尽调信息一起评价。 |

## 从事实到可检验现象

冻结一个行业 `g`、规模层 `c`、比率 `k` 和产品版本。令 `m_g(S)` 为机构联盟 `S` 提交并通过核验的该行业财报**条数**，`m_gc(S)` 为其中属于规模层的条数，`n_gck(S)` 为计算比率 `k` 时字段齐备的条数。可将官方发布规则抽象为：行业功能 `I_g(S)=1[m_g(S)≥30]`；在行业已展示时规模层综合数据 `I_gc(S)=1[m_gc(S)≥10]`。实际比率功能还受 `n_gck(S)` 及产品处理规则约束，不能仅由 `m_g` 推出。

此表达式是**基于官方规则的研究者形式化**，不是官方 SQL 或全部发布算法。机构 `i` 可一次提交多份并跨不同行业；其加入可能让一个规模层变得可展示，同时另一行业仍不可展示。但买方若没有与该层相同的借款人比较任务，展示变化未必改变其行为。反过来，即使没有跨过门槛，样本构成也可能改变已发布比率，而该变化可能有用或误导。

这里有两个不同的经济链条：

1. **可交付功能形成**：机构事实通过质检、分类、汇总改变完整产品包含的行业或规模层内容。这是可由统计生产规则验证的事实层。
2. **买方使用价值形成**：分析员利用与借款人匹配的行业与规模参照，改变风险识别、尽调或贷款备忘录。这是有真实工作流依据的任务层；实际决策质量和购买意愿仍需更强证据。

不能把两步合成“最后一份财报创造了全部经济价值”。如果这一故事进入固定收入 `R` 分配，还须明确谁拥有分账权、机构玩家如何聚合其多份财报、以及买方为何支付该收入。标准门槛博弈、数据 pooling 和任务信息价值是当前强理论基线，**没有因这个案例而自动失效**。

## 当前研究判断

路线 A 现在拥有一个不靠跨产品拼接的现实起点：同一产品可有多个统计展示层，买方确实把相应基准嵌入专业流程。最值得问的是**统计功能对特定买方任务的匹配关系**，而非单独的门槛数。下一步只需选一个公开说明的用户工作流和一个产品版本，检验哪些报表功能会进入该流程；无需构造假贷款结果，也无需先计算 Shapley。

状态：`OFFICIAL_PRODUCT_RULES_VERIFIED / OFFICIAL_USE_CASE_REPORTED / CAUSAL_BUYER_OUTCOME_UNVERIFIED / CASH_ALLOCATION_UNVERIFIED`。官方 PDF 的门槛文字已核；本轮未对全部图表作视觉验收。

后续已单列[报送参与及回报规则核验](14_PROSIGHT_PARTICIPATION_REWARD_AUDIT_CN.md)：2026 活动页面明确参与者访问权、部分订阅者最高 5% 折扣及无处罚的报送数量目标。该活动与本页 2025–2026 基准书不能静默合并为同一冻结联盟游戏。
