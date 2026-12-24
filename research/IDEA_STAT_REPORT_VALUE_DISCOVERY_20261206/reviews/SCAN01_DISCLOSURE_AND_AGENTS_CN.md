# 专题速读 01　报告还没生产，平台该先告诉贡献者什么？

2026-12-25　多源统计数据产品共同生产中的事前价值评价与信息披露

**读法**　想理解经济理论先读 1、2、6。想比较大模型的角色先读 16、17、18。想判断仿真结论是否可靠先读 15、21、22。数字仅为本页顺序，保留原队列编号。

**证据范围**　从经济队列 123 条和方法队列 23 条中按题名与研究问题筛选，补查信息设计、筹款、共同估计、注意力与智能体行为。选 25 个研究入口。6、21、22 复用原文重点研读记录，16 复用市场设计与源码记录，18 核查原文第 3–5 页。其余以摘要、作者或出版页面定位为主。含预印本，未逐篇审定版本或复现，不构成系统综述和原创性认定。未增加精读准入。最后一列是本项目判断。

## 同一笔交表决策

平台先定普通售价、贡献者价和现金。C 看到预计笔数，可能再看到地区构成，然后决定交不交编号表。平台用实际交来的数据生产，购前再说明覆盖。C 不交也能买。看 [R57 §3](../experiments/R57/README.md)。

**关键量**　对每种可能的覆盖，先分别算交表和不交表时买报告能留下多少净收益，不划算就不买。两者相减，再按当时消息求平均，最后加现金、减成本。若用一点数学，交表的预期净增益为

$$r_K-c+E\big[(W^1-q)_+-(W^0-p)_+\mid m\big].$$

其中正部表示可以放弃购买。不能先把未来的价值全部平均再决定买不买，因为购买时会知道更多。若两种情况下企业都会买，两边的使用价值同幅提高时，交表增益不变。若某一边跨过购买门槛，必须重新计算。

**已有理论能解释什么**　R57 在线性参与区间内，固定同一总量档的现金与价格。记 g 为上式中两项购买净收益之差，h 为平台因交表多收的销售款。对于一个粗消息内的子状态，完全细分相对维持粗消息带来的条件期望利润差为 Cov(g,h)/2，沿用独立均匀成本 U[0,2]。差值直接由平均乘积减乘积的平均得到。若细消息仍有残余不确定性，要用细消息下 g、h 的条件均值求协方差。这是项目既有推导的整理，与第 1 篇的收益错位逻辑相通。越过参与边界、允许重新选价或按状态给付时不能照搬。

**仍需对照**　同样多的新增记录，若多个地区共同依赖一个来源，或者有备用关联路径，企业和平台的收益排序可能怎样变化？能根据哪些字段实际支付奖励？允许优化价格和可核验奖励后，提前披露地区构成是否仍影响平台利润？先检查第 1、6、7、8 篇，不以场景名称作为创新依据。


## 生产前披露

| 文献与研究入口 | 研究做法及发现 | 对本项目的判断 |
|---|---|---|
| 1. [Rayo & Segal · Optimal Information Disclosure](https://www.journals.uchicago.edu/doi/10.1086/657922) | 发送者关心利润，接收者关心相关性，接收者依据消息决定是否接受。两者排序错位时可以合并披露。 | R57 最强基准。仅证明粗略披露有利，不足以区分已有理论。 |
| 2. [Strategic Information Revelation in Fundraising](https://www.sciencedirect.com/science/article/abs/pii/S0047272701001062) | 组织者先看到潜在贡献人数，再决定是否公布。项目的凸性条件会改变公布策略。 | 人数不是已承诺名单。比较总笔数能否代表有效覆盖。 |
| 3. [SR077 · Strategic Release of Information in Platforms](https://www.gsb.stanford.edu/faculty-research/publications/strategic-release-information-platforms-entry-competition-welfare) | 平台向供方披露需求，改变进入与报价。平台获利时消费者可能因选项减少或涨价受损。 | 供方进入已有研究，需说明交表怎样改变其他买方获得的同一份报告。 |
| 4. [SR086 · Information Provision in Two-Sided Platforms](https://www.gsb.stanford.edu/faculty-research/publications/information-provision-two-sided-platforms-optimizing-supply) | 研究通过信息影响不同质量供应商的进入、退出和定价。 | 区别独立商品竞争与共同产品形成。不能只凭披露影响供给主张创新。 |
| 5. [Crowdfunding With Strategic Online Information Disclosure](https://ieeexplore.ieee.org/abstract/document/11519626) | 随出资人到达联合选择何时更新进度、如何定价。逐笔实时公布未必最优。 | 若没有陆续到达和等待选择，保留为动态扩展。 |

## 数据贡献、估值与报酬

| 文献与研究入口 | 研究做法及发现 | 对本项目的判断 |
|---|---|---|
| 6. [SR116 · Machine Data: Market and Analytics](https://doi.org/10.1287/mnsc.2023.00674) | 先签合同再供数并获得分析服务。正文区分同一来源增加数量与跨来源生产互补。 | 对照贡献与服务获取如何绑定。R57 允许不交表仍购买。 |
| 7. [SR084 · Incentivizing Data Collaboration](https://openreview.net/pdf?id=EL4wXQVBHe#page=1) | 私人数据质量影响估计器分配与支付。作者推导个性化准入门槛和定价。 | 若禁止低贡献者获取产品就能实施，检查自由购买时还剩什么激励。 |
| 8. [SR085 · Collaborative Mean Estimation Among Heterogeneous Strategic Agents](https://proceedings.mlr.press/v267/clinton25a.html) | 不同主体在不同维度采样成本不同。交换样本节省采集成本，同时防范不采集和伪造。 | 对照数据取得成本与估计误差。已有数据交表不必然等于新增采样。 |
| 9. [SR001 · Data Evaluation: Mechanisms and Implications](https://doi.org/10.1287/mnsc.2025.01256) | 交易双方在产品市场竞争。评价帮助判断数据用途，免费样本是可研究的评价工具。 | 已有数据能给样本。尚未形成的报告只能基于当期可见材料估计。 |
| 10. [SR029 · Competitive Disclosure of Information to a Rationally Inattentive Agent](https://www.sciencedirect.com/science/article/abs/pii/S016726812500527X) | 两家企业披露质量，消费者处理信息有成本。竞争会改变披露与选择质量的关系。 | 仅当处理信息需要取舍时使用。企业缺少未提交记录，不能靠注意力补齐。 |

## 如何解释企业的选择

| 文献与研究入口 | 研究做法及发现 | 对本项目的判断 |
|---|---|---|
| 11. [A Cognitive Hierarchy Model of Games](https://authors.library.caltech.edu/records/m1hza-6py91) | 参与者按认知层次预测较低层对手的混合策略。 | 对手仍在决策且反应影响自身收益才值得考虑。需交代基础行为。 |
| 12. [Quantal Response Equilibria for Normal Form Games](https://www.sciencedirect.com/science/article/pii/S0899825685710238) | 以概率回应预期收益，双方的概率判断要和均衡行为一致。 | 不能把私人交表成本造成的参与率变化直接当作决策失误。 |
| 13. [Implications of Rational Inattention](https://www.sciencedirect.com/science/article/abs/pii/S0304393203000291?via%3Di=) | 研究信息处理容量有限时主体如何调整对信息的使用。 | 有资料但理解昂贵时有用。必须说明稀缺的资源是什么。 |
| 14. [The Role of Heterogeneity and the Dynamics of Voluntary Contributions to Public Goods](https://jasss.soc.surrey.ac.uk/21/1/3.html) | 实验和主体仿真比较不同偏好群体的长期贡献。 | 若研究者预设了搭便车类型，不能将全部结果归因于披露政策。 |
| 15. [Playing Repeated Games with Large Language Models](https://www.nature.com/articles/s41562-025-02172-y) | 让模型与不同对手进行重复博弈。模型在协调类游戏中的表现弱于部分自利博弈。 | 若只发生一次征集，不应把多轮反馈带来的合作移植过来。 |

## 大模型在交易中做什么

| 文献与研究入口 | 研究做法及发现 | 对本项目的判断 |
|---|---|---|
| 16. [LLM003 · Redesigning Information Markets in the Era of Language Models](https://arxiv.org/abs/2403.14443) | 受托智能体可以检验已有文本并按预算购买。链接为早期稿，正式版见下方。 | 限制买方看到未购内容靠交易权限。尚未生产的报告没有成品可供查阅。 |
| 17. [LaMP-Val · Large Language Models Empower Personalized Valuation in Auction](https://aclanthology.org/2025.findings-emnlp.31/) | 根据个人偏好进行估值，再分别评价估值精度和竞价意向。 | 估准购买意愿还缺一步。要比较交表和不交表时的购买净收益。 |
| 18. [LLM012 · InfoBid](https://arxiv.org/pdf/2503.22726) | 二价拍卖中改变竞标者能看到的价值信息与人数信息。作者在模拟中分别观察收入与福利。 | 学习如何隔离披露变量。竞标者的行动并不共同生产拍品。 |
| 19. [Steering Emergent Behavior in Multi-Agent LLM Systems via Information Networks](https://arxiv.org/abs/2611.11714) | 固定互动关系，改变谁能观察谁的历史行动。福利方向依赖私人动机与集体目标是否一致。 | 历史行动与未来承诺不同。只在相应模型群体中观察到，不能推广为一般定理。 |
| 20. [LLM009 · When Better AI Negotiators Make Worse Markets](https://arxiv.org/abs/2612.11839) | 理论研究委托人向代理报告私人信息。代理目标中的社会关切会削弱如实报告的激励。 | 只有企业能选择告诉代理什么、且代理有行动权时才引入这层问题。 |

## 算法与证据

| 文献与研究入口 | 研究做法及发现 | 对本项目的判断 |
|---|---|---|
| 21. [XD01 · Datamart-Agent](https://aclanthology.org/2026.findings-acl.1628/) | 用角色信息、相似历史检索和机制反思模拟数据市场。表2移除检索比单独移除树记忆带来的平均收益差增幅大。 | 检验是否复现理论结果。不能借此证明像真实企业，或已找到均衡。 |
| 22. [LLM022 · LLM Strategic Reasoning](https://proceedings.neurips.cc/paper_files/paper/2025/file/54b13427fc2c9180f85c3d76cdcf076e-Paper-Conference.pdf) | 从选择频率推断认知深度和选择精度。若精度为零，各层都均匀随机，深度不能识别。后一句是本项目复核。 | 多个层次会交出相同行动，只观察交表率不足以识别。 |
| 23. [K-Level Reasoning](https://aclanthology.org/2025.naacl-long.370/) | 主动引导智能体预测其他人的高阶信念。 | 训练或引导后的表现与自由决策的层次分开报告。 |
| 24. [Strat-Reasoner](https://proceedings.mlr.press/v306/he26u.html) | 用强化学习改进大模型在多方博弈中预判其他主体的能力。 | 只有对手预测是主要错误来源，才值得比较训练改进与普通提示。 |
| 25. [ReAct](https://arxiv.org/abs/2210.03629) | 语言模型决定下一步操作，工具返回证据后再执行后续行动。 | 若只需查已知字段和求和，直接用程序。若是文字条款决定该查什么，可考察模型的增量。 |

## 三种方法如何选择

- **只剩 C 决策**。给定其他来源时，先用信息设计与最优购买。参与率有波动可能来自私人整理成本不同。前景理论、CH、QRE 均非默认假设。
- **A 与 C 同时决策**。在 [R54-4](../experiments/R54_4_PARTICIPATION/README.md) 中，固定现金统一价下 A 的激励对 C 不变。共同优惠有时使两者反应方向相反，但原完全信息环境中的特定循环报价可被更有利报价取代。只有双向反应在相关合同内仍重要时，才优先读 11、12、22。
- **企业要理解自然语言**。先问标准化字段能否表达任务。若能，程序计算。若条件散落在多份授权材料中，可让模型识别条件并指出来源，再用程序计算。与结构化表单或人工编码比较。若信息本来不可见，模型也不能知道。

## 三篇容易混用的论文

[Info Bazaar 正式论文](https://openreview.net/forum?id=Zq9Dfj4nBo) 与 [模拟器](https://github.com/tn-learn/info-bazaar/blob/main/bazaar/simulator.py) 用来学权限。InfoBid 每组 10 名竞标者、100 个独立轮次，无跨轮学习，适合看披露制度比较。第 15 篇才适合看历史与对手策略。若只是把同一局抽样 100 次，不能声称企业已经积累了 100 次交易经验。

[SR116 笔记](SR116_CN.md) · [XD01 笔记](XD01_CN.md) · [LLM022 笔记](LLM022_CN.md)

本轮没有改动基础模型，没有运行市场仿真。后续检索优先比较可核验支付依据和提前披露依据的差异，以及现有协作估计机制对未贡献者的访问约束。
