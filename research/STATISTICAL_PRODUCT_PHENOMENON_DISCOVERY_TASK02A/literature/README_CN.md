# TASK02A 文献精读与现象发现入口（第一、二批）
日期：2026-12-06。此目录为新增续研材料，未改动历史实验、原始文献或Excel。
目的：让Codex利用已完成的原文阅读及实验结果，集中开展汇总统计产品的经济现象发现，而不是重复复现或从摘要重新撞题。

## 1. 第一、二批已完成
| 文件 | 版本及内容 | 状态 |
|---|---|---|
| [ADS_V2_DEEP_READING_CN.md](ADS_V2_DEEP_READING_CN.md) | arXiv v2（2026-10-27）；三类生产依赖、三个原例、定义及定理、估计算法、实验、结构不确定、作者局限、ADS-R1继承及候选问题 | SOURCE_CHECKED |
| [ICML2025_INSTRUMENTAL_VALUE_DEEP_READING_CN.md](ICML2025_INSTRUMENTAL_VALUE_DEEP_READING_CN.md) | ICML 2025正式版35页；DPP、定义2.1–2.5、命题2.6、定理2.7、线性高斯例、两类定制定价、证明边界、INFO-PRODUCTION继承及候选问题 | SOURCE_CHECKED |
| [POM2023_ROBIN_HOOD_DEEP_READING_CN.md](POM2023_ROBIN_HOOD_DEEP_READING_CN.md) | 正式出版版，PROP/HYB/RHOOD、阈值区域、经济性质、独立算例、预算边界、作者展望及多维统计研究入口 | MAIN_TEXT_CHECKED；附录待取得 |
| [RESTUD2024_VALUE_OF_DATA_RECORDS_DEEP_READING_CN.md](RESTUD2024_VALUE_OF_DATA_RECORDS_DEEP_READING_CN.md) | 2022-10-31作者稿，正式题录DOI 10.1093/restud/rdad044；原对偶模型、pooling externality、独立算例、§5约束型外部性展望、统计生产适用边界 | AUTHOR_MANUSCRIPT_CHECKED |
原文直接入口：ADS https://arxiv.org/html/2511.12863v2 ；ICML https://proceedings.mlr.press/v267/ai25c.html 及 https://raw.githubusercontent.com/mlresearch/v267/main/assets/ai25c/ai25c.pdf 。
每份报告均区分原文、历史研究和独立推论；未声称重新复跑全部作者实验。当前原文核验到具体定义、命题和关键证明，不等同于逐行形式证明审计。

## 2. Codex阅读顺序
1. 阅读两份精读报告，提炼研究问题发现逻辑，不需要重新实现ADS或ICML算法。
2. 对照历史冻结提交 e4a15cef2b043232afbd749dc8f86f16caaf9f92 下 research/IDEA_HORIZONTAL_PRODUCTION_20261203/ 的ADS_R1、R4、R5及INFO_PRODUCTION_R1/R2；报告已指出已有结果及限制。
3. 阅读POM与REStud两篇第二批报告，重点对照POM的有效数据量及分配稳定性，和REStud的约束型外部性及对偶价值。之后再读待完成的后续精读报告。
4. 从真实产品生产条件与作者局限发散，优先寻找未充分解释的收益分配现象。
5. DeepSeek独立发散、交换观点、经济后果追问、同条件理论挑战。保存实际交互、原文依据、修正记录，不伪造推理过程或虚构结论。

## 3. 后续文献分批登记
| 批次 | 文献 | 深入重点 | 状态 |
|---|---|---|---|
| 02 | Robin Hood to the Rescue: Sustainable Revenue-Allocation Schemes for Data Cooperatives（POM 2023，10.1111/poms.13995） | 数据有效量、质量、隐私成本、收益分配、参与与稳定性；多维统计生产条件是否改变原模型 | REPORT_READY |
| 02 | The Value of Data Records（REStud 2024；作者稿 https://alevkun.github.io/assets/pdf/glp.pdf） | 直接收益、共同使用外部性、最优披露、对偶价值；不能只以汇总产品行业不同主张创新 | REPORT_READY |
| 03 | COTRA: A Data Trading Framework for Multi-Source Data Cooperation | 独立/关系产品、覆盖、价格与收益分配；继承COTRA-R1，核验正式题录 | PENDING |
| 03 | Machine Data: Market and Analytics（Management Science，10.1287/mnsc.2023.00674） | 规模、范围与分析服务协同；生产者角色和收益 | PENDING |
| 04 | The Data Provision Game: Researching Revenue Sharing in Collaborative Data Networks | 合作数据网络中的参与角色、收入规则与假设 | PENDING |
| 04 | Fair Revenue Distribution in Data Markets（AAMAS 2026） | 卖方补偿与数据配置；注意扩展摘要证据边界 | PENDING |
| 04 | Toward Replication-Robust Analytics Markets（10.1287/ijds.2025.0075） | 复制与真实替代投入、策略问题 | PENDING |
| 05 | From Fairness to Truthfulness: Rethinking Data Valuation Design | 估值与激励真实性、成本 | PENDING |
| 05 | Algorithms to the Rescue: Market Mechanisms for Consensual Trading of Unbiased Individual Data | 数据收集代表性、隐私补偿、经济机制；仅在现象需要时深化 | PENDING |
| 05 | The Economics of Data Unions；Economies of Scope in Data Aggregation；Data brokers co-opetition；Data Brokers Competition, Synergic Datasets, and Endogenous Information Value | 集体收益、投入互补及合作 | PENDING |
| 06 | The Data Product Canvas；From Sharing to Profiting；Selling and Monetizing Data in B2B Markets；Data Ecosystems in IS Research；Data and Incentives | 作者展望及实际商业信息产品现象 | PENDING |
以上为待执行目录，不代表已精读。题录、版本、DOI须以原文重新核验。前沿Excel是索引，不能替代原文。

## 4. 不重复的研究边界
- 不重新用门槛Shapley、JOIN顺序、有限总体零值例或高斯压缩例证明已知现象。
- 不把查询归因、算法性能、定价或一般企业共享博弈改成主线。
- 不预设特定价值函数；先找具体经济事实、参与角色、价值产生及补偿矛盾。
- 底层数据资产、统计需求、完整产品及成交收入R暂保持固定；放松任何条件须说明必要性。
- 发现相邻理论不等于候选方向被淘汰，先充分发展现象，再判断同条件覆盖。
- 区分数据内容、生产可行性、产品使用价值与现金收益；不凭报告份额不同就宣称经济问题。
- 公开仓库只保存可分享的研究笔记和公开来源，不上传API Key、私有数据、原始未授权交互或未获授权的论文全文。

## 5. 第二批新增的研究检查点
- REStud正确DOI为10.1093/restud/rdad044；作者稿中的q为连续记录数量，不是概率向量。§5明确提出其他跨记录约束可能引发外部性，这是真正的发散起点，不能直接宣布原创。
- POM完整正文已覆盖异质成本、过度共享、均衡及联盟稳定。HYB的IR存在失败区域；随机数据量下均衡期望预算平衡不等同逐实现固定R守恒。其补充证明A–P未取得，勿声称已核验全部附录。
- REStud对偶单位价值依赖线性可行集合与一次齐次目标；固定统计发布要求可能破坏齐次性。先研究实际生产约束与经济用途，再检查边际价值和收益分解是否能同时成立。单一门槛不算新现象。
