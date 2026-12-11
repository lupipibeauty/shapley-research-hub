# SR002 统一精读报告：Providing Data Samples for Free
整合日期：2026-12-12。唯一现行入口，保留R01–R04原始内容。以R02全文与R03/R04后续分析为准，R01获取失败仅为历史状态。原文标量正态、完整信息、卖方不能提前独立处理信号的条件不可直接用于结构化报表；多维对照及假设扩展为我们自己的推导。正式刊载版尚未逐式核对。本轮为归档整理，不重新声称完成证明。

---
## 原文获取、全文精读与模型
[原始记录](https://github.com/lupipibeauty/shapley-research-hub/blob/4e81a00e512aa63742481dfceeca2f8b5665c160/research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/reviews/SR002_CN.md)

### SR002 全文获取记录 R01
2026-12-06。Providing Data Samples for Free，Drakopoulos & Makhdoumi，Management Science 69(6), 3536–3560，2023（online 2022-11-04）。DOI https://doi.org/10.1287/mnsc.2022.4534 。正式摘要、https://scholars.duke.edu/publication/1649491 与 SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3611003 已核。出版商PDF https://pubsonline.informs.org/doi/pdf/10.1287/mnsc.2022.4534 、推定在线附录路径、SSRN PDF下载均不可访问；作者主页未找到可读PDF，用户Library检索只找到书目及历史摘要。BLOCKED_FULLTEXT / UNTESTED。未核对公式、证明与作者局限，不依据摘要判覆盖。优先待用户上传全文，暂按README备用顺序阅读SR005。

### R02 用户提供全文后的精读（2026-12-06）
来源：ssrn-3611003.pdf，41页，用户上传工作论文版，PDF创建日期2021-08-30。页码均为该稿，非正式排版版本。期刊正式发表：Management Science 2023，69(6)，3536–3560，DOI 10.1287/mnsc.2022.4534。解除全文阻塞。PROOF_CHECKED（核心模型和关键证明，不代表全部数值和证明独立复现）；PARTIAL_COVERAGE（具体范围如下）。不上传原文PDF。

#### 1 问题发现
pp1–7：Acxiom的一次性售卖及动态咨询/测量服务。信息可直接使用，免费样本有hold-up问题（消耗剩余价值）。然而市场存在免费试用和逐步销售。作者问：哪些情况下先免费给样本、再收费，反而提高卖方收入？比较估计精度与下游经营决策。Figure 2的两张热力图说明估计任务价值只依赖方差，而定价任务亦依赖估计位置。原文§1.3明确与Babaioff et al. 2012（卖方已知状态）区分，本研究双方共同学习。

#### 2 信息与交易模型（pp7–12）
M1一卖一买，卖方垄断。theta为未知标量，a为买方行动，u(a,theta)为收益。全量数据可完美揭示theta。重要：§2.2 p9，卖方虽持有数据，但交易前不能独立抽取买方目标参数，不知目标市场等；样本事前不可区分，仅能按数量提供。买方先验N(theta0,sigma0^2)，卖方先验N(theta0+mu_b,sigma_S^2)，sigma_S^2=sigma0^2+sigma_b^2；mu_b<0表示卖方认为买方初始均值高估。双方先验不同但认同条件信号分布（Definition1）；主模型双方知道收益函数，买方如实报告初始和逐轮估计，卖方利用历史客户偏差形成先验；通常以卖方先验为真。Fig3 p11四阶段：卖方历史学习；买方报告初始估计；逐步交易；终端行动。免费政策先给样本直到停止量T，再给剩余；动态收费政策还收每步价格。买方退出可利用已有信息。连续t是样本量而非实际时间，不折现。作者以分析咨询解释强假设。

#### 3 价值与求解（§2.1、§3）
U(I)=max_a E_B[u(a,theta)|I]；BR(I)=E_B[max_a u(a,theta)|I]-U(I)，剩余完美信息价值；只有全量数据揭示theta或足以达到完美信息决策收益时才等于剩余数据价值。Y_t=theta*t+sigma*B_t（式1）；整数t等价同方差独立正态样本。Prop1：v_t=sigma0^2*sigma^2/(sigma0^2*t+sigma^2)，m_t=v_t*(theta0/sigma0^2+Y_t/sigma^2)。卖方类似更新，g_t=m_s,t-m_t。Lemma1：E_B dm=0，E_S dm=g_t*v_t/sigma^2 dt，dv=-v_t^2/sigma^2 dt，E[(dm)^2]=v_t^2/sigma^2 dt（主导项）。两类任务：
- 平方误差u=-(a-theta)^2，BR=v_t，不随m变化，免费给样本只减剩余价值；损失单位并非必然货币。
- D(a)=1-exp(theta)*a，u=aD(a)。a*=0.5exp(-m-v/2)，U=0.25exp(-m-v/2)，完美信息期望收益=0.25exp(-m+v/2)，BR=0.25exp(-m)*(exp(v/2)-exp(-v/2))（式3）。估计m下降，剩余价值增加。lambda=exp(theta)是需求斜率参数，不是一般恒定价格弹性。模型收入不等于真实利润。

#### 4 核心定理、证明及解决方法（§4、Appendix A/B）
- Lemma2（p15，证p29）：买方BR超鞅，U次鞅；max线性期望凸，完美信息期望线性，故BR凹；贝叶斯后验鞅和Jensen得结论。条件期望意义，不是每个实现值单调。一般信息价值理论可吸收。
- Lemma3（p16，证p30）：最终停止时，全量信息价值不低于部分信号；在卖方知道买方估值、无额外边际交付成本、最终报价能提取剩余价值、平局购买等条件下，收BR。不能推成多维报表只能整份卖。
- Lemma4/Theorem1（pp17–18，证pp30–31）：Ito及Lemma1得卖方视角BR漂移符号 L=(1/2)BR_mm-BR_v+(g_t/v_t)BR_m。前两项非正是信息消耗，后一项是改变买方认识的效应。初始L>0是某免费策略提高卖方预期收入的充分条件；全相关状态L<=0是立即出售在免费策略类最优的充分条件。利用有界停止/超鞅等论证；需通常的可积条件。不是一般充要条件。初始L<=0不排除未来继续价值。买方与卖方对未来的期望不同。
- 上传稿p17 Lemma4(a)减项印成下一期BR而非当前BR；Lemma4及证明中乘子分母印作sigma0^2，与Lemma1的sigma^2不一致。按Lemma1应为v_t^2/sigma^2，符号结论不受正系数影响，数值流价需核正。只针对上传稿，正式版未核。
- Prop2 p19、证明p31：V=max{BR,E_S V_next}，继续区PDE (1/2)V_mm-V_v+(g/v)V_m=0，停止边界V=BR。严格最优停止验证还需V>=BR、停止区生成元不正、适当可积等；本轮核核心步骤，不称全证明复现。Example2 sigma_b=0时g/v=mu_b/v0；初始充分条件mu_b<v0/(1-exp(v0))。文中给停止方差vbar=log(1-v0/mu_b)，T由v_T=vbar决定，退化两轮。一般sigma_b>0停止依赖学习路径，§4.3提出myopic局部漂移停止及Cor1/2。§4.4式11/12及Cor3是逐步收费+最终出售特定策略，流价取买方当前预期U增量；不是一般动态机制最优解。Figure4–7是模型数值分析，非真实交易日志。
- Appendix B.1 pp37–40：买方初始估计私人，卖方对其设正态分布；比较初始最优固定价p*一次性出售和给K样本后仍收p*。Prop3在BR_m严格同号、方差导数有限、偏差方向及规模适当等条件下存在K提高收入。已考虑买方不如实报告，但只比较两个方案，并非一般机制最优。工作稿Lemma5的方差展开需复核：若theta=theta0+b且b独立theta0，theta0与theta有协方差，不能直接忽略；正式版未核。作者脚注6指出K数值优化不稳定。
- Appendix B.2 p41 Prop4：共同先验下，文中动态策略类一次性出售最优；每步收费不超过预期增量收益，共同概率测度下求和不超过初始完美信息价值。不能推广到卖方私有已实现报表、主动选择披露、竞争、多买方等。

#### 5 作者承认的局限（与自己的推论分开）
§2.4 pp10–11：真实报告设定；完全战略沟通涉及困难的动态机制设计，B.1只是比较两个固定价方案。§2.6 p12：离散样本可表达为Brownian信号，但离散跳跃策略引入组合困难，排除最终全量披露以外的离散跳跃；人工交互不适合很多轮，自动化较可行；未考虑真实时间、传输上限、期限、折现，作者提未来方向。§4.2 Insights4/5 pp20–21：若卖方先验不准，免费策略可能损害真实预期收入，只有部分充分条件。§1.3脚注p5：忽略数据使用改变后续数据生成。§B.1：不求一般动态最优机制。

#### 6 代入我们的V0.2并修订
(1) 必须区分已经实现的报表R与实际经济状态omega。若theta映射报表数值，统计平台通常知道theta，违背原文卖方不能独立处理目标信号的设定；若theta映射市场真实状态，R通常只是有误差的有限信号，不能默认全量完美揭示omega，BR不等于R价值。两种映射不可混用。可归约的特殊情况是定制咨询中卖方事前不能处理目标参数、同类样本及双方共同生成机制，且完整数据达到完美信息收益。原文并非所有统计报告的模型。
(2) F3a随机/预先约定同类原始样本 vs F3b真实报表的指定坐标或粒度预览。原文按样本量t，v由t决定；卖方不能按已观察未披露结果选择样本。报表中的全国/省、行业、比率等可推导、相关或互补，披露集合及具体内容重要，同样数量不必同样信息效果。Prop1、Lemma1和Theorem1的标量状态/漂移不能直接代入。需要与多属性披露、信息设计、查询定价进一步归约，不是确认缺口。
(3) 原文已经考虑免费信息的直接使用价值、退出后使用、剩余价值、先验偏差、未知买方估计的部分机制。A2、A15一般现象和买方不报告不是新发现。与F4/F5联合评价区别：原文直接给可用于更新的样本，不是设计计算当前任务是否适用的输出。若选择性评价基于R与D_b、T_b，需研究评价输出及购买信号之间的关系。
(4) 双方收益函数、可报告的估计及不确定程度、共享样本机制为重要条件。买方先验/收益不可得时不能用BR报价；安全计算不能产生缺失的经济参数。保留任务识别和经济价值分层。原文同样不能证明统计差距就是改革利润。
(5) 已有理论可吸收：对任意有限R及其不额外提供状态信息的评价Z，V(R|I)=V(Z|I)+E_B[V(R|I,Z)|I]（同一信念、相容信息、给定任务）。免费评价平均消耗剩余价值，但条件实现可能提高，不能据此宣称创新。共同先验时免费信号价值消耗约束总可收费价值；卖方知道R后选择披露和报价，行动本身可能传递信息，不能直接套Prop4。固定规则、先报价、收费/抵扣、虚拟/历史样本、咨询、订阅均为必须检验的替代方案；本文没有证明这些在我们场景无效。
(6) M1/E1–E6、T1–T4可吸收一般信息价值/定价条件；T5需具体化，T6任务未形成不适用固定u，M2–M4/E7–E9未覆盖竞争/订阅。具体子问题分类：一般剩余价值分解可吸收；Gaussian样本免费策略在其适用条件内直接适用；预制R、主动选择统计指标、联合任务评价及未识别收益参数是MODEL_MISMATCH/待归约，不是研究缺口。

#### 7 下一轮与版本说明
- 研究问题Q1：哪些报告交易能在不要求买方提交真实先验和效用函数的条件下可信识别任务适用性？Q2：披露哪项统计指标会改变剩余任务和购买条件？已有信息设计能否归约？Q3：卖方可预先观察报表后选择预览时，披露行为及报价透露什么？可信承诺能否解决？Q4：买方不披露已有数据时联合评价输出的经济作用。
- 保留原V0.2（上一轮中途SR005分析），新增V0.3合并本文修订。S1–S6/E1–E9/T1–T6/M1–M4仍保留。未运行实验，未确认任何新缺口。
- SR005已取得32页全文，封面确认PACMMOD 3(6), Article356, Dec 2025, DOI 10.1145/3769821；经济定理2/4/6、Lemma3、Appendix D.5（纠正前期错误编号）。本轮只复核关键模型和定理/§8，不把SR005标作本次完整精读；下一篇按用户要求正式精读SR005，再SR003。

---
## 深入假设和多指标、多主体扩展
[原始记录](https://github.com/lupipibeauty/shapley-research-hub/blob/4e81a00e512aa63742481dfceeca2f8b5665c160/research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/reviews/SR002_R03_ASSUMPTION_EXTENSIONS_CN.md)

### R03 SR002 深入假设与多指标、多主体扩展
日期：2026-12-06。依据用户上传 ssrn-3611003.pdf（41页工作稿）§2.1–2.4（pp7–11）、§2.6 p12、Prop1/Lemma1–4/Theorem1、Appendix B.1 pp37–40、B.2 p41，以及上一轮SR002报告。不是作者原文的新结论，以下扩展为本轮推导或待审计候选。未运行数值实验、未独立复现全部证明；正式刊载版仍未核验。原SR002 PROOF_CHECKED / PARTIAL_COVERAGE 状态不变。

#### 1 原文参数及映射
theta未知标量，theta0买方初始估计，sigma0^2买方主观不确定性，mu_b卖方认为真实状态相对买方均值的偏移，sigma_b^2对该偏移的不确定性，sigma^2单样本噪声。卖方先验 N(theta0+mu_b,sigma0^2+sigma_b^2) 是主观模型，不是从真实交易数据证实的偏差。原文双方认可条件样本分布P_B(Z|theta)=P_S(Z|theta)，不要求共同先验；主体分析基本假定卖方先验正确。原文主模型知道买方效用及真实报告估计；附录B.1采用私人估计分布与固定报价需求，未全面解决策略沟通。
本场景区分真实经济参数theta向量、已实现报表R=Q(D_s)、买方基于内部/外部信息的认识m_B。卖方观察R不意味着知道theta或m_B。若任务只是获得报表统计值，可将R本身作为目标；若任务是推断真实经济状态，R只是有限、有误差的观测。不要混同报告数值、真实总体、买方自身经营值和买方对外部总体的估计。

#### 2 多元概率分支及严格对照
候选：theta~N_d(m_B,Sigma_B)，卖方可采用N_d(m_B+mu_b,Sigma_B+Sigma_b)但协方差相加需独立偏差等条件，亦可分别定义两方先验/信息集，禁止默认卖方知道买方参数。Sigma_B对角线为各参数主观方差，非对角线为相关结构。示意X,Y均单位方差，关心L=X-Y，则Var(L)=2-2rho；联合正态下精确观察X后Var(L|X)=1-rho^2，减少量(1-rho)^2。rho=0.9时初始0.2、剩余0.19、减少0.01；rho=-0.9时初始3.8、剩余0.19、减少3.61。此为成熟条件方差公式的解释性数学例，不是现实校准/创新。
本轮推导的排除基线：固定W半正定、a无额外限制且目标是二次估计损失u=-(a-theta)'W(a-theta)。后验均值为最优估计之一，完美信息价值BR=tr(W Sigma_B)。对固定线性高斯观测Z=H theta+eps，eps独立于theta（条件于此前历史）、协方差Omega，S=H Sigma_B H'+Omega可逆，Sigma_new=Sigma_B-Sigma_B H' S^{-1}H Sigma_B，差为半正定，故BR_new<=BR。若观测依已公开历史选择且不额外传递隐藏信息，同理逐步成立。卖方即使有不同均值判断，也不能仅靠均值变化提高这种剩余BR。在原文可观察买方估值、完美信息可一次交付、无额外成本、最终全额提取、免费阶段等条件内，立即出售仍为最优免费样本基线。不能扩展为任意有限报表、内生选择披露、约束行动、非二次效用或多买方定价结论。条件方差缩小不等于一般已实现货币价值缩小；非线性/离散行动下剩余价值还依赖后验均值等。此为原文标量估计例的标准多元延伸，不宣称新定理。
一般决策价值保持V0.3有限信息公式；若无可信概率/收益，保持任务识别层。矩阵模型为可选分支。

#### 3 三种不同关系与新假设审计
G1统计相关性：参数或估计误差的概率相关。G2确定性统计推导：同口径、无重叠、完备分类下SUM等约束，买方已知部分可精确推导其余；AVG、比率、去重、分位数不默认可加；线性精确情形可用行空间/秩或可行集合识别。G3任务互补/替代：即使统计独立，也可因联合决策门槛而共同必要。三种关系不能用一个协方差矩阵替代。
假设压力点：A1共同似然不一定成立，买方或不认可统计覆盖/口径/代表性；区分对状态的分歧、对证据生成的分歧、任务适用性。候选观测R=H theta+delta+eps，其中delta统计系统偏差，与mu_b买方判断偏移不同。若无独立基准/约束，theta与delta可能不可分别识别，增加同类数据不消除偏差。A2预制报表卖方可先观察R再选择披露；区分事前固定、随机、任务定制、内容依赖披露；披露选择、拒绝和报价本身可能传递信息。A3完整报告只是有限信号；A4买方不公开任务、先验、收益函数或联合效果未知；区分可评价任务结果与可货币化决策收益。A5离散指标组合和共享记录：不能直接套用按样本量t的单标量后验过程。每一项是适用性检验而非确认缺口。

#### 4 市场扩展
原文主模型M1，一卖一买；历史客户估计偏差及附录B.1随机买方类型/需求D_t(p)涉及跨客户异质性，但不建模多个客户同时选择、公开披露被多客户共同使用、买方间竞争或多个卖方。不能绝对说原文完全未考虑异质买方。
M2一卖多买：共同R、买方D_i/T_i/先验不同，公开Z可同时影响所有买方的剩余价值，个性化Z需任务与隐私条件。无外部性/共享成本/联合约束且独立交易规则时，可分解为单买方问题；同一价格p时总收入p*sum_i Pr(w_i(Z)>=p)，求和本身不需要购买决策独立，但需要各需求概率或经验估计；若共同Z或统一价格是共同选择、存在跨买方传播或下游竞争，不能逐买方独立优化。比较公开/定制预览、异质任务、多次销售、独家与非独家。共同报告与客户内部信息推导出不同有效剩余价值，不把所有异质性当新发现。
M3多卖一买：区别上游多源共同生产与多个独立下游报告卖方。买方可购买组合R_A,R_B，先取得Z_A可能改变对R_B的剩余价值V(R_B|I,Z_A)，符号不能一般断言。若两份报告完全替代，披露A可能降低B需求；若互补，A信息可能提高B的边际作用。需要规定同时/顺序评价与报价、可观察竞争者披露、信息重叠及任务关系；与既有信息互补替代/竞争模型比较。
M4多卖多买：至少拆分卖方争夺客户、买方之间经营竞争及跨买方传播三个机制。若买方收益依赖其他买方行动，写u_i(a_i,a_-i,theta)，不能只用孤立BR；需要明确均衡概念，信息非独家及排他条件。不要先堆全部机制，也不把多主体数量当贡献。

#### 5 本轮新增直接竞争文献（仅核验公开记录/摘要）
SR072 Klajdi Hoxha, Selling Correlated Information Products, 2024 arXiv:2405.11142 https://arxiv.org/abs/2405.11142 。相关状态、异质客户跨状态信息产品的购买与价格；需精读其机制与报表结构的对应。
SR073 Yi Xiang & Miklos Sarvary, Buying and Selling Information under Competition, Quantitative Marketing and Economics 11(3),321–351,2013, DOI 10.1007/s11129-013-9135-1 https://doi.org/10.1007/s11129-013-9135-1 。两卖方两竞争客户、信息质量及互补性，强竞争基线。
SR074 Laura Abrardi, Carlo Cambini, Flavio Pino, Data Brokers Competition, Synergic Datasets, and Endogenous Information Value, SSRN 4901441（2024稿，2025更新记录；正式发表状态未核）https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4901441 。多数据经纪商竞争、协同数据及内生价值、买方组合采购；需全文核对。
已有SR014 Selling Supplemental Information（买方私人信号及任意相关补充信号）；SR016 Disclosure and Pricing of Attributes（多属性披露）；AER 2018 The Design and Price of Information；Marketing Science 1997 Marketing Information；JET 2024 Selling Information in Competitive Environments；SR006 Selling Data to Marketers；SR005可靠效用信号。均不能仅凭摘要判断覆盖。下一篇仍SR005用户上传全文，重点对比联合评价、信息保密与输出价值；之后SR014、SR016、SR072、SR073、SR074等按问题推进，不强行一次研究全市场。


---
## 模型适用性及文献谱系
[原始记录](https://github.com/lupipibeauty/shapley-research-hub/blob/4e81a00e512aa63742481dfceeca2f8b5665c160/research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/reviews/SR002_R04_MODEL_VALIDITY_AND_LITERATURE_LINEAGE_CN.md)

### R04 SR002的多元模型适用性与文献谱系（2026-12-06）
#### 1 模型适用性
原文 Providing Data Samples for Free，Drakopoulos & Makhdoumi，Management Science 69(6),3536–3560，2023，online 2022-11-04，DOI 10.1287/mnsc.2022.4534。核验出版商和Duke记录：https://pubsonline.informs.org/doi/abs/10.1287/mnsc.2022.4534 ; https://scholars.duke.edu/publication/1649491 。重新读取用户上传41页SSRN稿pp7–10；该稿2021-08-30修订，正式版未逐式核对。原文是未知标量的主观先验及条件样本生成正态，不是所有报表坐标共同正态。原文完整信号揭示状态、卖方不能提前独立处理目标数据，两项强条件保留为比较条件。
V0.4的多元线性高斯+二次损失是对照而非主模型；不能因为扩充维度就声称解决交易。需要区分真实经济状态theta、报表R=Q(D_s)、买方自有数据、对外部经济状态的主观认识。多个统计结果不等同于多个自由参数。全秩多元高斯通常不满足确定性线性关系、计数非负整数、比率范围、分位数顺序等；可对适当基础变量采用约束/变换/奇异高斯，但非线性生成结果一般不再是联合高斯。报告中的总体横截面方差、估计方差、买方主观先验方差、卖方对买方认知偏差的方差不可互代。历史同类交易可提供估计依据，但不能凭数据库自动得到买方主观参数。
解析反例（不是实证）：X取±10各0.5；Y取-5概率0.8、20概率0.2。二者均值0、方差100；行动为投资或放弃（放弃收益0），投资收益为X或Y且完全信息事前揭示实现值，则完美信息价值5与4。说明一般分布下均值方差不足以确定非线性/离散决策价值。若有限报告仅为有噪声信号，上述完美信息值仅作上界。二次估计损失固定W、无行动限制时，V0.4的tr(W Sigma)仍为严格基线；W需有任务依据，不可解释为普遍经济价值。概率与收益不可识别、私人任务、统计口径和评价策略不是增加分布维度能够解决的。
模型顺序：先真实经济对象与采样覆盖、R=Q(D_s)及可行约束；再定义买方已有信息、任务及必要时的统计信念；再评价/披露规则、可见性和使用限制；最后采购和经济收益。线性高斯、层次统计模型、部分识别分别是候选工具，并非必须同时使用。V0.5仅明确适用边界及使用限制分支，不冻结新效用函数。

#### 2 SR013的直接原文对照
Signaling in Data Markets via Free Samples，Ananthakrishnan, Fallah, Jordan，2026工作论文，https://arxiv.org/html/2602.16919v1 。此次核对§1.1直接引用SR002并区分hold-up和质量信号；§2 pp HTML（Timing and information、Estimation、Utility functions）；§6 Conclusion。未完成证明审计。原文多个卖方、陆续到达买方、同一未知标量、卖方私人高低方差质量及边际成本，事先选免费样本数量，样本方差用于更新质量；后续采购机制在其条件下得单供应商。关键假设：免费样本仅用于评价/信念更新，不保留作最终估计输入，作者依据evaluation-only许可和受控环境。不能将该限制视为普遍市场事实；也不能认定所有统计报告评价都不可能限制使用。需要区分限制原始数据保留、限制输入最终估计和买方已经获知决策事实。若输出仅为质量信号，仍可能成立；若输出恰好是买方任务充分信息，技术限制未必能消除认知作用。合法免费试用不等于违反许可。
§6作者明确未来方向：异质均值/偏差，免费和付费样本不再同一iid机制，非高斯；正态主要用于样本方差似然和似然比界。放松条件仍需核对定理证明，不把作者未来方向直接宣布研究缺口。优先下一轮精读§3单来源推导、§4竞争均衡、§6限制，比较加入直接任务价值后是否可重新定义收益/归约，检查实际交易证据。SR005原文仍待完整精读，随后补读。

#### 3 文献谱系（区分引用关系与主题相关）
前向明确引用：SR001 Data Evaluation: Mechanisms and Implications (MS 2026，出版商参考文献确认) https://doi.org/10.1287/mnsc.2025.01256；SR013 §1.1明确引用；SR011 DSS 2026 的参考文献索引确认 https://ouci.dntb.gov.ua/en/works/4EGaOMe0/ ；On Three-Layer Data Markets（CitEc引用索引 https://ideas.repec.org/a/inm/ormnsc/v69y2023i6p3536-3560.html ，待阅读全文定位引用用途）；Stimulating data marketplace adoption in manufacturing（作者公开稿参考文献确认，邻近采用问题）。引用关系不等于理论继承。
高度相关但本轮未确认直接引用：SR015 Information Selling under Prior Disagreement（2026稿），https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6945218，研究先验分歧、有限承诺、序贯出售；SR006 Selling Data to Marketers (MS 2025)；SR003 Bargaining over Data (ISR 2020)；SR005 Reliable and Private Utility Signaling；SR014 Selling Supplemental Information；SR016 Disclosure and Pricing of Attributes；SR072 Selling Correlated Information Products；SR074 Data Brokers Competition, Synergic Datasets, and Endogenous Information Value，已确认2025年正式发表于International Journal of Industrial Organization 103,103146，DOI 10.1016/j.ijindorg.2025.103146，不再作为工作论文重复编号。SR075 Xing & Wang, Pricing and sample set strategies of data providers under quality information asymmetry (JORS 2024,75(2),278–296)，一卖多买、私人质量、价格及样本数量信号。SR077 Strategic Release of Information in Platforms: Entry, Competition, and Welfare (OR 2023) 是RePEc相关条目；SR078 Competition in Persuasion (REStud 2017) 为SR013引用的经典竞争基线；SR079 The Privacy Paradox and Optimal Bias–Variance Trade-offs in Data Acquisition (MOR 2024) 为SR013引用的估计与采购基线；SR080 Too Much Data (AEJ Micro 2022) 同作者相邻研究，讨论上游隐私外部性，不等于下游报告披露。SR081制造业数据市场采用；SR082物流数据供应商订阅竞争（2026，公开参考文献片段含SR002，尚未核验全文）。均仅检索/部分原文，不以摘要判定适用性。
优先分组：A（SR013/SR015/SR001/SR075）直接免费样本和先验/质量；B（SR005/SR003/SR006/SR014/SR072/SR016）评价、任务、私有信息与多属性；C（SR074/SR073/SR018/SR056/SR078）竞争/组合；D（SR011/SR007/SR076/SR079/SR077）产品销售模式、平台、偏差质量。按问题交叉对比，不重复全文精读已完成部分。
本轮检索式：精确标题+作者+cited by；RePEc前向及参考文献；SR013相关研究及展望；free samples/data quality/signaling/prior disagreement/sample set pricing/data brokers。日期2026-12-06。引用网络不完整，未作WoS/Scopus全覆盖；没有获得全部全文或证明。未运行数值实验，解析反例只说明假设边界，未确认新理论缺口。
