# 大模型方法专题 ｜ 2024 至 2026 年

检索截止 2026 年 12 月 25 日。第一轮系统速读，独立于经济理论精读队列。

[全量 BibTeX](LLM_Methods_2024_2026.bib) · [仅期刊 BibTeX](LLM_Journals_2024_2026.bib) · [可筛选的逐篇索引](INDEX.tsv) · [下方期刊目录](#期刊目录)

## 先读哪几篇

最容易混淆的三个研究目标是预测信息披露的平均效果、还原一家企业的私人判断、替企业做出有利的选择。三者用到的模型可以相同，成功的衡量标准各不相同。

| 顺序 | 文献与证据 | 速读要弄懂的问题 |
|---|---|---|
| 1 | [LM543](https://doi.org/10.1038/s41586-026-10742-x)，Nature 2026 | 作者汇集了美国 70 项预注册调查实验的 469 个效应。模型预测的处理效应与实际效应高度相关。重点看作者如何比较两个处理组，以及如何处理训练数据时间。 |
| 2 | [LM545](https://doi.org/10.1038/s41562-026-02611-4)，Nature Human Behaviour 2026 | 这篇面向 74 国约 6.7 万名真实受访者的六类经济偏好，直接检验模拟回答能否替代调查。结合第一篇看，预测组间差异的能力能否转移到个人偏好与跨国差异？ |
| 3 | [LM524](https://doi.org/10.1038/s41586-025-09215-4)，Nature 2025 | Centaur 使用人类行为数据训练。看作者怎样区分没见过的参与者和没见过的任务。评估企业行为时，也要分清新企业与新披露制度。 |
| 4 | [LM413](https://doi.org/10.1038/s43588-026-01080-z)，Nature Computational Science 2026 | 啤酒分销博弈中，作者让七个模型使用行为理论描述的决策规则。对照 231 场实验，未加引导的模型也能产生波动，却会错估时间和幅度。引导后轨迹拟合改善，程度随模型和角色变化。看哪些行为是研究者事先写入的。 |
| 5 | [LM531](https://neurips.cc/virtual/2025/poster/117505)，NeurIPS 2025，与 [LM540](https://aclanthology.org/2025.naacl-long.370/)，NAACL 2025 | 前者分析 22 个模型表现出的策略推理，后者引导模型建立高阶信念。要分清行为测量与能力干预。同一行动可能来自不同信念。 |
| 6 | [LM607](https://aclanthology.org/2026.findings-acl.1628/)，ACL Findings 2026 | 先在可求解的数据市场中检验收益差距，再放松假设。动态博弈树记忆记录交互，机制引导的反思帮助修正决策。读到没有理论答案的部分，单独记录仿真发现。 |
| 7 | [LM626](https://doi.org/10.52202/087200-0197)，COLM 2024，与 [LM121](https://cowles.yale.edu/research/cfdp-2579-training-language-models-bilateral-trade-private-information)，Cowles 讨论稿 | 前者让语言模型介入信息检验。后者考察私人信息下的议价训练。先问代理获准看到什么，再问它被训练去争取谁的利益。 |

上述是重点论文的摘要和既有笔记速读。下方全部论文均有题录，未逐篇核对正文和附录。表中“看什么”是研究者的阅读建议。

## 方法地图

| 方法 | 总数 | 期刊 | 用通俗的话理解 | 优先比较 |
|---|---:|---:|---|---|
| 训练与偏好对齐 | 27 | 13 | 用示范教它怎样行动，用奖励告诉它什么结果值得争取。微调会改变模型参数。 | [LM102](https://doi.org/10.1109/tpami.2026.3720414) 综述、[LM127](https://doi.org/10.1038/s41586-025-09422-z) 强化学习、[LM121](https://cowles.yale.edu/research/cfdp-2579-training-language-models-bilateral-trade-private-information) 双边议价 |
| 推理、规划与搜索 | 24 | 12 | 给定一个模型，在作决定时多比较几个方案，或验证关键步骤。 | [LM210](https://iclr.cc/virtual/2024/poster/18956) 自我纠错局限、[LM216](https://proceedings.mlr.press/v235/zhou24r.html) 树搜索、[LM220](https://aclanthology.org/2026.findings-emnlp.2277/) 对手建模 |
| 检索、工具与记忆 | 19 | 9 | 把目录、账本、历史报价放在模型外。模型决定查什么，程序执行授权查询。 | [LM305](https://iclr.cc/virtual/2024/poster/18095) 检索、[LM312](https://neurips.cc/virtual/2025/poster/119020) 记忆、[LM317](https://doi.org/10.1109/tkde.2025.3609486) 数据库接口 |
| 多智能体协作与仿真 | 34 | 10 | 规定谁先行动、谁能看到什么，再研究许多独立选择累积成的结果。 | [LM430](https://doi.org/10.1002/smj.70112) 管理实验、[LM424](https://aclanthology.org/2024.acl-long.829/) 宏观模拟、[LM413](https://doi.org/10.1038/s43588-026-01080-z) 行为校准 |
| 行为识别与人类验证 | 50 | 29 | 检验智能体像谁、在哪些任务上像，以及换一种披露方式后是否仍然像。 | [LM509](https://doi.org/10.1287/mksc.2023.0306) 偏好、[LM546](https://doi.org/10.1038/s41562-025-02172-y) 重复博弈、[LM543](https://doi.org/10.1038/s41586-026-10742-x) 与 [LM545](https://doi.org/10.1038/s41562-026-02611-4) 不同预测目标 |
| 谈判、委托与交易 | 32 | 2 | 把查看信息、提出报价或接受交易的权限交给代理。 | [LM626](https://doi.org/10.52202/087200-0197) 检验、[LM602](https://proceedings.colm.cc/paper_files/paper/2026/hash/fbb10d319d44f8c3b4720873e4177c65-Abstract-Conference.html) 信息泄露、[LM628](https://arxiv.org/abs/2605.13909) 成交质量 |
| 估值、拍卖与机制 | 19 | 3 | 区分为训练数据估值、给检索内容定价和为买方判断信息用途。 | [LM704](https://neurips.cc/virtual/2025/poster/115051) 训练数据、[LM702](https://neurips.cc/virtual/2026/poster/154287) 检索拍卖、[LM608](https://aclanthology.org/2025.findings-emnlp.31/) 个性化估值 |
| 评测与可靠性 | 16 | 7 | 把错误拆开看。模型可能读错数据、违反权限，或面对同一收益反复改口。 | [LM804](https://iclr.cc/virtual/2024/poster/17388) 智能体基准、[LM814](https://doi.org/10.1038/s41586-024-07421-0) 不确定性、[LM816](https://doi.org/10.1126/sciadv.adz2924) 来源表述 |

表内每篇只归一个主类，便于计数。ABM 管市场如何运行。行为博弈论提出企业如何判断对手的假设。强化学习可以训练某个参与者。语言模型既能读懂企业的任务描述，也能在规则允许时选择行动。四者可以在同一研究中分别承担这些工作。

## 哪些比较最有用

### 1. 引入行为理论能带来什么

[LM413](https://doi.org/10.1038/s43588-026-01080-z) 先让行为理论影响代理的选择，[LM531](https://neurips.cc/virtual/2025/poster/117505) 从已经观察到的选择反推行为特征。如果先在提示词中写明其他企业越多就越愿意贡献，再从仿真结果中得到相同规律，结果只说明模型遵循了指令。更有用的问题是，某一组事先指定的判断规则，能否预测未参与校准的市场条件。

### 2. 模型改进和交易改进要分开衡量

[LM121](https://cowles.yale.edu/research/cfdp-2579-training-language-models-bilateral-trade-private-information) 的 11 月稿在特定奖励和对手设置下发现，监督微调提高了代理取得的剩余份额，却降低了成交率。后续 GRPO 恢复了成交率，同时损失部分剩余优势。作者把它视为奖励设计的诊断。若平台奖励成交、企业关心扣除费用后的收益，同一代理可能在两套指标下得到相反评价。参考 [4 月稿](https://cowles.yale.edu/research/cfdp-2514-training-language-models-bilateral-trade-private-information) 和 [LM121](https://cowles.yale.edu/research/cfdp-2579-training-language-models-bilateral-trade-private-information) 所列 11 月稿，全库只计一次。

### 3. 如何从大模型方法回到统计产品

仍以运费表、运单表和编号对应表为背景。企业在交表前面对两个可能的报告。它还要判断不交表时是否能买，自己已经掌握哪些结果。下面是本项目的判断，未作为原论文结论。

| 研究用途 | 模型可以做的事 | 最有说服力的对照 | 哪种情况先用简单方法 |
|---|---|---|---|
| M1 辅助理论探索 | 从经营任务中找出会改变行动的条件，归纳已有信息如何影响新增价值 | 人工编码、相同先验和损失函数下的决策计算 | 任务已完整写成损失函数，求期望即可 |
| M2 市场仿真 | 对承诺文本、对方报价和历史行为作出反应 | 规则 ABM、可求解均衡、行为模型和真实决策数据，分别检验不同目标 | R57 基准中只剩 C 判断私人收益，先用阈值决策。只有双方行动确实相互影响时再考虑认知层级 |
| M3 委托评价 | 把企业私有的业务约束转成可核验的报告需求，指出哪些条件仍未知 | 结构化问卷、专家评价、授权 SQL 计算 | 已知目录、笔数和私人账本足以直接推出答案时，额外解释的增益有限 |

值得优先读的是披露影响购买和贡献的差别。若企业不交表也可以买，贡献的私人增益需要比较交表与不交表两种情况下的最优购买净收益，再加现金奖励、减贡献成本。披露可能同时提高两边的购买净收益。这时即使购买意愿明显提高，贡献意愿也可能不变。报告尚未生产时，任何代理都只能使用当时可得的信息。SQL 负责核对已授权的数据关系，模型不能凭空补出未来入表记录。

## 检索与复核口径

- 2024 年 53 条、2025 年 53 条、2026 年 115 条。期刊分别为 12、23、50 条。年份按所列版本，在线先发与卷期可能不同。年份差异受数据库回收和筛选影响，不据此判断增长率。
- 共 85 条期刊记录、113 条会议记录、17 条 Findings、6 条工作论文或预印本。期刊包括研究、综述和评论。会议包括立场论文和数据集评测等分轨，分轨信息可得时在索引中注明。没有给所有来源统一贴上顶刊或主会研究论文标签。
- 期刊优先检索管理学、行为科学、综合科学和 AI 方法刊。通过 [Crossref](https://search.crossref.org/)、[OpenAlex](https://openalex.org/) 与出版页查题录。会议检索 [ICML](https://proceedings.mlr.press/)、[ICLR](https://iclr.cc/)、[NeurIPS](https://neurips.cc/)、[ACL Anthology](https://aclanthology.org/) 和 [COLM](https://proceedings.colm.cc/)。复用既有专题题录。检索词包括 large language models、LLM agents、strategic reasoning、bargaining、human behavior、social simulation、auction、mechanism design、tool use、preference optimization。
- 以标题检索、定向补查和人工选录为主。部分期刊请求限流，数据库返回条数有限。对标题未提 LLM 的研究、中文期刊及其他会议覆盖有限。后续优先补搜 Management Science、Operations Research、MISQ、ISR 和经济学期刊正文里的 AI 代理用法，补查 EC、AAMAS、AAAI、KDD。没有检出不能解释为领域空白。
- 全库 221 个不同题名和链接，124 个非空 DOI 无重复。按规范化标题及 DOI 核对，改题版本仍有漏配风险。51 条匹配既有目录或队列编号，空白表示尚未匹配。LM 是本专题引用键，保留原编号。旧库包含的论文再次导入 Zotero 时仍可能重复。
- 题录纳入不改变 V1.3 精读准入。[LM121](https://cowles.yale.edu/research/cfdp-2579-training-language-models-bilateral-trade-private-information)、[LM627](https://arxiv.org/abs/2612.11839)、[LM628](https://arxiv.org/abs/2605.13909) 分别对应已同意的 B03、C01、C05。未改变 R57 基准，未新增实验或声称发现理论创新。

## 期刊目录

按刊名分组。点击每篇标题可查看来源。其余会议及工作论文请查看 [逐篇索引](INDEX.tsv)。

### Nature · 11

- LM122　2026　[Training large language models on narrow tasks can lead to broad misalignment](https://doi.org/10.1038/s41586-025-09937-5)　训练与偏好对齐
- LM123　2026　[Language models transmit behavioural traits through hidden signals in data](https://doi.org/10.1038/s41586-026-10319-8)　训练与偏好对齐
- LM124　2026　[Training language models to be warm can reduce accuracy and increase sycophancy](https://doi.org/10.1038/s41586-026-10410-0)　训练与偏好对齐
- LM314　2026　[Synthesizing scientific literature with retrieval-augmented language models](https://doi.org/10.1038/s41586-025-10072-4)　检索、工具与记忆
- LM543　2026　[Large language models can predict the results of social science experiments](https://doi.org/10.1038/s41586-026-10742-x)　行为识别与人类验证
- LM813　2026　[Evaluating large language models for accuracy incentivizes hallucinations](https://doi.org/10.1038/s41586-026-10549-w)　评测与可靠性
- LM125　2025　[Optimizing generative AI by backpropagating language model feedback](https://doi.org/10.1038/s41586-025-08661-4)　训练与偏好对齐
- LM127　2025　[DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning](https://doi.org/10.1038/s41586-025-09422-z)　训练与偏好对齐
- LM524　2025　[A foundation model to predict and capture human cognition](https://doi.org/10.1038/s41586-025-09215-4)　行为识别与人类验证
- LM814　2024　[Detecting hallucinations in large language models using semantic entropy](https://doi.org/10.1038/s41586-024-07421-0)　评测与可靠性
- LM815　2024　[Larger and more instructable language models become less reliable](https://doi.org/10.1038/s41586-024-07930-y)　评测与可靠性

### TKDE · 10

- LM126　2026　[Reliable Reasoning Path: Distilling Effective Guidance for LLM Reasoning With Knowledge Graphs](https://doi.org/10.1109/tkde.2026.3656900)　训练与偏好对齐
- LM221　2026　[Enhancing Large Language Models Reasoning via Multi-Path Optimization on Knowledge Graph](https://doi.org/10.1109/tkde.2026.3682046)　推理、规划与搜索
- LM302　2026　[Data Agents: Agentic Data Systems](https://doi.org/10.1109/tkde.2026.3736532)　检索、工具与记忆
- LM315　2026　[TimeAgent: A Training-Free LLM Agent for Time Series Foundation Models](https://doi.org/10.1109/tkde.2026.3736409)　检索、工具与记忆
- LM316　2026　[Efficient LLM-Based Subgraph Retrieval for Multi-Hop Knowledge Base Question Answering](https://doi.org/10.1109/tkde.2026.3679080)　检索、工具与记忆
- LM318　2026　[Optimizing KBQA by Correcting LLM-Generated Non-Executable Logical Form Through Knowledge-Assisted Path Reconstruction](https://doi.org/10.1109/tkde.2026.3656646)　检索、工具与记忆
- LM718　2026　[LLM-Powered KG Utility Evaluation Framework](https://doi.org/10.1109/tkde.2026.3718940)　估值、拍卖与机制
- LM719　2026　[What Do LLM Judges Evaluate in Recommendation Assessment? Disentangling Relevance, Local Diversity, and System-Level Diversity](https://doi.org/10.1109/tkde.2026.3736381)　估值、拍卖与机制
- LM222　2025　[Are Large Language Models Really Good Logical Reasoners? A Comprehensive Evaluation and Beyond](https://doi.org/10.1109/tkde.2025.3536008)　推理、规划与搜索
- LM317　2025　[Next-Generation Database Interfaces: A Survey of LLM-Based Text-to-SQL](https://doi.org/10.1109/tkde.2025.3609486)　检索、工具与记忆

### PNAS · 10

- LM409　2026　[Group size effects and collective misalignment in LLM multi-agent systems](https://doi.org/10.1073/pnas.2531697123)　多智能体协作与仿真
- LM507　2026　[Evaluating the statistical realism of LLM-generated social science data](https://doi.org/10.1073/pnas.2538145123)　行为识别与人类验证
- LM508　2026　[AI agents are sensitive to nudges](https://doi.org/10.1073/pnas.2537030123)　行为识别与人类验证
- LM516　2026　[Large language models accurately identify decision reasons in verbal reports](https://doi.org/10.1073/pnas.2526798123)　行为识别与人类验证
- LM514　2025　[AI–AI bias: Large language models favor communications generated by large language models](https://doi.org/10.1073/pnas.2415697122)　行为识别与人类验证
- LM517　2025　[Large language models show amplified cognitive biases in moral decision-making](https://doi.org/10.1073/pnas.2412015122)　行为识别与人类验证
- LM518　2025　[Using large language models to categorize strategic situations and decipher motivations behind human behaviors](https://doi.org/10.1073/pnas.2512075122)　行为识别与人类验证
- LM519　2025　[Simulating human well-being with large language models: Systematic validation and misestimation across 64,000 individuals from 64 countries](https://doi.org/10.1073/pnas.2519394122)　行为识别与人类验证
- LM515　2024　[Evaluating large language models in theory of mind tasks](https://doi.org/10.1073/pnas.2405460121)　行为识别与人类验证
- LM523　2024　[A Turing test of whether AI chatbots are behaviorally similar to humans](https://doi.org/10.1073/pnas.2313925121)　行为识别与人类验证

### TPAMI · 8

- LM102　2026　[LLM Post-Training: A Deep Dive Into Reasoning Large Language Models](https://doi.org/10.1109/tpami.2026.3720414)　训练与偏好对齐
- LM103　2026　[Low-Precision Training of Large Language Models: Methods, Challenges, and Opportunities](https://doi.org/10.1109/tpami.2026.3718968)　训练与偏好对齐
- LM104　2026　[ResLoRA: Residual Low-Rank Adaptation With Gradient Decoupling for Efficient Large Language Model Fine-Tuning](https://doi.org/10.1109/tpami.2026.3757301)　训练与偏好对齐
- LM105　2026　[Parameter-Efficient Fine-Tuning Methods for Pretrained Language Models: A Critical Review and Assessment](https://doi.org/10.1109/tpami.2026.3657354)　训练与偏好对齐
- LM201　2026　[From System 1 to System 2: A Survey of Reasoning Large Language Models](https://doi.org/10.1109/tpami.2025.3637037)　推理、规划与搜索
- LM202　2026　[Reasoning Language Models: A Blueprint](https://doi.org/10.1109/tpami.2026.3763604)　推理、规划与搜索
- LM303　2026　[Lifelong Learning of Large Language Model Based Agents: A Roadmap](https://doi.org/10.1109/tpami.2025.3650546)　检索、工具与记忆
- LM304　2025　[JARVIS -1: Open-World Multi-Task Agents With Memory-Augmented Multimodal Language Models](https://doi.org/10.1109/tpami.2024.3511593)　检索、工具与记忆

### Nature Human Behaviour · 7

- LM544　2026　[Large language models for computational social science](https://doi.org/10.1038/s41562-026-02539-9)　行为识别与人类验证
- LM545　2026　[Simulated responses from large language models are weak proxies for human economic preferences across 74 countries](https://doi.org/10.1038/s41562-026-02611-4)　行为识别与人类验证
- LM546　2025　[Playing repeated games with large language models](https://doi.org/10.1038/s41562-025-02172-y)　行为识别与人类验证
- LM549　2025　[Testing for completions that simulate altruism in early language models](https://doi.org/10.1038/s41562-025-02258-7)　行为识别与人类验证
- LM224　2024　[How to write effective prompts for large language models](https://doi.org/10.1038/s41562-024-01847-2)　推理、规划与搜索
- LM433　2024　[How large language models can reshape collective intelligence](https://doi.org/10.1038/s41562-024-01959-9)　多智能体协作与仿真
- LM550　2024　[Testing theory of mind in large language models and humans](https://doi.org/10.1038/s41562-024-01882-z)　行为识别与人类验证

### JAIR · 6

- LM107　2026　[Language Model Self-improvement by Reinforcement Learning Contemplation without External Supervision](https://doi.org/10.1613/jair.1.20097)　训练与偏好对齐
- LM203　2026　[Active Constraint Acquisition Using Large Language Models](https://doi.org/10.1613/jair.1.19277)　推理、规划与搜索
- LM205　2026　[Doing More with Less: A Survey on Routing Strategies for Resource Optimisation in Large Language Model-Based Systems](https://doi.org/10.1613/jair.1.19801)　推理、规划与搜索
- LM513　2026　[Can LLMs Replace Economic Choice Prediction Labs? The Case of Language-based Persuasion Games](https://doi.org/10.1613/jair.1.21102)　行为识别与人类验证
- LM204　2025　[Generating Streamlining Constraints with Large Language Models](https://doi.org/10.1613/jair.1.18965)　推理、规划与搜索
- LM407　2025　[Agentic Large Language Models, a Survey](https://doi.org/10.1613/jair.1.18675)　多智能体协作与仿真

### Information Systems Research · 5

- LM106　2026　[Align Generative Artificial Intelligence with Human Preferences: A Novel Large Language Model Fine-Tuning Method for Online Review Management](https://doi.org/10.1287/isre.2024.1518)　训练与偏好对齐
- LM512　2026　[From Lexicons to Large Language Models: A Holistic Evaluation of Psychometric Text Analysis in Social Science Research](https://doi.org/10.1287/isre.2024.1143)　行为识别与人类验证
- LM612　2026　[When Influencers Delegate Replies: How Social AI Agents Shape User Engagement](https://doi.org/10.1287/isre.2025.2270)　谈判、委托与交易
- LM711　2026　[Interpretable Recommendations and Parameter-Grounded LLM Explanations with Multigraph Attention](https://doi.org/10.1287/isre.2023.0549)　估值、拍卖与机制
- LM802　2026　[Quality Control for Crowd Workers and for Language Models: A Framework for Free-Text Response Evaluation with No Ground Truth](https://doi.org/10.1287/isre.2023.0426)　评测与可靠性

### Nature Communications · 4

- LM206　2026　[Bayesian teaching enables probabilistic reasoning in large language models](https://doi.org/10.1038/s41467-025-67998-6)　推理、规划与搜索
- LM207　2026　[Human analogical guidance amplifies LLM performance through cross-domain knowledge activation](https://doi.org/10.1038/s41467-026-70873-7)　推理、规划与搜索
- LM410　2026　[Disentangling interaction and bias effects in opinion dynamics of large language models](https://doi.org/10.1038/s41467-026-77340-3)　多智能体协作与仿真
- LM520　2026　[Recognising and mitigating LLM Pollution in online behavioural research](https://doi.org/10.1038/s41467-026-74621-9)　行为识别与人类验证

### Science Advances · 4

- LM412　2026　[AI agents can coordinate via majority-following beyond human scale](https://doi.org/10.1126/sciadv.aea6091)　多智能体协作与仿真
- LM411　2025　[Emergent social conventions and collective bias in LLM populations](https://doi.org/10.1126/sciadv.adu9368)　多智能体协作与仿真
- LM816　2025　[Source framing triggers systematic bias in large language models](https://doi.org/10.1126/sciadv.adz2924)　评测与可靠性
- LM434　2024　[Wisdom of the silicon crowd: LLM ensemble prediction capabilities rival human crowd accuracy](https://doi.org/10.1126/sciadv.adp1528)　多智能体协作与仿真

### Nature Machine Intelligence · 3

- LM208　2026　[Characterizing the role of reasoning tokens in large language models as state over tokens](https://doi.org/10.1038/s42256-026-01303-y)　推理、规划与搜索
- LM521　2025　[A psychometric framework for evaluating and shaping personality traits in large language models](https://doi.org/10.1038/s42256-025-01115-6)　行为识别与人类验证
- LM522　2025　[Large language models that replace human participants can harmfully misportray and flatten identity groups](https://doi.org/10.1038/s42256-025-00986-z)　行为识别与人类验证

### TMLR · 3

- LM401　2025　[Infrastructure for AI Agents](https://openreview.net/forum?id=Ckh17xN2R2)　多智能体协作与仿真
- LM503　2025　[A Survey on Large Language Model-Based Social Agents in Game-Theoretic Scenarios](https://openreview.net/forum?id=CsoSWpR5xC)　行为识别与人类验证
- LM301　2024　[LitLLMs, LLMs for Literature Review: Are we there yet?](https://arxiv.org/abs/2412.15249)　检索、工具与记忆

### Marketing Science · 3

- LM510　2026　[Large Language Models for Market Research: A Data-Augmentation Approach](https://doi.org/10.1287/mksc.2025.0009)　行为识别与人类验证
- LM509　2024　[Frontiers: Can Large Language Models Capture Human Preferences?](https://doi.org/10.1287/mksc.2023.0306)　行为识别与人类验证
- LM511　2024　[Frontiers: Determining the Validity of Large Language Models for Automated Perceptual Analysis](https://doi.org/10.1287/mksc.2023.0454)　行为识别与人类验证

### Management Science · 2

- LM101　2026　[Regurgitative Training: The Value of Real Data in Training Large Language Models](https://doi.org/10.1287/mnsc.2024.07005)　训练与偏好对齐
- LM548　2024　[Large Language Model in Creative Work: The Role of Collaboration Modality and User Expertise](https://doi.org/10.1287/mnsc.2023.03014)　行为识别与人类验证

### Patterns · 2

- LM209　2025　[Toward large reasoning models: A survey of reinforced reasoning with large language models](https://doi.org/10.1016/j.patter.2025.101370)　推理、规划与搜索
- LM803　2025　[The inadequacy of offline large language model evaluations: A need to account for personalization in model behavior](https://doi.org/10.1016/j.patter.2025.101397)　评测与可靠性

### TACL · 2

- LM801　2026　[When Do Large Language Models Exhibit Unsolicited Deception?](https://aclanthology.org/2026.tacl-1.88/)　评测与可靠性
- LM504　2025　[Human Choice Prediction in Language-based Persuasion Games: Simulation-based Off-Policy Evaluation](https://aclanthology.org/2025.tacl-1.46/)　行为识别与人类验证

### Nature Computational Science · 1

- LM413　2026　[Cognitive grounding improves LLM simulation of collective human behavior](https://doi.org/10.1038/s43588-026-01080-z)　多智能体协作与仿真

### Strategic Management Journal · 1

- LM430　2026　[Simulating strategic interactions with AI agents](https://doi.org/10.1002/smj.70112)　多智能体协作与仿真

### Artificial Intelligence · 1

- LM505　2026　[Are language models rational? The case of coherence norms and belief revision](https://doi.org/10.1016/j.artint.2026.104639)　行为识别与人类验证

### Journal of Marketing Research · 1

- LM506　2026　[EXPRESS: Causal Alignment: Augmenting Language Models with A/B Tests](https://doi.org/10.1177/00222437261510017)　行为识别与人类验证

### Autonomous Agents and Multi-Agent Systems · 1

- LM606　2026　[Finding Common Ground: Using Large Language Models to Detect Agreement in Multi-Agent Decision Conferences](https://doi.org/10.1007/s10458-026-09772-6)　谈判、委托与交易

## 方法入门笔记

[01 训练与推理，Datamart-Agent 和双边交易对照](TRAINING_01_CN.md)

[02 推理、搜索与对手建模](SEARCH_02_CN.md)
