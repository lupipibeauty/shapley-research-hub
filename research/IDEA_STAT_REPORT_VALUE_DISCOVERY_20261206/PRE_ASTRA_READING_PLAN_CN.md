# 进入 Astra 前的准备路线（2026-12-18）
目标：围绕已经确定的统计产品共同生产、交易前价值评价与企业贡献行为继续深入，不让 Astra 从零选题。先在当前窗口做初步模型和核心理论精读，随后准备宽范围题录摘要及理论定位索引，最后独立反驳、推导和仿真。准入门槛见 README.md（普通期刊深入精读须用户认可）。
## 1. 核心 8 篇 + 2 个经典工具
|编号/入口|论文、出处|目前证据|进入 Astra 前最小验收|
|---|---|---|---|
|SR001 / reviews/SR001_CN.md|Data Evaluation: Mechanisms and Implications, MS 2026|正文主模型已核|补关键附录，价值从经营决策推导、信号/分离混同、卖方披露激励；不把竞争者结论套到独立平台|
|SR004 / https://proceedings.mlr.press/v267/ai25c.html|Ai et al., An Instrumental Value for Data Production and its Application to Data Pricing, ICML 2025|历史部分阅读|核价值定义、完美/有限定制、先验和信息可用性、定价假设；补正文定理和关键证明|
|SR002 / reviews/SR002_CN.md|Providing Data Samples for Free, MS 2023|核心证明已核|补与剩余价值、免费信息和先验分歧直接相关的关键推导，不重复全部阅读|
|SR005 / reviews/SR005_CN.md|Reliable and Private Utility Signaling for Data Markets, PACMMOD/SIGMOD 2025|经济证明已核|复查可验证的输入、输出效用、价格承诺、真实报告；不把密码学保障当输入真实性|
|SR084 / reviews/ALAEI_DATA_COLLABORATION_CN.md|Incentivizing Data Collaboration, EC 2026 接收记录/期刊工作稿|§2–3及A.1已核；§4–5待深读|相关性、努力、收益/报告依赖与外部选择、关键证明；明确发表状态及历史阅读例外|
|SR085 / reviews/SR085_CN.md|Clinton et al., Collaborative Mean Estimation Among Heterogeneous Strategic Agents, ICML 2025|本轮正文§1–7及附录B/C/D.1部分初读，未完整证明|式3–8、可执行分工、Theorem1–5关键假设/证明、欺骗与IR约束|
|SR086 / https://doi.org/10.1287/mnsc.2023.4894|Bimpikis et al., Information Provision in Two-Sided Platforms: Optimizing for Supply, MS 70(7),4533–4547 (2024)|用户上传旧稿，摘要/引言线索|核正式题名及版本；动态供给、质量发现、披露时点、补贴、平台收入；学习结论依赖何处|
|SR077|Bimpikis & Mantegazza, Strategic Release of Information in Platforms: Entry, Competition, and Welfare, OR 71(5),1619–1635 (2023)|摘要|核心模型、供应进入与定价、政策条件、福利，明确与共同生产的异同|
|SR087|Blackwell, Equivalent Comparisons of Experiments, Ann. Math. Stat. (1953), DOI 10.1214/aoms/1177729032|理论工具，原文待核|garbling/信息序的必要条件及任务适用性；支撑 R45 不是创新本身|
|SR088|Milgrom & Roberts, Rationalizability, Learning, and Equilibrium in Games with Strategic Complementarities, Econometrica (1990), DOI 10.2307/2938316|理论工具，原文待核|递增差异、极端均衡、比较静态所需条件；不预设C1战略互补|
优先完成 SR085→SR004→SR084→SR086→SR077，再按未完成的证明补 SR001/2/5，同时按需读两个经典工具。已有 SR013 等保留历史状态，辅助对比；不自动扩大为全篇重读。若发现 ISR SR003、SR022、REStud SR034 等成为直接竞争理论，增加少量核心阅读必须记录理由。当前并非8+2均已完成。
## 2. 理论定位卡片（每篇主报告固定一个小节，聚合成最终索引）
字段：paper_id, canonical_version, exact_locator（PDF印刷页/节/公式/定理/附录）, mechanism, actors, decision_sequence, observability, payoff_or_loss, assumptions, derivation_steps, theorem_conditions, conclusion, known_counterexample, mapping_to_V0.8, reusable_method, failed_assumption, evidence_status, next_check。
每个假设给标签 H-DATA（同质/结构/关联）、H-INFO（信念/私人信息/可核验）、H-UTILITY（任务与成本）、H-TIME（决策时序/承诺）、H-ROLE（主体与外部选择）、H-EQ（均衡及选择）。标注基础定义/方便求解/关键识别或证明条件；不得把摘要推断写成原文结论。区分作者定理、我方标准推导、数值观察、待证候选。
## 3. 最终宽范围资料包（核心阅读后实际收集）
复用 LITERATURE_QUEUE.tsv 当前83篇旧记录，再按 DOI/arXiv/标题合并历史 bib 和文献表，核验真实标题/作者/版本/出版信息。分主题扩大：信息销售/评价；贡献者同时使用产品；信息生产与共同生产；信息披露与供给；数据互补与替代/查询结构；战略参与/信息序。重点2023–2026顶刊/顶会、必要经典。按 DOI 去重，不用任意篇数代替质量。
拟交付：core.bib、extended.bib、abstracts.tsv（原文可得则保存来源指向及允许使用的摘要，中文解释或译文遵守原文使用边界；缺失明确标注）、theory_index.tsv、assumption_map.md、V0.8 初步模型、evidence_matrix.tsv、R42–R45 可复现文件清单、Astra任务说明。队列现有书目状态不是摘要已完整获取，不宣称本轮已生成宽范围包。
## 4. Astra 工作范围与完成条件
先要求严格核验已存在模型、符号和证据，不重写方向；按 Q1–Q3 分析最接近的理论/可归约性、推导中断处、一般成立条件、反例、可检验机制；给出优先候选而不是强凑创新。核心精读有证据状态、明确剩余不可得资料，模型及理论索引已版本化，宽范围书目摘要去重和来源核对后才交接。未达到L5不等于不能使用，但不得假装证明已核验。

## 5. 2026-12-18 增量：先行探索与验证问题查重
按用户要求，可先基于V0.8和已核核心文献开展6.3/Astra第一轮理论压力测试，不要求等到所有文献证明核对完才开始，但标明provisional；正式交接仍按原验收。新增候选V1/V2只作竞争理论与模型边界，不新增主线。详见 [reviews/VERIFICATION_VALUE_PRIOR_ART_20261218_CN.md](reviews/VERIFICATION_VALUE_PRIOR_ART_20261218_CN.md)；SR089 AISTATS 2026是验证采购与货币支付的直接对标，已核上传v4 §2–4，正式版逐式对照待做。新增SR089–100进入队列，其他精读顺序暂不改变。优先探索：Q1自有信息与汇总可逆/不可逆；Q2现金+定价能否复制折扣；Q3评价时序、贡献构成及供给理论归约。先审计已有模型、结论和反例，再找有理论价值的差异；不让模型从零选题。当前未完成宽范围bib/摘要包，不宣称已完成正式交接或已经调用另一模型。

## 6. 2026-12-18 四篇正文补充精读
已核 SR004 arXiv v1 §2–4、SR084 历史上传稿§4.3–5、SR086 上传旧稿§1–6主要结果、SR077 作者稿§1–5核心模型/命题/定理与附录A部分。统一报告 [CORE_READING_SR004_084_086_077_20261218_CN.md](reviews/CORE_READING_SR004_084_086_077_20261218_CN.md)。状态为 CORE_MODEL_CHECKED / PROOF_PARTIAL，正式版逐式对照和完整证明尚未完成。Q3尤其须面对SR077（进入前披露）与SR086（披露改变供给构成及补贴）；不得将上述一般现象作为新贡献。下一步优先补SR001/002/005特定证明和SR087/088工具，并以四篇核心对照推进V0.8理论压力测试。仍不宣称正式Astra交接完成。
