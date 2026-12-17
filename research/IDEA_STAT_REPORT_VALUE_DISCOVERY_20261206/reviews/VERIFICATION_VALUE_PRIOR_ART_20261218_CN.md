# 验证信息的经济价值：针对 SR085 的补充精读与定向查重（2026-12-18）

## 0. 任务边界
用户明确认可“生产分工与验证能力的冲突”值得学习，但不要求新增主线。原 C1 / V0.8 Q1–Q3 保持。候选 V1：生产数据与验证信息联合采购；V2：已有统计生产结构能否减少额外验证成本、影响交易价值。目的是用最接近理论排查，提炼研究思路，不确认创新。此次检索为定向首轮，非全库穷尽或全篇证明审计。
搜索主题：data marketplace truthful contribution / verification / procurement / quality certification；costly testing / buyer verification / endogenous quality；source selection / source dependence / data repair / aggregate query / statistical constraint；peer prediction。优先2023–2026顶刊顶会，加入直接覆盖的必要经典。对项目 LITERATURE_QUEUE.tsv 全88条题录按标题/DOI核对：SR008、009、005、084、085、086已存在；新增 SR089–100 十二条；不重复编号。跨历史研究目录的全库去重仍待做。

## 1. SR085 原文：承担验证任务的主体怎么得到回报
ICML 2025, https://proceedings.mlr.press/v267/clinton25a.html 。用户上传50页稿。
- 无货币、所有主体都有同一向量估计任务，成本/方差已知，采集数与真实报告是策略。并没有独立验证服务提供者、验证费、货币补偿。
- §3 Eq(7), Figure 1(c), Appendix C pp12–13：先对服从基准最小化社会损失，同时要求每人合作损失≤独立最优损失。原文 c=(.033,.066,.1), σ=10, IR近似采集方案(71,7,0)。B的独立损失约5.138；按展示整数方案重算共享损失100/78+7*.066=1.744（原文附录用未取整方案报告约1.72）；但B若不采集仍可得100/71=1.408，故这个示例只是IR基准，不是MCBL的实际输出。
- §4 Algorithm 1：V_k中靠自身即可达到较好损失的主体改为独立最优采集；对于不在V_k且原本非零采集者，提高过小的采集量，使n_i,k*T_k≥(n_i,k^IND)^2。原文不会普遍给原本零贡献的高成本主体强制增设验证份额（第一轮可能将其改为独立采集）；不能把100条全由A改成80/20当实际算法输出。
- Algorithm 2：Eq(8)逐维IR条件满足时，V_k主体只收自身均值；推荐零贡献者收他人均值；其余比较自身提交均值与独立样本均值，以差异平方决定噪声方差，按精度加权返还估计；Eq(11)设定噪声系数。不是识别每次造假，也不是保证真实者完全无噪声。附录E.2 Lemma2–4将真实报告/估计与采集量最优分开证明；E.3由NIC且独立工作为可行偏离推出IR。非货币收益是估计改善（不是独立验证价值定价）。
- Eq(8)不成立，采用最低成本主体各维独立最优采集后共享的保守分支；F.3 Theorem4 构造独占来源，在无先验、无货币、实际采样不可观察、允许任意提交的模型中证明Ω(√m)损失。不能推广到可独立审计或有现金合同的情形。
- 核心问题是最优分工本身可能破坏验证条件，不是搭便车本身。成本矩阵还假设固定边际成本、同维同质样本、公开成本和足够采集容量；不能用成本刻画已有经营数据的代表性、关联键或覆盖。不同主体的同类业务数据可能不来自同一总体，均值差异不等于造假。

## 2. 最直接后续：SR089 AISTATS 2026（上传arXiv v4核对）
Chen, Clinton, Kandasamy, Incentivizing Truthful Submissions in a Data Marketplace for Mean Estimation, https://proceedings.mlr.press/v300/chen26c.html 。正式会议已核；下列定位按上传26页v4，不声称与9页会议版逐式一致。
§2 pp3–6：贡献者与买方分离；共同未知正态均值、已知方差、贡献者成本中介可知、买方估值公开、买方非策略性、买方使用样本均值、允许任意提交、无先验。中介不留利润，所有销售收入分配给贡献者；允许实现后的负价格/负支付，IR是事前的。§2.2 Eq(7)：完全诚实时全部N样本由最低成本者采集，福利基准OPT。
§3 Thm3.1：占优策略下无非零采集。Thm3.2：对真实报告的NE，W≤OPT−(c2−c1)（不应扩展为任意虚报均衡的结论）。§4 Algorithm1, Eq(8)–(9), Thm4.1：最低成本者N−1，第二低成本者1，其他0；全部真实样本可用于生产。第二人主要提供交叉验证信息，同时样本可进入产品。在福利机制的真实贡献均衡，Eπ_i=c_i N_i+(N_i/N)[OPT+c1−c2]，即成本+按数量分的剩余福利；实付基于两个样本均值差平方调整，d_i=c_i N_i²/σ²，买方价格同步调整实现预算平衡。不是专门给验证价值定价。例N=100,c1=1,c2=3，完全诚实成本100，执行验证方案成本102，福利损失2（给定100为原理示例）。§4.1 pp9 Lemma1–3：提交长度符合、提交均值与真实样本均值一致、最优采集量；真实提交是NE，不等于逐记录识别、唯一NE或绝无伪造。一个验证样本足够依赖单参数正态模型，作者§4 Discussion明言一般任务可能需要更多样本。
对V1的直接限制：有货币、二来源验证及效率代价已被直接研究。不能将货币补偿或生产+验证联合安排本身当作创新。SR089单一分布、销售可划分数据集，未在所核模型中讨论同一复杂报告及其交易前认证、贡献者兼买方、验证者与生产者关系结构。后续对照这些差异是否真的改变结论，而非叠加设定。

## 3. 定向竞争理论矩阵
证据：FULL_SECTION 表示实际核对正文部分；INTRO 表示正式摘要/引言；ABSTRACT表示正式题录/摘要或原文首段；BIB仅题录。没有一项仅凭摘要就宣布理论缺口或完全覆盖。
|ID|文献、渠道、入口|已覆盖问题|与V1/V2差异及后续检查|证据|
|---|---|---|---|---|
|SR089|Chen et al., AISTATS 2026; https://proceedings.mlr.press/v300/chen26c.html|现金支付验证样本；成本与真实性权衡|见§2，最强直接对标|FULL_SECTION|
|SR090|Clinton et al., NeurIPS 2025, A Cramér–von Mises Approach to Incentivizing Truthful Data Sharing; https://proceedings.nips.cc/paper_files/paper/2025/hash/fd2a6fa1b8b06b65c38421c6091fd395-Abstract-Conference.html|用两样本统计量放松高斯分布限制，真实贡献的(近似)NE|不能仅靠换分布创新；检查是否允许不同目标总体/数据库关联、验证来源内生选择|ABSTRACT|
|SR091|Sim et al., ICML 2026, Incentivizing Truthfulness and Collaborative Fairness in Bayesian Learning; https://proceedings.mlr.press/v306/sim26a.html|验证集与公平数据估值；有限预算或缺验证集的讨论|核验证集来源是否外生、经济价值是否包含报告购买行为|ABSTRACT|
|SR092|Hu, Wainwright, Bates, arXiv:2604.08821 2026, Buying Data of Unknown Quality（版本题名有差异）; https://arxiv.org/abs/2604.08821|统计信息/成本评分采购及事后检验，质量近似真实报告|高度相关工作论文，不冒称顶刊；核多来源与采购时序|ABSTRACT|
|SR008|Celik & Strausz, REStud 2026, Informative Certification: Screening versus Acquisition; https://doi.org/10.1093/restud/rdag083|筛选卖方已有私人质量信息与获取新硬信息；认证者利润最大化可限制新信息，即使技术成本为零也存在信息租金|质量状态外生二元、卖方部分私人信念、代表买方、独立垄断认证者；§1–2.2已核；应重点检查其信息结构与我方内生共同生产及平台自产自售|INTRO|
|SR009|Achim & Lefez, JET 2026, Buyer Verification and Endogenous Quality; https://www.sciencedirect.com/science/article/pii/S0022053126001274|买方支付固定成本观察噪声质量信号；卖方选择质量；过高精度可能挤掉验证净收益、导致交易失败|双边交易，质量由卖方投资选择；与贡献者构成内生变化、评价时点不同；摘要与引言已核，证明待核|INTRO|
|SR098|AER 2019, Test Design and Minimum Standards; https://doi.org/10.1257/aer.20171722|卖方购买质量测试、认证标准及收费|质量测试与交易价值并不新；检查与验证信息自身采购的关系|ABSTRACT|
|SR100|Bizzotto et al., JET 2020, Testing, disclosure and approval; https://doi.org/10.1016/j.jet.2020.105002|认证者检测与申请者主动披露的交互，承诺能力|不预设更准/更便宜验证技术必然有利|ABSTRACT|
|SR099|Miller, Resnick, Zeckhauser, MS 2005, Eliciting Informative Feedback: The Peer-Prediction Method; https://doi.org/10.1287/mnsc.1050.0379|同伴预测激励经典|区分无真值的反馈激励与产品认证|BIB|
|SR093|Dong, Saha, Srivastava, PVLDB vol.6 (2012), Less is More: Selecting Sources Wisely for Integration; https://www.vldb.org/pvldb/vol6/p37-dong.pdf|数据融合前选择来源，质量收益与采购/集成成本权衡|生产+验证的来源选择并非新概念；核质量定义、收益与交易者行为|ABSTRACT|
|SR094|Dong et al., PVLDB 2009, Integrating Conflicting Data: The Role of Source Dependence; https://dblp.org/rec/journals/pvldb/DongBS09.html|数据融合的来源依赖与真值发现|同源复制不能当独立证据；核来源依赖模型|ABSTRACT|
|SR095|Rekatsinas et al., PVLDB 2017, HoloClean; https://doi.org/10.14778/3137628.3137631|完整性约束、外部数据、统计性质共同用于数据修复|利用数据库结构验证并非新；与经济价值评价的区别需另证|ABSTRACT|
|SR096|Wang et al., SIGMOD 2014, A Sample-and-Clean Framework for Fast and Accurate Query Processing on Dirty Data; https://doi.org/10.1145/2588555.2610505 ; https://amplab.cs.berkeley.edu/publication/a-sample-and-clean-framework-for-fast-and-accurate-query-processing-on-dirty-data/|有限样本清理改进聚合查询|直接威胁V2，仅证明降低验证成本并不新；检查误差与成本基准|ABSTRACT|
|SR097|SIGMOD 2020, SCODED; https://doi.org/10.1145/3318464.3380568|统计约束错误检测|只证明用结构检测错误不构成贡献|ABSTRACT|
|SR005|Peng et al., PACMMOD/SIGMOD 2025, Reliable and Private Utility Signaling for Data Markets; https://arxiv.org/abs/2511.07975|可信私有任务效用信号与输入一致性验证|密码学证明计算/输入一致性不等于现实源数据真实；复用已读笔记，不重新立项|HISTORICAL_REVIEW|
|SR086|Bimpikis et al., MS 2024, Information Provision in Two-Sided Platforms: Optimizing for Supply; https://doi.org/10.1287/mnsc.2023.4894|质量披露影响供应者进入、定价及补贴需求|Q3最强对标之一；尚待全文核心模型精读，不宣称已完成|INTRO|

## 4. 两个候选的处置
V1（采购生产数据和验证数据）：已存在直接机制与源选择理论，降为辅助拓展。若仅将两种数据分别赋值或加总、然后求最优预算分配，创新不足。需区分生产数据改变报告R、验证数据改变对质量的信念Z、验证行为改变数据提供者的策略；三者可能相互作用，但不能直接相加为独立价值。
V2（利用关系结构减少验证成本）：数据库约束、记录匹配、数据融合、抽样清理已有成熟方法；技术层面的新颖性不成立的风险很高。作为Q1的可观测信息条件或Q3的评价成本与可信度扩展。逻辑一致性不能证明外部真实、完整性；同一来源导出的总表不是独立验证。只有对特定交易行为/均衡产生不能由现有模型复制的结果才保留。
当前结论不是两个方向已被完全解决，而是一般性叙述高度重叠，主线保持。待全文比较SR089、008、009、093、096等再做严格归约。

## 5. 如何改进 V0.8 与6.3/Astra探索
核心Q1–Q3不变；验证信息作为可选的信息结构，不新增Q4。首先严格基准设真实提交、固定规则、已知/可核验质量，避免把价值问题与造假问题混合。扩展再单独加入Z：已有可核验信息、需要采购的新信息、信息成本、平台及买方分别观察什么。评价可以揭示已知信息、也可生成新信息；需要分别区分免费任务信息消耗剩余购买价值与对可信度的学习。评价结果未必总提高购买意愿。
进入第一轮探索可以现在开始，但必须标为 provisional，不等于核心精读/广范围摘要包已完成，不假定已有创新。重点：
1. Q1 固定自身信息和任务。证明可逆汇总的条件信息等价；核普通汇总与隐藏来源构成何时造成严格Blackwell损失，何时反例。比较纯外部买方与双重身份，不预设G、W负相关。引用SR004/005/063/087以及SR085可剔除自身提交的例子。
2. Q2 用同一价格/成本/信息及选择集合对照现金、购买优惠。先检验现金+个性定价何时能复制优惠；研究哪些明确约束导致不可复制的结果。不要用任意例子或人为限制支撑创新；区分搭便车与不需要产品。对照SR084、085、089及SR022。
3. Q3 严格区分贡献前评价Z_pre和生产后购买前评价Z_buy，确保前者不使用未来数据。先固定政策检验参加构成改变，再检验平台最优政策。对照SR001、002、005、008、009、086、077；区分更准评价、信息租金、免费任务效应和供给进入。
4. 验证扩展只做竞争理论压力测试：如果额外验证仅影响共同已知精度或简单成本，能否直接归约到现有信息采购/认证模型？只有能改变Q1–Q3且产生非平凡条件或界限时再纳入。
每项产出：最接近文献及准确定位、关键假设、数学命题或明确失败的证明、反例、最小可复现实例、是否需要额外信息。禁止从新题录摘要直接得出创新确认；禁止先建复杂函数再只做数值支持；不把所有扩展塞入一个模型。

## 6. 未完成项
SR004、SR084、SR086、SR077及原计划其他证明核对仍在队列；本轮没有完成8+2精读，也没有构建全范围core/extended bib及原摘要包。SR090/091/093–100当前只作定向竞争筛选，部分旧文题录/版本细节需原文复核，SR092发表状态未证实。当前对V1/V2的判断为PARTIAL_COVERAGE/UNTESTED，不是正式新颖性结论。6.3/Astra需用户在实际可用环境选择模型，本报告不宣称调用了另一模型。