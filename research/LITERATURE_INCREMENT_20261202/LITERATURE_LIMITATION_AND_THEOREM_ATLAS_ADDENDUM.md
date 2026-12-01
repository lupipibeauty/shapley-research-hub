# 增量文献的模型、原文局限与研究边界

日期：2026-12-02。范围仅为 ZIP 清单 N01–N06；A01–A08 是下一轮候选，**没有完成 G1 定理级精读**。本轮没有修改 Zotero，也没有下载或重新运行任何实验。当前本地比对对象为 `<USER_HOME>\Downloads\我的文库.bib`（与 ZIP 的 `我的文库(1).bib` 哈希相同）；14 个候选 DOI 在该导出文本中均为零命中，题名关键串也未命中。这是“本次导出未检出”，不是在线 Zotero 库的绝对缺席证明。历史证据导航为 [已有研究矩阵](../RESEARCH_PROBLEM_REDISCOVERY_20261202/IDEA_RESEARCH_EVIDENCE_AND_PHENOMENA_MATRIX.md)与[研究回溯报告](../RESEARCH_PROBLEM_REDISCOVERY_20261202/RESEARCH_PROBLEM_REDISCOVERY_REPORT_CN.md)。

记号：**L0** 原文明确陈述的限制或未来工作；**L1** 由模型或定理条件限定的适用范围；**L2** 已做实验或案例没有覆盖的条件；**L3** 本项目提出的待查问题。`E0` 表示指定版本原文未取得，不能核验其中定理。PDF 页码从封面所在页计；网页原文以章节定位，不能臆造 PDF 页码。论文的“缺少机构 Shapley”只能记作范围差异，不自动成为创新缺口。

## N01 Keith 等：自然灾害保险的信息价值

**原文与对象。** [正式发表 PDF](https://strathprints.strath.ac.uk/94611/7/Keith-etal-RESS-2025-Value-of-Information-framework-for-natural-hazard-insurance.pdf)，*Reliability Engineering & System Safety* 267 (2026), 111816；线上日期为 2025 年。保险人和投保人面临单栋希腊 Patras 建筑的地震损失及保险决策。作者将风险参数 `Θ` 的不确定性纳入年预期损失与 50 年现值，在获取测试信息前后比较双方决策价值。第 2 节 PDF 第 2 页明确只改变一个 `Θ`，其余参数视为准确；案例中是 `Vs30`。式 (1) 将年预期损失、贴现和维护成本连接到寿命成本；式 (17)，PDF 第 6 页，写成 `VoI_S = PoV_S − PV_S`，`S∈{投保人,保险人}`，即后验与先验决策价值之差。它是**保险情境中直接的经济信息价值竞争工作**，不能再说保险风险信息价值尚无人研究。[原文 §2、式 (1)(17)](https://strathprints.strath.ac.uk/94611/7/Keith-etal-RESS-2025-Value-of-Information-framework-for-natural-hazard-insurance.pdf)。

- **L0，PDF 第 2 页 §2、第 12 页 §4.1：** 原文明确承认单风险参数、无免赔额、100% 预期金融损失限额、50 年、单栋建筑、完美信息和采集可行性等简化；还明确排除竞争保险人和行为因素。作者认为完美信息结果可视为潜在收益上界。[原文 §4.1](https://strathprints.strath.ac.uk/94611/7/Keith-etal-RESS-2025-Value-of-Information-framework-for-natural-hazard-insurance.pdf)。
- **L1：** 价值计算依赖双方已给定的损失、保险和选择模型；如果报告只给估计量而不说明买方行动、既有信息及信息质量，式 (17) 不能直接推出机构经济贡献。这是对模型输入条件的推论，非作者声称方法失效。
- **L2：** 案例没有真实多机构报送、完整关系型暴露与损失产品，也没有外生固定收入 `R` 的结算；保险人 VoI 在该案例某些参数下为负，投保人为正（PDF 第 11 页），不可推广为所有保险业务。[原文 §3–4](https://strathprints.strath.ac.uk/94611/7/Keith-etal-RESS-2025-Value-of-Information-framework-for-natural-hazard-insurance.pdf)。
- **L3：** RISK-01 应先问整份报告的哪一项可观察买方行动获得独立验证，再判断多家提供者的信息作用能否从可保留的统计证据中识别。强相邻竞争是 Keith 的 VoI 与项目已读的 Ai 任务依赖信息价值；不能把固定 `R` 自动当成 VoI。

## N02 Pinelli 等：飓风脆弱性模型的数据管理

**原文与对象。** [开放正式正文](https://link.springer.com/article/10.1007/s13753-020-00316-4)，*International Journal of Disaster Risk Science* 11 (2020), 790–806。决策用途是开发、校准和验证 Florida Hurricane Loss Model 的脆弱性模块。来源包括县级税务估价、NFIP 洪水保单与索赔、风灾保险组合及灾害强度数据；论文图 3 和 §6 描述先用保单号、地块号和标准化地址连接，再尝试空间匹配。作者讨论损失/重置价值比作为损害比例，与暴露事实的质量直接相关。[原文 §6、图 3](https://link.springer.com/article/10.1007/s13753-020-00316-4)。本文主要是数据与模型验证研究，**没有机构收入分配定理**。

- **L0，§6.2 与末节：** 县税册没有统一字段/格式，火险分类未必对应抗风特征，补充数据本身缺质量保障；作者明确提出进一步核验地形/粗糙度、危险模型、风洪联合模型和更多事件。[原文 §6.2、末节](https://link.springer.com/article/10.1007/s13753-020-00316-4)。
- **L1：** 损害比的解释取决于同一房屋、风险、损失与估值口径能可靠连接。匹配失败或误配会改变样本选择与估计对象；这是从数据结构推出的边界，不是“JOIN 本身带来经济互补”的证明。
- **L2：** 研究没有在同一个机构联盟 `S` 上冻结查询 `Q`、整体价值 `G` 和机构 Shapley；样本与验证重点限于其模型和可获得事件。
- **L3：** RISK-01 的多机构报送研究应区分新增来源带来的独立真信息、误配与选择偏差；项目 V1 合成机构和秩 2 不能替代这种检验。最强同题相邻是本篇的数据质量机制及 N03 的输入敏感性，而非简单 Shapley 例子。

## N03 Born、Dumm、Johnson：巨灾模型输入的认知不确定性

**原文与对象。** [Wiley 正式 HTML](https://onlinelibrary.wiley.com/doi/10.1111/rmir.12246)现可读取正文 §§1–5 与附录；正式 PDF 页内编号尚未视觉核对，期刊页码 247–269。美国 Northridge 校园 34 栋建筑和一个巨灾模型，研究建筑位置、高度、结构类型、事件目录等输入如何改变年平均损失与极端回归期损失；§4 以 16 种情景与因子分析报告主效应和相互作用。主体是保险人使用模型输出进行承保、组合及资本判断，但本文实际测的是**模型输出敏感性**，不是独立后果上的决策收益。[原文摘要、§4–5](https://onlinelibrary.wiley.com/doi/10.1111/rmir.12246)。

- **L0，§5：** 作者指出四类输入只是基础检验，建议扩展建造年份、建筑规范等，特别建议在飓风模型中检验关键输入基准；并警示复杂模型输出可能让用户忽视模型不确定性。[原文 §5](https://onlinelibrary.wiley.com/doi/10.1111/rmir.12246)。
- **L1：** 因子系数和显著性依赖该模型、给定 34 栋暴露及输入编码；组合层输出可掩盖单建筑高度效应（§4），因此“汇总变化小”不能直接解释为该输入对所有下游任务无价值。
- **L2：** 未评估新机构数据对未来损失预测或买方实际经济决策的独立改进；没有联盟贡献结算。文中对规模化财务影响的讨论不能当成本项目已观测的货币收益。
- **L3：** RISK-01 可追问在整份风险统计产品中，不同数据源的校正是否只改变内部模型输出，还是能改变外部留出事件的判断。与 N01 构成“模型敏感性 vs 经济 VoI”清晰对照。

## N04 Ingels 等：气候风险保险模型综述

**原文与对象。** [PMC 开放全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11580769/)，*Annals of the New York Academy of Sciences* 1541 (2024), 100–114。它按风险模块、保险模块梳理已有研究，不提出待核的机构贡献定理。买方/政策主体是保险人、投保人和公共政策者；输出涉及保费、保障和适应，而非整体出售数据产品的收入分配。[原文摘要、Methods/Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC11580769/)。

- **L0，摘要与 Discussion「State of the art and directions for future research」：** 作者明确写出发展中国家、非洪水灾害、非农业商业部门覆盖不足；不足一半研究采用前瞻气候情景，更少同时纳入社会经济情景；建议更细空间尺度。[原文 Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC11580769/)。
- **L1：** 这些是综述范围及建模文献中的证据缺口，不是定理失效条件，也不直接推出机构分配困难。
- **L2：** 不提供固定 `Q,G,R` 下的多机构报送观测或同目标结算对照；不能作为本项目某个算法优势的实验证据。
- **L3：** 若 RISK-01 继续，应选择有真实模型用途与独立评价的特定地区/灾害任务；“保险风险建模尚有空白”本身不足以导出收益分配问题。

## N05 Déroche：保险人视角的风险模型局限

**原文与对象。** [NHESS 正式全文](https://nhess.copernicus.org/articles/23/251/2023/)，*Natural Hazards and Earth System Sciences* 23 (2023), 251–259，邀请观点文章。作者讨论暴露、危险度、脆弱性、财务条件组成的风险模型及保险人承保、再保险与资本用途；§3–4 直接提及 PERILS 汇总的理赔/损失率可作为市场基准与脆弱性曲线材料。本文数据声明明确“未使用数据集”，因此不是 PERILS 机构级实证。[原文 §3–4、Data availability](https://nhess.copernicus.org/articles/23/251/2023/)。

- **L0，§4.1–4.3：** 作者强调模型链中不确定性量化与模型透明度不足，供应链相互依赖及未来暴露、危险和脆弱性变化难以纳入；主张更系统的不确定性方案。[原文 §4](https://nhess.copernicus.org/articles/23/251/2023/)。
- **L1：** 观点文章的风险生产框架可确立业务对象，不提供“数据新增必提升预测”的定理，亦不能推导贡献与固定份额。
- **L2：** 无数据集、无机构退出实验、无买方报告使用的独立后果。PERILS 例证只是业务说明。
- **L3：** 具体可查的是多来源质量与模型不确定性是否会使“统计边际”与“买方决策边际”排序不同；与 N01/N02 结合时需要同口径风险任务，不能凭观点文章证明该现象已存在。

## N06 AlOmeir 等：聚合查询 provenance 摘要

**版本门槛。** [IEEE 2023 期刊元数据/摘要](https://ieeexplore.ieee.org/document/10098109)确认目标是聚合结果来源的影响摘要、对比摘要及可计算算法。可读取的[作者 2021 ICDE 同题全文](https://www.cs.ubc.ca/~mkmilani/report.pdf)是**同一家族较早版本**。以下式号、定理号全部仅指 **2021 作者版**；2023 期刊版的编号、扩展与附录需单独核验，当前为 `E0_JOURNAL_FULLTEXT`。不可重复导入成两篇独立文献。

**原文对象。** 已知数据库 `D`、查询 `Q` 及答案 `a` 的 provenance，选最多 `k` 条带通配符的规则，尽量概括对答案有影响的输入记录。2021 作者版 §IV，PDF 第 5 页，式 (2) 的 `IScore` 汇总规则覆盖的来源记录影响；式 (3) 用删除单条记录前后的聚合答案差值 `|Q_a(D)-Q_a(D\{t})|` 衡量局部影响。定义 7 将 `k` 条规则的得分最大化作为摘要问题；定理 1 证明其 `IScore` 次模，证明依赖每条记录的影响权重**独立于选出的规则集**，从而支持贪心近似。[2021 作者版 §IV、Appendix B](https://www.cs.ubc.ca/~mkmilani/report.pdf)。2021 作者版 Appendix A 的 Proposition 1 又指出其另一 `AIScore` 对单调聚合如 COUNT/MIN/MAX 可次模，对 SUM/AVG 不普遍成立；这**不是**“所有贡献游戏都次模”的结论。[2021 作者版 Appendix A](https://www.cs.ubc.ca/~mkmilani/report.pdf)。

- **L0：** 2021 作者版引言明确说完整 provenance 大而难读，因此研究摘要；该版本 §VIII 提出进一步扩展来源种类和使用场景。2023 期刊版作者明确局限，**待全文核验**。不能把 2021 结论段改写为期刊版自述。
- **L1：** 已知 `D` 及记录级 provenance 是构造影响摘要的输入；“有可解释摘要”不等于“仅凭无标记最终汇总结果可恢复被隐藏机构的跨联盟 Shapley”。但可把摘要作为额外审计证据，必须做同观测模式比较。
- **L2：** 2021 作者版实验测摘要质量、效率及可读性，不是 IDEA-06 的同一 `Q,G,机构玩家,受限观察` 下贡献可识别性实验；2023 期刊版实验证据待核。
- **L3：** 对 IDEA-06 的 [114 个相容世界与目标证书现象](../IDEA06_restricted_aggregate_identifiability/05_DECISION_REPORT.md)，最直接的问题是：记录级影响摘要在匿名或不留机构映射时能否形成**目标贡献充分证书**，还是只提供可解释的近似描述？强竞争同时包括 query determinacy、不完全合作博弈与本篇摘要算法。该问题尚无新颖性判定。

## 导入状态与可导入元数据

本轮没有 Zotero 写权限，也没有执行导入。正式导入时按 CSV 中 DOI、题名及作者再核一次在线库；N06 的 2021/2023 只保留一个主家族条目，N01 的 2025 online/2026 volume 只保留正式 2026 条目。以下 BibTeX 可作为候选导入草案，作者与刊次以对应官方页面为准：

```bibtex
@article{Keith2026NaturalHazardVoI, title={Value of Information framework for natural hazard insurance}, author={Keith, Susanna and Tubaldi, Enrico and Gkimprixis, Athanasios and Douglas, John and Pytharouli, Stella}, journal={Reliability Engineering & System Safety}, volume={267}, pages={111816}, year={2026}, doi={10.1016/j.ress.2025.111816}}
@article{Pinelli2020HurricaneData, title={Uncertainty Reduction Through Data Management in the Development, Validation, Calibration, and Operation of a Hurricane Vulnerability Model}, author={Pinelli, Jean-Paul and Da Cruz, Josemar and Gurley, Kurtis and Paleo-Torres, Andres Santiago and Baradaranshoraka, Mohammad and Cocke, Steven and Shin, Dongwook}, journal={International Journal of Disaster Risk Science}, volume={11}, pages={790--806}, year={2020}, doi={10.1007/s13753-020-00316-4}}
@article{Born2023CatModelUncertainty, title={Epistemic uncertainty in catastrophe models---A base level examination}, author={Born, Patricia and Dumm, Randy and Johnson, Mark E.}, journal={Risk Management and Insurance Review}, volume={26}, number={2}, pages={247--269}, year={2023}, doi={10.1111/rmir.12246}}
@article{Ingels2024ClimateInsurance, title={The state of the art and future of climate risk insurance modeling}, author={Ingels, Michiel W. and Botzen, W. J. Wouter and Aerts, Jeroen C. J. H. and Brusselaers, Jan and Tesselaar, Max}, journal={Annals of the New York Academy of Sciences}, volume={1541}, number={1}, pages={100--114}, year={2024}, doi={10.1111/nyas.15255}}
@article{Deroche2023InsurerPerspective, title={Invited perspectives: An insurer's perspective on the knowns and unknowns in natural hazard risk modelling}, author={Déroche, Madeleine-Sophie}, journal={Natural Hazards and Earth System Sciences}, volume={23}, pages={251--259}, year={2023}, doi={10.5194/nhess-23-251-2023}}
@article{AlOmeir2023AggregateProvenance, title={Summarizing Provenance of Aggregate Query Results in Relational Databases}, author={AlOmeir, Omar and Lai, Eugenie Yujing and Milani, Mostafa and Pottinger, Rachel}, journal={IEEE Transactions on Knowledge and Data Engineering}, volume={35}, number={10}, pages={10695--10709}, year={2023}, doi={10.1109/TKDE.2023.3265840}}
```

## A01–A08 追加候选的同题筛选依据

这些候选的 DOI/题名在本次 Bib 导出未检出，但还没有进入全文局限抽取。**A01** [Zhang 等 NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/2fed719c7af739e5a8615170629ed7fc-Abstract-Conference.html)直接将卖方质量、退出与定价联系起来，是 C3 相对 Dawande/Badewitz 的新增同题竞争；其市场是 LLM 标注数据，并非外生固定 `R`。**A02** [Witzki 等 2026](https://link.springer.com/article/10.1007/s11301-026-00621-0)梳理用户分享激励，有助于给 C3 找真实行为边界，但个人用户证据不能直接当机构合同。**A03** [Steptoe 等 2022](https://onlinelibrary.wiley.com/doi/10.1111/rmir.12199)讨论未来气候模拟与开放风险模型，是 N03/N04 的风险输入相邻文献。**A04** [Bienvenu 等 2026](https://www.sciencedirect.com/science/article/pii/S0004370226001451)是 KR 2024 同题扩展家族，在本体中介查询的 drastic Shapley 上给出复杂度划分；须先证与 IDEA-02 的同一查询/价值目标才可比较。**A05** [Malings–Pozzi 2019](https://par.nsf.gov/servlets/purl/10090424)研究 VoI 的非次模性，可直接反驳“多来源信息一定边际递减”的轻率假定。**A06** [Adland 等 2021](https://www.sciencedirect.com/science/article/pii/S0951832021000466)用真实航运索赔、天气及轨迹检验增量预测效果，并讨论单一保险人数据的选择偏差；可作为 N02 的独立效果设计参照，不能与 PERILS 样本混同。**A07** [Verzobio 等 2021 作者稿](https://strathprints.strath.ac.uk/75864/)讨论所有人/管理人行动不一致时负 VoI，是 N01 与 IDEA-03 负贡献的机制反例；负 VoI 与负 Shapley 不是一回事。**A08** [Beven 等 2018](https://nhess.copernicus.org/articles/18/2769/2018/nhess-18-2769-2018.html)提供风险评估中认知不确定性的假设树与良好实践，与 N05 相邻；其贡献是条件披露框架，不是机构收入分配理论。
