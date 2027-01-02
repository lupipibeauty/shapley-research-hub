# 研究执行 README（2026-12-06 起）

**2027-01-02　R66-6A**　[市场设计与实验索引](experiments/R66_6A/MARKET_DESIGN_CN.md) · [阶段报告](experiments/R66_6A/R66_6A_REPORT_CN.md)。六场已启动，三场完成，真实多代理实验暂停。

**2026-12-29 当前方法入口**　[大模型经济行为、实验设计与探索思路档案](reviews/LLM_AGENT_EXPERIMENT_DESIGN_CN.md)。用户要求先扩大高质量文献精读和实验设计学习范围，逐篇记录经济问题、场景、代理行为、控制、结果与方法启发；暂停无明确问题的新实验。保留 R65–R66 理论与证据，大模型中立受托评价为既定研究切入口。具体进度见 [当前状态](knowledge/CURRENT_STATE_CN.md)。下面较早计划为历史入口。

**2026-12-27 当前入口**　[R65-1 与 R65-2](experiments/R65_1_2/README.md) 已完成单一关键授权者的确定性合同分析。下一步 R65-3 比较事前评价与条件合同。

**R65-0 阶段入口**　[统一模型 V0.9 与实验二](BASE_MODEL_V0.9_CN.md) · [每轮研究约束 V1.4](RESEARCH_GUARDRAILS_V1.4_CN.md) · [R63-C5 与 R64-3 核验](experiments/R65_0/README.md)。R65-0 已完成，下一步检验备用生产路径如何影响身份合并后的最优采购。

**2026-12-27　[R63–R64 阶段索引](experiments/R63_R64_20261227/README.md)**　[私人需求与披露证明](experiments/R63_R64_20261227/R63-C4.md) · [六表联合生产](experiments/R63_R64_20261227/R64-2C.md) · [实验与小型证据](experiments/R63_R64_20261227/REPRODUCE.md)。C4 在承诺授权、私人需求方向交叉等条件下给出完整披露利润和供数严格损失。真实订单只检验生产，不识别合同。

**Codex 研究知识入口（2026-12-27）**　[按需读取的知识库](knowledge/README.md) · [当前进度与下一步](knowledge/CURRENT_STATE_CN.md) · [项目级 AGENTS.md](AGENTS.md)。新会话先读入口，再按任务加载理论、方法或实验文件；保留原始研究证据和历史版本。

**2026-12-27 实验进度**　[P1 最小市场已跑通](experiments/R62/full_market/README.md)，[实验手册](knowledge/EXPERIMENTS_CN.md#p1-check)记录复核结果与迁移边界。P2 尚未完成。

**2026-12-26 历史交接**　[R62 研究交接](experiments/R62/README.md) · [Codex 任务单](experiments/R62/CODEX.md) · [运行说明](experiments/R62/README_CN.md)。代码先复现 Info Bazaar 表 1，理论共读仍从 SR127 开始。

**R61 阶段记录**　[R61 阶段回顾与共读计划](experiments/R61/README.md) · [三个经济基准及证明](experiments/R61/BENCHMARKS_CN.md)。四项性质暂时保留，下一篇 SR127。沿用 V1.3 和 V0.8 草稿。
本目录为唯一工作入口。用户要求每轮对话、每篇精读及对比分析均同步提交GitHub，以避免重复。仅在当前对话中实际执行并核验提交，不声称后台工作。

## 文件与版本
- README_CN.md：历史转向与前期探索（保留，不作为已覆盖结论）。
- [BASE_MODEL_V0.7_CN.md](BASE_MODEL_V0.7_CN.md)：当前统一模型；V0.1–V0.6 为保留的历史版本。
- README.md：本执行规范与入口。
- LITERATURE_QUEUE.tsv：唯一文献编号、年份、期刊、原文入口、优先级、对比问题及状态。检索来源与标题记录不是全文审计。
- REVIEW_LOG.md：逐轮完成记录及下一任务。
- reviews/<ID>_CN.md：每篇论文唯一现行精读报告。同一篇的后续精读、质疑、推导直接更新对应报告；旧阶段通过文末固定Git历史链接追溯，不再另建分轮文件。跨文献研究计划及实验记录独立保存。
- MODEL_CHANGELOG.md：每轮变化与理由；有实质变化再新增BASE_MODEL_V0.x_CN.md，旧版不覆盖。
- 如需实验：experiments/<ID>/保存输入、脚本、原始输出、中文报告及复现说明。
每次开始先读取当前README、模型、队列、日志和相关旧精读；按DOI、arXiv ID、标准化标题去重；已读内容只有存在明确新问题、版本或缺失证明时才重读。

## 每篇论文执行要求
1. 核验出版日期、作者、期刊/会议、DOI、正文版本、附录及代码；保存原文入口。全文不可得标记BLOCKED_FULLTEXT，记录尝试，不补造公式、作者局限或证明。
2. 用通俗语言重建作者从现实矛盾到研究问题的逻辑；列出主体、信息集、行动顺序、价值/收益函数、均衡概念、全部与本研究有关的假设；逐条标明原文页码、节号、公式或定理号。
3. 主要定理逐条记录条件、结论及证明关键步骤；说明哪些条件有现实依据、哪些只是方便推导。作者明确局限及展望与我们的推论分列。
4. 按统一模型映射 R,Q,D_b,T1–T6,F0–F5,S1–S6,E1–E9,M1–M4。写明原文对象如何对应、是否保留产品结构、交易和输出可见性；检查完整报告/预览的区别、买方退出后效用、双方私有信息、先验/分布来源、信息可观测性和交易承诺。
5. 逐项检查：原文假设在我们的真实场景中成立吗？不成立时哪个结论/证明步骤失效？重定义变量或构造严格归约是否即可解决？先尝试最强现有方法；仅在有证据时构造针对性反例。反例只否定相应条件的普遍性，不自动证明缺口。
6. 检查更简单的商业做法（目录、质量说明、虚拟样本、承诺报价、收费/抵扣评价、咨询、订阅等）以及后续论文是否已解决问题。若需新模型明确现实参数来源；不凭任意概率、因果收益或小算例宣布创新。
7. 输出：本论文证据、适用性逐项矩阵、可吸收理论、真实差异、可能的进一步问题、反驳/反例、模型是否修订、下一篇及理由。审计结论可随新证据修改。
8. 本轮结束前提交报告、更新队列和日志、更新模型变更记录（即使无变化也说明），核验commit及回读；向用户给出链接。若无法写入，明确失败和未提交内容，不能声称同步完成。

## 双轴状态（纠正前期“已覆盖”口径）
证据进度：DISCOVERED（检索标题/出版记录）；ABSTRACT_CHECKED；PARTIAL_TEXT_CHECKED；FULL_MODEL_CHECKED；PROOF_CHECKED；BLOCKED_FULLTEXT。历史精读需重核的记录标记LEGACY_PARTIAL，不能假装当前已读全文。
场景适用性：UNTESTED；ASSUMPTIONS_MATCH（仅假设匹配）；DIRECTLY_COVERED（指定结论在本场景及条件下直接适用且有原文证据）；REDUCTION_COVERED（给出严格映射及条件）；PARTIAL_COVERAGE（明确哪些子问题可用）；MODEL_MISMATCH（证明所需条件不成立，尚非缺口）；OPEN_AFTER_AUDIT（最强基线审计后仍待研究）；ENV_BLOCKED。每一条结论必须注明作用域，不给整篇文章贴“覆盖整个场景”标签。不得以摘要或不同应用对象作为覆盖/未覆盖判据。

## 检索政策
主窗口2023–2026（截至2026-12-06，以正式期刊卷期或online first分别记录），优先MS、ISR、MISQ、Marketing Science、OR、POM，AER、Econometrica、QJE、JPE、REStud、RAND、JET及相关领域权威期刊；技术对照SIGMOD/PODS/PVLDB/ICML/EC/SODA/NeurIPS等；工作论文单列，不冒充顶刊已刊。高度相关经典不限年份。分主题检索并查前向引用、作者网页、期刊目录、参考文献。优先级P0=直接威胁/基础模型；P1=重要假设与扩展；P2=邻近机制/技术。搜集范围不等于系统综述全覆盖；记录检索式、缺失渠道、未确认条目。用户有PDF时优先核验原文。

## 当前入口（2026-12-12 R25）
- [SR001 完整精读](reviews/SR001_CN.md)、[SR002](reviews/SR002_CN.md)、[SR005](reviews/SR005_CN.md)、[SR013](reviews/SR013_CN.md)。各报告保留原始历史链接。
- [V0.7 统一基础模型](BASE_MODEL_V0.7_CN.md)：继承R15四层计划，先以行业基准报告的具体任务推导决策价值，再对照信息条件、披露与交易策略。
- 下一任务P0：冻结可复用报表和任务、SQL、口径及损失依据；对照已有R07–R14。SR001正文精读完成，附录完整证明仍待核验。无确认创新。


## 2026-12-18 文献准入规则（用户明确要求，覆盖旧阅读优先级中冲突部分）
- 核心对标和完整精读首先限定本领域公认顶刊/顶会及必要的经典理论。管科/运筹优先 MS、OR、M&SOM、POM；信息系统优先 ISR、MISQ；经济学优先 AER、Econometrica、QJE、JPE、REStud，并按具体问题选择公认权威领域期刊（如 Marketing Science、RAND、JET、AEJ: Micro、Review of Finance）；技术对照优先 ICML、NeurIPS、ICLR、PODS、SIGMOD/PACMMOD、PVLDB、EC 等。此为本项目筛选规则而非统一期刊排名；核验正式刊载、年份/online first、版本和会议轨道，不把 workshop/working paper 当顶刊发表。近三年优先，基础理论经典不限年。
- 普通/较低等级期刊默认仅题录、摘要和快速相关性判断，不自动进入完整精读、证明复现、实验复现或作为主要理论对标。即使高相关，也须先给用户说明具体可取之处及拟读章节，由用户明确认可后才能提高阅读级别。已获用户认可的例外逐条记录，不自动扩展至同刊其他文章。工作论文若非已核验顶会主会，按例外处理；此前用户已要求继续的具体文章保留。Games 2026 Anugonda 降为辅助参考，历史报告保留，停止额外复现。
- 顶刊身份仅是必要筛选条件之一；还需匹配研究问题、模型和机制。精读时必须区别理论结论和直接写入假设的现象，标记哪些简化可改变结论；不得以期刊等级代替原文证据或断言创新。
- 分两层材料：核心精读（原文定位、模型、假设、推导、适用边界）与宽范围题录/摘要（BibTeX+摘要及中文解释、标签、来源、阅读状态）；后一层不冒充全文核验。进入 Astra 前先完成核心精读和初步模型；再扩充并去重宽范围文献，供同一研究问题的深度对标。见 PRE_ASTRA_READING_PLAN_CN.md 和 BASE_MODEL_V0.8_DRAFT_CN.md。


## 2026-12-18 R46 第一轮理论探索

以 [V0.8 草案](BASE_MODEL_V0.8_DRAFT_CN.md) 为本轮基线。[R46 阅读入口](experiments/R46_C1_THEORY/README.md) 汇集模型审查、A/B/C、证明、竞争矩阵、可运行实验和否定记录。优先检验企业能否在购买前判断价值、在购买后准确扣回自有记录，以及统一说明如何影响参加。创新待核，早期版本保留。

## 2026-12-18 R47 企业自主选择运单

[研究入口](experiments/R47_STRATEGIC_SUBMISSION/README.md)　[均衡及跨区任务](experiments/R47_STRATEGIC_SUBMISSION/THEORY_CN.md)　[评价与联合给价](experiments/R47_STRATEGIC_SUBMISSION/EVALUATION_CN.md)　[竞争审查](experiments/R47_STRATEGIC_SUBMISSION/PRIOR_ART_CN.md)

复用 R42 查询、R44 数据与 R45 提交子集。原 L、H 配对中，补键后企业可能少交，全国预算价值仍提高。有跨区预测外包选择时，另一买方的价值可下降。锁价可消除该改价动机。下一步只核普通汇总与有限承诺的关系。保留 V0.8 及原有各轮。

## 2026-12-18 R48　少交哪几张运单

[四格研究入口](experiments/R48_USE_AND_PRICING/README.md)　[一般条件](experiments/R48_USE_AND_PRICING/THEORY_CN.md)　[评价与给价](experiments/R48_USE_AND_PRICING/POLICY_CN.md)　[文献归约](experiments/R48_USE_AND_PRICING/PRIOR_ART_CN.md)

锁价时可能少交一张以恢复扣重，按提交改价时可能少交专属凭证以保留低价机会。原样本接近损失峰值，按运费总体积分后的方向取决于净报酬。已区分实际交付和购买前通知。现金可以恢复供给，平台是否愿意付出信息租金仍须比较。V0.8 与历史结果保留。

## 2026-12-18 R49 初步探索：关联生产与私人重叠

[入口与历史回溯](experiments/R49_JOIN_PRIVATE_OVERLAP/README.md)　[数值和连续政策条件](experiments/R49_JOIN_PRIVATE_OVERLAP/THEORY_CN.md)　[首轮系统文献对标](experiments/R49_JOIN_PRIVATE_OVERLAP/PRIOR_ART_CN.md)

沿用 R42 不同供给组合的归档报表，用双重身份 C 对照记录重叠。固定低价排除购买门槛后，外部价值与自身贡献激励可以反向；原成本下最优名单不变，在明确成本区间内最优混合奖励的采购集合才反转。下一步先做未知重叠下的统一合同、菜单和完全信息对照，再考虑可验证的贡献前覆盖评价。未重跑 SQL，未确认创新，保留 V0.8。

## 2026-12-18 R50：估值替换、合同对照与贡献前覆盖

[归档入口](experiments/R50_REPORT_VALUATION_AND_COVERAGE/README.md) · [设计审查](experiments/R50_REPORT_VALUATION_AND_COVERAGE/DESIGN_AUDIT_CN.md) · [备选方向](experiments/R50_REPORT_VALUATION_AND_COVERAGE/NEXT_CN.md)。区分 Machine Data 理论、公共品/非嵌套合同算例、SQLite 可选提交核验。SQL 重跑得出的是条件性现象；部分告知可反转外部买方比较，关键可核验性尚未建立。不改 V0.8 或旧实验。

## 2026-12-18 R51-A：先精读再搭理论

[SR102 精读](reviews/SR102_CN.md) · [三种互补性的框架](reviews/R51_THEORY_FRAMEWORK_20261218_CN.md)。从公开原稿的跨任务定义与辅助信息实验出发，区分联合生产的报表与两份单独报表。先定义记录级 JOIN 与去重引理，再接买方价值和有条件的参与激励。下一轮先读 Machine Data 的 Scope 部分；未新做数值实验或确认创新。


## 2026-12-19 R52　共同生产的采购前核验

[理论、采购范围与实际业务时序](reviews/R52_PROCUREMENT_EVIDENCE_20261219_CN.md)。固定报价和全报价保证需要不同证据。对受限的去重覆盖接口推导核验阶数，比较先试配再验收和更早核验。公开文档未验证具体运价交易的不可退准备成本。保留 V0.8 与历史实验。


## 2026-12-19 R53–R54-3AB 阶段归档

[实验、理论结论、原始包校验清单与精读计划](reviews/R53_R54_STAGE_ARCHIVE_20261219_CN.md)。C 双重身份共同生产为主线，贡献前评价与奖励/定价联合设计为核心。已归档阶段结论及负结果，原始报告和代码包仍在文件库，尚未原样导入仓库。V0.8 保留。下一步先精读 SR116 §3.1、SR107 定理1、Bayesian Persuasion 命题1及 SR058 菜单证明，再做 R54-4。创新尚未确认。


## 2026-12-19 R54-4

[共同生产与双方参与](experiments/R54_4_PARTICIPATION/README.md)。复算 R42、R54-2A/2B。固定现金下 A 单向独立。共同优惠下有严格无纯均衡区域，旧完全信息市场中平台可用更高利润报价避开。D 只改善联合未知信息时该区域弱缩小。新增二元博弈与顺序对照，保留 V0.8，未跑新披露实验。

## 2026-12-20　论文组织与模型修订

[四篇文献比较与推导计划](reviews/LITERATURE_AND_MODEL_REVISION_20261220_CN.md) · [研究规则 V1.2](RESEARCH_GUARDRAILS_V1.2_CN.md) · [R54-7D 私人成本及参与反馈](experiments/R54_7D/README.md)。方向 C 继续。贡献前说明应具体到哪一步，先解释企业反应，再求平台最优公共说明。保留 V0.8。


## 2026-12-20　R55-A

[同样多的费用副本，什么时候值得说明来自哪里？](experiments/R55_A/README.md) 分开比较统计分组和共同来源，推导贡献前信息的作用边界，复算 R54-7C。


## 2026-12-20　R55-B1/B2

[来源覆盖与企业参与](experiments/R55_B/README.md) 复算账本配对，证明数量、覆盖分布和地区身份的作用边界。固定其他企业行为。


## 2026-12-20　R55-B3/B4

[需求相同下的退出、优惠及共同生产](experiments/R55_B34/README.md) 区分偏好交叉和费用提供者响应，复用 7D 的 62 组主成本条件，比较互补与替代来源。


## 2026-12-20　R55-B5A/B/C

[身份、采购与评价联合优化](experiments/R55_B5/README.md) 比较三类市场、四种生产和六种消息权限，另核验按库存状态支付的现金上界。


## 2026-12-20　R56

[研究初稿与复算](experiments/R56/README.md)　研究按总数支付后，征集数据前是否值得完整说明地区覆盖。包含需求重合、可核验报酬档位及其他企业参与反馈。


## 2026-12-20　R57

[研究初稿 0.2 与复算](experiments/R57/README.md)　多地区共同来源、备用路径及按总数付费后的评价价值。加入不等规模配对界、成本分布与多企业采购对照。


## 2026-12-23 双线精读
[规则 V1.3](RESEARCH_GUARDRAILS_V1.3_CN.md) · [LLM 文献队列](LLM_METHOD_LITERATURE_QUEUE.tsv) · [LLM002 最终精读](reviews/LLM002_CN.md)。共同生产事前评价主线不变；本篇作为理论建模方法参考，未确认新机制。

## 2026-12-24 XD01
[Datamart-Agent 第一轮精读](reviews/XD01_CN.md)。方法参考；理论标签与代码待核。主线与V1.3不变。

## 2026-12-24 LLM022
[策略推理与行为识别](reviews/LLM022_CN.md)。NeurIPS 2025，方法对照。

## 2026-12-25 专题速读 01
[贡献前披露与大模型方法的25项对照](reviews/SCAN01_DISCLOSURE_AND_AGENTS_CN.md)。区分使用价值、交表净增益和销售增量。预印本仅作对照，主模型与准入不变。

## 2026-12-25 大模型方法独立专题

[系统速读与期刊目录](reviews/LLM_METHODS_2024_2026/README.md) · [逐篇索引](reviews/LLM_METHODS_2024_2026/INDEX.tsv) · [全部 221 条](reviews/LLM_METHODS_2024_2026/LLM_Methods_2024_2026.bib) · [期刊子集 85 条](reviews/LLM_METHODS_2024_2026/LLM_Journals_2024_2026.bib)。保留原队列和精读准入。对照平均处理效应、私人偏好与群体轨迹，未更改主模型。

## 2026-12-25　统计产品在征集时已经具备什么

[三篇代理论文的时序对照与局部代码复现](reviews/AGENT_PRODUCT_STAGE_20261225/README.md)。区分当期报告独立可交付性、其他企业是否已授权和原始数据是否存在。运行 Info Bazaar 报价前处理、LM220 搜索递归和 Datamart-Agent 市场环境。未复现三篇论文主实验，未改动 R57。

## 2026-12-25　场景三的理论基准和本地模型试验

[备用授权如何影响两家企业参与](experiments/SCENE3_V1/README.md) · [语言模型顺序决策与条款识别](experiments/SCENE3_V1/PILOT.md)。在原表控制双方参加时的完整报告。示例中提前评价改善 C 决策却减少 A 的购买。重新报价可在全部枚举状态保证双方参加。保留合同基准和小模型失败结果，未替换 R57。

## 2026-12-25　先区分平台目标和市场效率

[多家参与条件与原两家市场的利润、总收益对照](experiments/SCENE3_OBJECTIVES/README.md)。原备用编号改变固定合同下的参与，按账本重新报价后最优名单不变。备用费用可使平台少招一家，市场仍值得招募。已知价值且可逐家定价时该例分歧消失。只作理论基准和研究建议，保留原稿。

## 2026-12-25　无智能体时的普通交易基准

[企业能否靠条件报价自行判断，平台是否愿意保留有效合作](experiments/SCENE3_NO_AGENT/README.md) · [推导与最优性证书说明](experiments/SCENE3_NO_AGENT/PROOF.md)。企业掌握自身价值后，普通菜单能实现有效采购。平台报价前可验证的价值不同，利润最优的采购结果也可能不同。沿用旧账本，未引入新模型。已保存有理数上界和复核程序。

[适用范围更正](experiments/SCENE3_NO_AGENT/SCOPE.md)。上轮的合同检验开始于 C 已知自身各方案价值、A 接受按需调用。授权前如何形成这些价值，以及多家企业共同决定同一报告是否生产，仍待研究。

## 2026-12-25　回归 R57 的理论问题

[R57 理论回溯与第七节推论](reviews/R57_THEORY_RETURN_20261225_CN.md)。已复核初稿 0.2 全部结果表。区分只降低到齐率和改变其他企业参与的情形，下一步研究多方自主供数时的最优事前说明。

## 2026-12-25　R57 第三、四节的披露收益与信息条件

[R57 第三、四节续读与补充证明](experiments/R57_RATE/README.md)。在原模型下得到披露收益的缩小速度，并推导只用总笔数和企业本地笔数设计说明的收益上界。另列企业净收益变化。

## 2026-12-25　R57 多方贡献与福利比较

[多方自主贡献时，平台利润、共同生产率与总净收益](experiments/R57_MULTI/README.md)。现金基准下求最优公共披露与福利分界，费用方可获购报优惠时证明低需求重合区间的严格增利方案。

## 2026-12-26　事前评价内容及接收人

[R58 同一份报告下的单方与联合参与评价](experiments/R58/README.md)。对照 SR001、077、086、116 与 DDM，复用 R54 的原记录，分别研究公开与私下说明。

## 2026-12-26　R58 的多企业参与名单

[主体与参与名单](experiments/R58/PARTICIPANTS_CN.md)。区分 A、C 双重身份与 D 纯供给，写出按其他企业名单判断的通式。

## 2026-12-26　R59 企业兼任买方的均衡条件

[推导与复核](experiments/R59/README.md)。固定原报告和需求，比较供买分离、部分兼任和全部兼任。三方均衡、D 的单项最优优惠及可替代供数者对公开评价的影响。

## 2026-12-26　R60 第五章的共同生产、披露与现金奖励

[推导与复核](experiments/R60/README.md) · [原文审查](experiments/R60/AUDIT_CN.md)。原三表上求得给纯供数者现金时的披露反转门槛。二元信号下联合选择现金和公开或私人评价。放宽库存可见性后重比 11 种方案。
