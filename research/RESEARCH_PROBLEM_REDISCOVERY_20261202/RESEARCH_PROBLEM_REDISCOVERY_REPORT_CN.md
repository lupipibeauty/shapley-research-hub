# 基于存量证据的研究问题重新发现报告

日期：2026-12-02。**性质：候选研究问题筛选，不是创新性认定。** 本轮只阅读本地已有精读、局限提取表、IDEA 档案与历史结果；没有运行 SQL/Python、新模拟或 Shapley，没有开发算法，也没有 Git 提交或推送。所有项目路径相对 `<SOURCE_WORKSPACE>\`。逐项历史状态见同目录 `IDEA_RESEARCH_EVIDENCE_AND_PHENOMENA_MATRIX.md`。

## 一、过去为何未形成稳定的研究问题

**对象曾被过早捆绑。** 早期把关系数据库、多源 JOIN、完整层次报表、标准 Shapley 和固定收入 `R` 一起作为题目，导致一个局部技术现象必须同时承担经济价值与分配理由。IDEA-03 的四格实验说明：真正变动的是来源结构和表示成本，星形游戏却可按企业分解，原本期待的“共同来源×联合价值”稳定额外成本没有出现；不能用更大玩家数替代结构复杂度。[结构诊断](../../IDEA03_shared_lineage_cost/experiments/IDEA03_2_joint_structure_v2/PREVIOUS_EXPLORATION_DIAGNOSIS.md)、[RQ3 阶段判断](../../IDEA03_shared_lineage_cost/experiments/IDEA03_2_joint_structure_v2/RQ3_RESEARCH_JUDGMENT.md)。

**统计、信息、行动、收入四层曾连续跳跃。** 保险 V1 在合成机构的暴露外推中出现秩 2；这是所用共同尺度公式的性质。报表变化而指定评分差距不变也仅在冻结评分与预测条件下成立。真实 PERILS 用途能够支持风险基准与模型验证的研究背景，却未给出买方使用与独立结果，更未给出实际分账合同。因此不能由统计边际推出货币价值或 `R` 的份额。[第一轮](../IDEA_RISK_01_insurance_summary_value/IDEA_RISK01_ROUND1_TASK_INFORMATION_AUDIT_CN.md)、[第四轮](../IDEA_RISK_01_insurance_summary_value/IDEA_RISK01_ROUND4_ECONOMIC_CONTRIBUTION_GATE_CN.md)。

**历史探索的正反证据强度不一致。** IDEA-06 的 W1/W2 与 114 个相容世界是已核验反例/穷举，证明给定观察模型下交付与隐藏资产贡献识别可分离；其实际按 Shapley 分账的需求仍待证。IDEA-05 玩家粒度只是映射核验和对照设计，IDEA-01 没有独立完整实验，不能与已运行的 GNN 或数据库算法实验并列为同一级结果。[IDEA-06 原始结果](../IDEA06_restricted_aggregate_identifiability/results/minimal_identifiability_results.json)、[IDEA-01](../../IDEA01_report_value/README.md)、[IDEA-05](../../IDEA05_player_granularity/README.md)。

本轮因此把问题分为三个互不预设因果的层次：**买方需要什么信息、平台从何种可允许证据识别贡献、何种制度将贡献连接至支付**。每一层都可以独立研究；只有后续证据需要时再组合。

## 二、已有精读文献中的原文局限与研究机会

### 2.1 先读原文的研究问题，再看“局限”

下表特意区分 **L0 作者明确自述**、**L1 由模型/定理假设得到的范围**、**本项目质疑**。L0 的页码来自本地已有 `research/IDEA03_literature_limitation_atlas_v1/07_AUTHOR_EXPLICIT_EXTRACTION_BATCH1.csv` 的原 PDF 逐页审计；本轮没有重新验收全部 PDF。对工作论文、综述、预印本和 mono 版本分别标明，不把它们统称为已发表“顶刊”。

| 优先论文、原问题与创新逻辑 | 作者明确局限及原文位置 | 我们的质疑 / 放松假设后发生什么 | 候选问题与最强竞争 |
|---|---|---|---|
| **Ai et al. 2025, ICML**：数据生产的工具价值随买方任务和既有信息变化；通过贝叶斯决策与信息设计把“数据值多少”接到真实选择，在线性回归下进一步研究定制生产与定价。 | **本轮未找到经核对的 L0 作者局限句**；`READ-C1_Ai2025.md` 只确认摘要与部分定义，定理/附录仍待复核。L1：主要定价结果要求已给先验、数据生产机制与定制能力，部分强结果在贝叶斯线性回归。 | 已经成交且 `R` 外生的整份统计产品，买方使用、先验和任务权重可能未被平台观察；这改变的是**价值识别问题**，并非“把 Ai 的 loss 换掉”。仍须检查 Ai 的一般工具价值定义能否直接容纳部分识别。 | 价值的可识别集合及稳健任务排序；竞争：Ai 本文、Blackwell、Abbas–Hazen。证据：`research/reading_2026_11_BC/papers/READ-C1_Ai2025.md`、`research/IDEA_VALUE_GAME_CLASS_AUDIT_20261127/03_DEEPREAD/D01_Ai2025_DELTA.md`。 |
| **Chen & Waggoner, FOCS 2016/完整 arXiv 版**：信息互补/替代取决于状态、先验、决策效用和信号格；重复位与 XOR 展示相反结构，并给强/弱概念的定理。 | **L0 本轮未提取**；L1：必须先明确概率实验与买方任务，查询的 AND/JOIN 或相关性本身不足以推经济互补。 | 若只能观察报表而不能观察买方私有背景信息，同一统计输出在不同任务中可能有不同价值符号。能否得到对一类**实际任务**稳健的判断，而不宣称普适互补？ | 任务族下的稳健价值次序；竞争：Chen–Waggoner 定义及定理、Brooks 等。证据：`research/IDEA_VALUE_GAME_CLASS_AUDIT_20261127/03_DEEPREAD/D03_Chen_Waggoner2016.md`，原 PDF 在同目录 `sources/`。 |
| **Brooks、Frankel、Kamenica, *Comparisons of Signals*（作者工作论文）**：经典 Blackwell 比较没有固定两信号与第三信号的共同相关结构；作者以共同空间及 reveal-or-refine 刻画任意背景信息下稳健的信号排序（Theorem 1）。 | **L0**：其他有经济意义的信号关系、其决策/博弈基础和信息获取成本仍待研究；作者 PDF pp.21–22，§7。 | 若完整报表只对现实的一小类买方任务有效，要求“对所有任务和所有附加信号”可能过强；但放松量词后必须给出真实任务族及稳定的判别条件。 | 可审核任务族下的统计产品信息排序；竞争：本文 Theorem 1/1′、Blackwell、Abbas–Hazen。证据：`research/IDEA03_theory_extension_deepread_v2/papers/LIT-023_Comparisons_of_Signals/精读档案.md`、`theorem_atlas.md`。 |
| **Bergemann & Bonatti, *Markets for Information*（综述）**：从消费者、企业、中介的生产、设计、销售过程理解信息市场；区分事前结构与事后实现的交易。 | **L0 综述研究议程**：中介最优信息政策、数据供给竞争、异质来源、隐私和产业组织后果仍开放；作者 PDF pp.9、20–21。不是本文自有定理的缺口。 | 上游数据来源的报送质量/可验证性如何影响中介能够承诺的产品，以及供应参与？这需要真实供给行为，不能由固定 `R` 的算式造出激励冲突。 | 数据生产与交易制度联合建模；竞争：信息市场/机制设计诸原论文、Dawande、Badewitz。证据：`research/IDEA03_theory_extension_deepread_v2/papers/LIT-024_Markets_for_Information/精读档案.md`。 |
| **Dawande、Mehta、Mu, *Robin Hood to the Rescue*（本地原版全文）**：数据合作社中成员的质量选择、隐私成本、参与和收入分配同时决定能否形成有效供给；特定收入结构下比例支付与 Shapley 等价。 | **L0**：合作社扩张、经纪人响应、允许成员质量相关的质量模型、多维机制结构；PDF pp.29、50。 | 如果质量不是独立选择，而是多人共同核验或有共同缺报偏差，改变的是最优供给及支付激励；不能直接套用其特殊二次收入下的 Shapley 等价。 | 可验证质量与供给激励的相互作用；竞争：本文机制、Badewitz 等、一般合作社机制。证据：`tmp/researchlab_v2/workspace/deepread/Dawande_RobinHood2023/精读档案_v2.md`、上述 L0 提取表。 |
| **Badewitz、Kloker、Weinhardt 2020（原版全文）**：跨企业网络的测量精度是策略变量；独立变量的线性预测模型下，Shapley Pricing 和更便宜的 LOO 都可诱导福利最优。 | **L0**：已知线性模型、不相关预测变量、监督学习范围；探索式分析、安全/隐私未内生；PDF p.9 §VI。 | 多机构共同形成可用统计量时，LOO 是否仍诱导质量投入？若只是改成 SQL JOIN，不构成研究问题；需给可观察的共同测量/校验及质量成本。 | 相关质量与低成本支付规则的激励条件；竞争：本文、Dawande、既有数据估值机制。证据：`tmp/researchlab_v2/workspace/deepread/Badewitz_DataProvisionGame2020/精读档案_v2.md`。 |
| **Galperti 等, *The Value of Data Records*（2022-11-04 manuscript，旧档目录标 2024）**：记录的经济价值包含直接收益和平台信息池化外部性，证明其不必等于记录自身 payoff；使用 LP/对偶，不是 Shapley 联盟游戏。 | **L0**：平台私下变更数据库、行动线性约束、缺少承诺等扩展；是否据价值差异采用规范赔偿超出本文范围，PDF pp.15、17、25–26。 | 若中介记录处理或披露不能承诺，数据来源的供给/买方信任会怎样改变记录价值？这不是把 pooling externality 改名为 Shapley interaction。 | 中介承诺与来源激励；竞争：本文、信息设计与市场机制。证据：`tmp/researchlab_v2/workspace/deepread/ValueDataRecords_Galperti2024/精读档案_v2.md`。正式版本/刊期待确认。 |
| **Standke–Kimelfeld 2025（预印本）与 Dosso et al. 2022**：前者找数值聚合 CQ 的归因可解边界，后者研究科学关系数据库的输出信用与来源。 | **L0**：前者列 non-localized value、更广 aggregate 和归因公理，PDF pp.3、16、18；后者列非单位输出信用、非均匀作者权重及信用用于定价/缩减，PDF p.47 §8。 | “更宽的 SQL/整表 G”首先是算法/语义边界，经济问题需另有买方需求。若信用/贡献难以核验，可能连接 IDEA-06，但 query determinacy 和不完备博弈是强前作。 | 目标特定的可审计贡献证书；竞争：两文及 query determinacy、主动查询。证据：`research/IDEA03_literature_limitation_atlas_v1/07_AUTHOR_EXPLICIT_EXTRACTION_BATCH1.csv`、`research/IDEA06_restricted_aggregate_identifiability/04_STRONGEST_PRIOR_THEORY_AUDIT.md`。 |

**对“顶刊局限”的实质排序。** 比起继续在已经低图宽的实例上制造复杂度，更值得先验证的是：①买方任务与已有信息**不公开或不固定**时价值能否识别；②质量选择、隐私/参与成本与收入规则**同时内生**时简单份额规则是否仍成立；③数据中介处理来源的**承诺与审计**条件是否改变上游参与。这三点有明确原文或模型边界，但前两项也面对强一般理论，尚不能宣布新颖。数据库文献的 non-localized value、聚合公理和信用权重很具体，适合作为**条件化计算/识别研究**的入口，不能自动转成经济理论贡献。

### 2.2 原文证据状态的限制

- L0 是已有团队逐页提取结果，本轮核对了提取表与相应精读档案，**没有对所有 PDF 再做独立视觉验收**。正式论文写作时，应先按版本回到 pp.9/15/17/21–22/29/50 等原文页确认措辞与量词。
- Ai 的本地首读卡为 `DOSSIER_FIRST_PASS` 型证据，定理/附录未全面核验；不得把“我们认为缺乏固定收入分配”写为作者承认的局限。
- Bergemann–Bonatti 是综述；Galperti 当前是 manuscript；Standke–Kimelfeld 是预印本；Dawande 与 Badewitz 的正式刊期不在本轮重新认证。会议、期刊、预印本的成熟度与“顶刊”标签不能混写。
- Owen 1977 正文在既有局限图谱中标 `FULLTEXT_UNAVAILABLE`，因此本轮只把先验联盟作为竞争方向，不引用其未经核验的原文公理或“作者局限”。

## 三、原选题收束后仍值得保留的现象

1. **任务充分性可比统计精度更粗。** R3 的两行动证明表明：完整报表相对于粗报表虽提供新数值，但若粗信息的每一等价类内最优行动相同，额外决策价值可为零；若行动在其中严格翻转，才有严格增益。这是成熟信息价值的特例，数据库连接约束仅有在改变可行状态集合时才可能增加新结果。[R3 证明](../IDEA_VALUE_GAME_CLASS_AUDIT_20261127_R3/02_LINKAGE_AND_DECISION_VALUE.md)。
2. **贡献的可识别层次。** IDEA-06 小世界同产品不同隐藏资产 Shapley，同时少量目标统计可能先确定个别机构份额。反例已成立；可研究的不是“发现不确定性”，而是具体观察制度下的最小证书、紧区间与合同可审计性。[原始 JSON](../IDEA06_restricted_aggregate_identifiability/results/minimal_identifiability_results.json)。
3. **来源共享不单调决定表示规模。** 星形与 Q9 上，不同成熟表示的规模方向可以相反；这是计算研究现象，不需强行纳入经济论文。现有方法还遇到局部数值稳定问题；这不能证明新的通用复杂度下界。[2B/2D 决策](../../IDEA03_shared_lineage_cost/experiments/IDEA03_stage2B0_ordered_structure_gate_v1/05_STAGE2B_DECISION.md)、[Q9 门槛](../../IDEA03_shared_lineage_cost/experiments/IDEA03_stage3B1_q9_nonstar_cost_gate_v1/06_STAGE3B2_GATE_DECISION.md)。
4. **统计作用不等于经济作用。** 保险 V1 的共同尺度与条件式比率抵消说明不同任务可能使用同源统计的不同函数；若缺买方行动、独立验证和支付规范，仍只能说是统计性质。其可转移的研究问题是“什么使用证据足以识别整份信息产品的经济作用”，不必绑定保险。[RISK 第三、四轮](../IDEA_RISK_01_insurance_summary_value/IDEA_RISK01_ROUND4_ECONOMIC_CONTRIBUTION_GATE_CN.md)。

## 四、四个候选研究问题

### C1：买方任务未知时，完整统计产品的经济贡献可识别到什么程度？

**现实困难。** 中介卖出一份可用于多种决策的完整统计产品，看到成交 `R`，却未必看到每个买方的已有信息、实际行动和各用途权重。平台若直接对坐标打权重或套统一 `G`，可能把主观评分当成经济贡献。PERILS 官方的基准比较/模型验证是用途证据，不是买方已实现收益证据。

**已有证据。** Ai/Chen–Waggoner/Abbas–Hazen 已证明价值依任务与背景信息；R3 给出合法匹配约束下输出与行动可辨性的紧条件；RISK 第四轮指出产品同时支持 T1/T3 但缺整体评价。[Ai 卡](../reading_2026_11_BC/papers/READ-C1_Ai2025.md)、[R3](../IDEA_VALUE_GAME_CLASS_AUDIT_20261127_R3/02_LINKAGE_AND_DECISION_VALUE.md)、[RISK 第四轮](../IDEA_RISK_01_insurance_summary_value/IDEA_RISK01_ROUND4_ECONOMIC_CONTRIBUTION_GATE_CN.md)。

**初步对象。** 机构集合 `N`、完整产品信号 `Y_S`、买方私有背景 `H`、任务集合 `\mathcal T`、行动 `a`、状态 `\omega` 与效用 `u_t(a,\omega)`；平台只观察部分使用证据 `O`。定义与 `O` 相容的任务/背景分布集合 `\Theta(O)`，询问机构贡献次序或区间是否在其中不变。固定 `R` 仅在后续另设支付规范时使用。

**最强竞争与未解点。** 一般信息价值/稳健决策和不完全博弈均很强；如果问题仅是“未知权重下取上下界”，成熟方法可能直接覆盖。需找到真实产品使用记录、可观察行动或任务约束，使相容集比任意权重集合更有结构。**最小下一问**：对一份真实有两项用途的报表，哪些公开可核实的行动/结果可排除“任意任务权重”，并在不知精确权重时确定一个机构的价值符号或排序？

### C2：产品可交付时，哪些最少的受控统计足以核验目标机构的贡献？

**现实困难。** 多方只开放受控汇总查询，平台能交付产品，却可能不能复核隐藏数据资产的反事实贡献；全部开放原始记录又与访问制度冲突。访问模式有 Sentinel/DataSHIELD/clean rooms 的官方依据，特定按 Shapley 结算的真实需求尚缺。

**已有证据。** IDEA-06 的 W1/W2、114 相容世界和针对性附加统计是可检查的精确证据。[结果](../IDEA06_restricted_aggregate_identifiability/results/minimal_identifiability_results.json)、[竞争审计](../IDEA06_restricted_aggregate_identifiability/04_STRONGEST_PRIOR_THEORY_AUDIT.md)。

**初步对象。** 合法数据库世界集合 `\mathcal W`、授权观察 `O(W)`、合同所选目标 `\tau_i(W)`（可以是机构 Shapley，也可以是其他核算量）、可申请的统计查询集 `\mathcal Q` 和披露/执行成本。要找一组最小成本 `q\subseteq\mathcal Q`，使 `\tau_i` 在 `O,q` 的等价类上恒定。

**最强竞争与未解点。** Query determinacy 给出识别框架；不完全合作博弈给区间；主动 Shapley value elicitation 给查询选择；安全计算可提供授权 oracle。要验证 SQL 键/来源约束是否产生新可判定类或显著不同的最小证书，且真实合同评价的是隐藏数据资产。若只购买视图或可查询全部联盟，题目会简化。**最小下一问**：固定一个有业务依据的受控统计接口，能否证明单机构目标可识别所需查询与完整游戏恢复所需查询严格不同，并给非平凡一般条件？

### C3：数据质量由多家机构共同决定时，现有收入规则是否仍诱导有效供给？

**现实困难。** 合作社/中介依赖多家机构报送、核验和匹配；一家的质量投入效益可能要在另一家的互补信息到位后才显现。按可见数据量、LOO 或预先贡献分账可能无法反映其投入成本。但**真实质量选择与合同模式需核实**，不能人为制造冲突。

**已有证据。** Dawande 的数据合作社机制把质量、隐私成本和分配放在同一个均衡；Badewitz 在独立线性预测条件下让廉价 LOO 达到最优；PERILS 官方说明公司报送经匿名化与质量检查，仍没有证据说明具体公司策略或付款。[两篇全文档案](../LITERATURE_HUB_20261202/dossiers/Dawande_RobinHood2023/精读档案_v2.md)、[Badewitz](../LITERATURE_HUB_20261202/dossiers/Badewitz_DataProvisionGame2020/精读档案_v2.md)、[RISK 第四轮](../IDEA_RISK_01_insurance_summary_value/IDEA_RISK01_ROUND4_ECONOMIC_CONTRIBUTION_GATE_CN.md)。

**初步对象。** 机构 `i` 选可验证或私有质量 `q_i`、承担成本 `c_i(q_i)`；共同统计产品质量 `F(q_1,\ldots,q_n)`、实际收入池 `R` 与支付规则 `p_i`；区分生产效率、参与与预算平衡。可先用抽象互补生产，不要求 SQL 或保险。

**最强竞争与未解点。** Dawande、Badewitz 和一般团队生产/机制设计理论可能已经覆盖主要条件。若只是让 `F` 非可加，研究增量弱；需要真实的联合校验、报送缺失或质量不可单独核验制度，并检验其改变已有机制的均衡。**最小下一问**：把 Badewitz 的独立测量精度放松为一项有业务依据的共同校验/相关误差后，LOO 最优激励结论在哪个最小参数条件下失效或仍成立？

### C4：技术数据单位与收益权主体不一致时，哪一种贡献游戏可被合同核验？

**现实困难。** 物理事实、机构控制权、个人/所有者权利可能不重合；即使记录级贡献可精确算，按 owner 求和与以 owner 为玩家重新定义游戏也未必相同。IDEA-05 已核玩家映射，但尚无真实权益合同和粒度对照实验。

**已有证据。** 冻结 GNN JSONL 的 `players`/`links` 说明技术玩家由生成规则决定；Faithful GSV、Owen 型先验联盟和 2D-Shapley 是直接竞争。Owen 原始正文未取得，不能据二手公式宣称边界。[IDEA-05](../../IDEA05_player_granularity/README.md)、[文献清单](../IDEA03_story_literature_deepread_v1/01_EXISTING_LITERATURE_INVENTORY.md)。

**初步对象。** 物理事实集合 `F`、权属映射 `m:F\to I`、机构联盟生产函数 `v_I` 与记录联盟函数 `v_F`、合同允许的转移。研究两种归因相等的条件与可观察性。**最强竞争与未解点。** 合作博弈分组值理论成熟；若没有权利、退出或控制上的实际冲突，只是换粒度。**最小下一问**：在一个明确合同/数据治理实例中，玩家边界究竟由退出权、提供义务还是数据产权确定；改变边界后买方能否生产同一产品？

四题均是**候选**。C1/C2 的核心问题即使去掉保险或 SQL 仍存在；SQL 仅在给出额外的合法世界或授权查询结构时不可删。C3 不要求 Shapley；C4 若真实制度没有分层收益权便不应继续付款故事。

## 五、优先深入的两个问题

**第一优先：C1，先识别任务，再讨论价值。** 它直接连接顶级会议/重要决策理论对“价值随任务和已有信息变化”的强结果，以及 R3 已证明的“数字未定但行动可定”。当前最缺的是可观察买方使用与独立结果，不是新的损失公式。下一轮宜先回到 Ai 2025 官方英文版的 §2–§4、Chen–Waggoner 的 Definition 2.2.2/2.2.3 与相关证明、Abbas–Hazen 的跨决策价值排序，以及 Brooks 等 Theorem 1/1′；然后只检验一个真实任务族/行动的最小识别命题。**筛选理由**：现实用途证据较强，理论竞争充分，可先做严格条件分析；风险是这可能完全属于已有稳健信息价值理论。

**第二优先：C2，贡献核验的最小证书。** 这项有最清楚的内部数学反例与原始结果，且受控查询有真实制度依据。下一轮应先精读 query determinacy、Černý–Grabisch 不完备博弈、AAMAS 2024 主动 Shapley 询问与 SQL 受限统计原文，核对观察模型、目标函数和算法保证；之后证明/反驳“目标机构先于完整游戏被确定”在一个非平凡数据库类中的一般条件。**筛选理由**：可验证性强且历史积累可直接用；风险是实际分账需求和独立理论增量未立。

C3 作为有价值的备选经济机制方向，优先找实际质量选择和结算规则，再决定是否放松 Dawande/Badewitz 的假设。C4 保留问题卡，但不在没有权利和退出证据时进入收益机制建模。IDEA-03 的 2C/2F 属独立计算研究储备，条件成熟时可另开同目标算法研究，不服务于本轮经济问题筛选。

## 六、研究者需要作出的决定及七项最终回答

1. **过去是否过早冻结“数据库＋汇总统计＋Shapley”？** 是，至少历史设计多次把这些层次同题捆绑；本轮建议先选一个有真实主体和可观察困难的问题，再决定是否需要 SQL、保险和 Shapley。此为对研究流程的判断，不是这些对象本身无价值。
2. **哪些论文局限更值得追问？** 优先是信号排序对买方背景与任务的依赖（Brooks §7 的开放议程，Ai/Chen 的模型范围），以及数据供给质量、参与和补偿同时内生（Dawande pp.29/50、Badewitz p.9）。Galperti 的中介承诺/规范赔偿边界值得保持观察。它们比“多加一个统计坐标”更接近经济问题，但无一已被证明是新缺口。
3. **六至七个历史方向留下什么？** IDEA-01 留下价值对象未冻结；02 留下同目标语义/强基线与明确环境故障；03 留下易分解负面结果、表示依赖、多输出复用与负贡献；04 留下摊销近似和图传播限制；05 留下玩家映射与权属问题；06 留下交付与贡献识别分离的精确反例；RISK 留下真实业务用途与统计/经济作用断层。证据级别见矩阵。
4. **此前未充分探索的独立经济/管理现象？** 任务未知下的价值识别、受控统计下的可审计贡献、共同质量投入的激励与中介承诺，均有历史或原文支点；真实制度强度依次不同，不能一并标“已发现创新”。
5. **哪些工作主要是成熟理论的具体应用？** 单纯改 `G` 后套 Shapley、二行动信息价值正部条件、共同覆盖率在比率中抵消、低图宽星形来源求解、一般不完备游戏区间，当前均有成熟直接解释。它们仍可作为基线、反例或问题动机。
6. **当前最值得重审哪两项？** C1 买方任务证据与价值识别；C2 目标特定贡献统计证书。一个研究价值形成，一个研究有限观察下的核算，暂不合并成一篇论文。
7. **下一轮先读或先证什么？** C1 先核 Ai/Chen/Brooks/Abbas–Hazen 的正式原文量词，并问“有限真实任务族下，缺买方私有背景仍可否确定机构价值排序”；C2 先核不完备博弈、主动询问和 query determinacy 的同目标边界，再问“数据库约束下能否不恢复全游戏而唯一识别一机构贡献”。两题均以能被成熟结果直接归约为重要反证。

**本轮决策边界。** 暂停 RISK-01 继续堆风险指标，收束 IDEA-03 原四格稳定瓶颈主张与当前星形族机械扩样；保留各自已验证现象和代码档案。下一步由研究者选择 C1 或 C2 的最小理论问题及真实使用/合同证据要求；本报告不启动后续模型、实验或 Git 操作。
