# 新增文献对现有研究定位的影响

日期：2026-12-02。本文件只记录三项**定位变化或加强**，不提出新的 IDEA 编号，不宣称创新成立。原文证据与 L0–L3 分类见[增量局限图谱](LITERATURE_LIMITATION_AND_THEOREM_ATLAS_ADDENDUM.md)，去重与访问状态见[文献清单](NEW_PAPERS_VERIFIED_AND_DEDUPED.csv)。本地历史对照以[已有研究证据矩阵](../RESEARCH_PROBLEM_REDISCOVERY_20261202/IDEA_RESEARCH_EVIDENCE_AND_PHENOMENA_MATRIX.md)为准。

## 1. RISK-01：保险风险信息的经济价值已有直接模型，剩余门槛是完整报告的实际买方使用

[Keith 等 N01](https://strathprints.strath.ac.uk/94611/)在地震保险中正式比较保险人和投保人在采集额外风险信息前后的价值，并讨论双方受益不一致。由此，RISK-01 不能将“将保险信息变成经济价值”单独表述为未解决问题。与此同时，Keith 的实际计算冻结单个不确定参数、单栋建筑、特定保险条款和买方/保险人决策；[Pinelli 等 N02](https://link.springer.com/article/10.1007/s13753-020-00316-4)展示真实暴露、索赔、房产与灾害数据的连接及质量问题，[Born 等 N03](https://onlinelibrary.wiley.com/doi/10.1111/rmir.12246)显示输入校正会改变模型损失输出，甚至组合汇总可遮蔽单栋效应。三篇合读后，历史 RISK V1 的统计秩 2、共同覆盖率抵消和 T1/T3 数值边际，应继续定位为**统计现象**；它们尚未观察到买方行动或未来风险结果改善。[项目第四轮经济门槛](../IDEA_RISK_01_insurance_summary_value/IDEA_RISK01_ROUND4_ECONOMIC_CONTRIBUTION_GATE_CN.md)的谨慎判断因此被加强。

**可检验边界，非创新结论：** 对一份整体出售、同时支持市场损失基准和模型校验的报告，买方事前固定的行动或评分规则与独立留出事件能否把两类统计边际转化为同一个整体产品的可核价值？最强反对意见是一般任务依赖信息价值理论已经允许定义这种 `v(S)`；若现有方法直接适配已冻结的机构信息结构，剩余只是业务应用。当前还缺真实买方使用、同口径独立后果和外生收入 `R` 的合同关联，不能从论文中替本项目补齐。

## 2. IDEA-06：来源摘要是更具体的竞争工具，但“有摘要”不等于受限观察下贡献已确定

[AlOmeir 等 N06 的 2023 期刊摘要](https://ieeexplore.ieee.org/document/10098109)明确研究聚合查询答案的影响与对比 provenance 摘要。其[2021 同题作者全文](https://www.cs.ubc.ca/~mkmilani/report.pdf)从**已知数据库与 provenance** 建构有限规则摘要，并给影响摘要评分的次模性条件。IDEA-06 已有[114 个相容世界及贡献区间](../IDEA06_restricted_aggregate_identifiability/05_DECISION_REPORT.md)，研究的是某一受限观察能否确定**隐藏机构数据资产**的目标贡献。两者在输入可见性、输出保证和评价目标上不同；但 N06 可能提供比“保留全部明细”更低成本的候选审计证据，不能略过。

**可检验边界，非创新结论：** 需明确拟保留的摘要是否含机构标识、查询与聚合影响、足以区分所有相容世界的目标贡献。若只是可解释、近似的来源概要，并无严格确定性保证，不能称其已解决固定 `Q,G` 的精确机构 Shapley 识别；若期刊扩展版或既有 provenance 文献已给出充分证书，应据实收缩。当前 N06 期刊正文无法核定理和实验，2021 式号不得转写为 2023 式号。最强竞争仍是 query determinacy、不完备合作博弈和目标化联盟询问的组合，不能只对照 N06。

## 3. C3 / IDEA-03：质量、供给与支付需要真实行为条件；负值现象本身不能证明激励缺口

新检出的 [Fairshare N07/A01](https://proceedings.neurips.cc/paper_files/paper/2025/hash/2fed719c7af739e5a8615170629ed7fc-Abstract-Conference.html)把数据供给者的质量、退出和报酬放进同一市场问题；[用户共享激励综述 N08/A02](https://link.springer.com/article/10.1007/s11301-026-00621-0)进一步说明参与依赖制度与行为条件。这加强了既有 [Dawande G1 审计](../RESEARCH_PROBLEM_REDISCOVERY_20261202/G1_DAWANDE2023_THEOREM_AND_ECONOMIC_MODEL_AUDIT_CN.md)的提醒：项目 IDEA-03 已观察到的负边际或负 Shapley，只是在**已给定数据与价值函数**上的贡献结果；若想讨论质量投入激励，必须有机构可控制质量、质量可验证程度、成本与退出权等行为证据。不能把“固定 `R` + Shapley”自动当成质量激励机制。

**定位后果：** C3 暂时保留为行为与制度条件待核；新增 NeurIPS 文献来自 LLM 标注数据市场，不能直接覆盖机构联合汇总统计产品，但必须作为“质量—报酬—退出”更强竞争。若真实场景无策略性质量选择或合同已解决这些激励，历史负贡献不会单独支持 C3。若有，下一轮仍应先对照 Dawande、Badewitz 及 Fairshare 的具体行动顺序与总收入内生性，而不是先运行新的 Shapley 例子。

## 本轮边界与停止点

CSV 共 6 篇第一优先与 8 篇定向追加；N01–N05 已读正式公开正文或 PDF，N06 的 2023 期刊全文尚需版本核验，8 篇追加仅完成元数据与同题筛选。BibTeX 导出缺席不等于在线 Zotero 缺席；本轮未实际导入。没有修改历史研究、执行实验、创建分支或进行 Git 操作。下一轮 G1 精读对象由研究者审查后决定。
