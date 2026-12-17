# 竞争理论审查与原文定位

平台可以多付现金，也可以提前说明报告能否扣重，或在付款后给企业一张入表说明。要判断这里是否有研究空间，需要先问三件事。给定一个报告，普通决策理论能否算清需求？只要换个价格，企业是否就愿意交数据？已有的信息设计模型能否直接求出平台应当说多少？

[逐文献矩阵](competition.tsv)列出 21 项证据，包含版本、定位、条件、推导、移植步骤和失效位置。[全目录题录](../../LITERATURE_QUEUE.tsv)保留旧轮证据等级。以下按候选命题而非按年份解释竞争关系。原文编号按对应稿本，部分旧稿与刊本题名或编号不同。

## 1. A 的需求与信息损失

- [SR004，作者稿](https://arxiv.org/pdf/2412.18140) 定义 1、3、4、5 与定理 1 把数据生成过程、给定情境的决策和实现价值拆开。给定他人策略和提交选择，取 $\beta=\theta$，买方先验为给定 I 后的分布，生成过程为 Q 诱导的条件分布。实现价值可用购买后最优行动与原行动在同一后验下的收益差，取期望正好得到 W。完美定制和有限定制的定理 3–5 另有方向、类型空间与定价目标，未据此推出共同生产的最优报价。
- [SR105，Blackwell 原文](https://digicoll.lib.berkeley.edu/record/112749/files/math_s2_article-08.pdf) pp.96–99，尤其定理 6 前后的随机变换与后验均值保持。R45 的直接模拟已经足够，A2 更只需塔式法则。1953 年 [SR087](https://doi.org/10.1214/aoms/1177729032) 的页面只返回框架，未引用其未核验的定理编号。
- [SR102，Börgers 等稿本](https://www.economics.utoronto.ca/files/19295?inline=1) 命题 1 对比两个随机试验。一个等概率给任一单信号，另一个等概率全给或全不给。把两者期望收益相减，得到交叉差的一半，方向取决于相减顺序。由此对所有任务比较才对应信息序。R42 的补键只改变能进入报告的业务集合，不能由 SQL 的增量直接推出任意任务的信息互补性。
- [SR084 长稿](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5297868) 已由项目取得。复核长稿 pp.9–18、附录 A.1 等相关部分。其访问分配乘以精度价值，最低类型租与包络积分给出期望付款界。换成开放购买，退出者仍能用自己的信号和原价报告。即使准确度随本地精度上升，增量支付意愿也可下降。此时要重做类型单调性，不能直接套用原文的正虚拟价值分配。第 4.4 节努力扩展的定理 3 附有均匀族、充分大上端点和小相关参数条件。仅有双重身份或努力影响质量都不足以构成差异。参见[历史核验](../../reviews/ALAEI_DATA_COLLABORATION_CN.md)。

**归约判断。** 固定产品估值、同质精度排序、扣重信息损失单独列为可解释。A3 保留为容易验证的设计约束，不能把全方差公式或信号压缩当成主贡献。

## 2. B 的奖励、参与与信息限制

[SR085 正式题录](https://proceedings.mlr.press/v267/clinton25a.html)及[作者稿](https://arxiv.org/pdf/2407.15881) §2–5。式 7 先求受独立选择约束的分工。式 8 要求逐维与独立最优比较。算法 1 调整采集数，算法 2 利用与其他样本的均值差选择返还噪声。定理 1 处理推荐策略的纳什激励和效率，定理 4 的下界允许策略性提交且没有现金。把独立工作改成不交数据也能按原价购买，再去掉新采集动作，原机制的偏离与损失函数都变了。可保留先算外部选项再看偏离的证明顺序。

[SR089 正式题录](https://proceedings.mlr.press/v300/chen26c.html)及[预印本](https://arxiv.org/pdf/2502.16052)。对照已上传 v4 pp.7–9。定理 3.2 在诚实报告纳什下给出福利上界，定理 4.1 的方案使次低成本者承担一条，剩余由最低成本者采集，额外福利损失为两者单位成本差。给定 100 条且成本为 1、3，示意为 99 与 1，成本 102。此前 80 与 20 只用于解释经济动机。若把重复副本当独立验证，会改变均值差平方的期望。若要保留平台利润，也不能直接把预算平衡的返还转移解释为平台收入。参见[原验证审查](../../reviews/VERIFICATION_VALUE_PRIOR_ART_20261218_CN.md)。本轮不新增验证者角色。

[SR088 原文](https://extranet.parisschoolofeconomics.eu/docs/guesnerie-roger/milgromroberts90.pdf)定理 5、6。R38 二元行动下，$D=s-c+[W-p+d]_+-[W-p]_+$ 随他人提供的精度不减，极小和极大最优反应从全不参加、全参加出发有限步稳定。若让 $W^0,W^1$ 分开，需检验两项正部的增量差。例取 $p=1,d=0$，他人加入前 $(W^0,W^1)=(1,1)$，加入后 $(3,2)$。加入后两种报告都更有价值，但参与差下降 1。这个反例只否定从两个 W 分别单调推出战略互补。

**B2 的强归约。** [SR106，Doval 与 Skreta](https://business.columbia.edu/sites/default/files-efs/pubfiles/27372/constrained-information-design.pdf) §3 定理 3.1 将约束信息设计写成扩充变量上的凹化。令 $\nu$ 为买前关于 z 的后验，$w=\nu\cdot K$，取 $g(\nu)=(w-p)_+$、$f(\nu)=w1\{w\ge p\}$。完全付费说明下平台问题为最大化 $E f$，满足 $E g\ge B_0-h$ 和 $E\nu=\pi$。这正是受约束的信息设计，B2 又利用单一价格做了排序。现金上限本身降级。[SR103](https://economics.mit.edu/sites/default/files/publications/paper_76_limits.pdf)定理 1 的市场分割让卖方看分组后定价，消费者已知估值。本轮固定价格让买方学习自身价值，卖方无逐组重新定价，因而不能直接套其剩余三角形。

**B3 的强归约。** [SR104，特征图原文](https://web.mit.edu/medard/www/itmanet/papers/asilomar.pdf) §II 给出正概率侧信息相同而目标函数不同就连边的判据。取编码输入为 J，侧信息为企业自有向量和 Y，目标为后验最优行动。无损说明就是不同颜色区分冲突端点。B3 的随机二值说明允许非零损失，给定参与容忍度后又可归约为最大多割。该文是追溯定义用的技术来源，没有将会议级别作为经济理论证据。

[SR058，Bergemann、Bonatti 与 Smolin](https://alexsmolin.com/files/the-design-and-price-of-information-working-paper.pdf) 2017 稿命题 1、2 给出另一项压力测试。若能按类型单独提供实验，合并引发同一行动的消息能保留目标类型价值，且降低偏离者的价值。统一规则下，某一对位置能否合并取决于企业的自有向量。允许按值发标签，B3 立即被两种确定标签解决。因此限制必须来自可说明的生产或发布条件。仅仅假定标签少，没有独立的经济解释。

## 3. C 的信号与参与

**早评本身。** [SR101 原文](https://web.stanford.edu/~gentzkow/research/BayesianPersuasion.pdf)命题 1、推论 2。设信号产生后验 x 的概率为 $\lambda_x$。H 下发送概率 $\lambda_x x/\mu$，L 下为 $\lambda_x(1-x)/(1-\mu)$，后验均值等于先验即保证可行。把给定后验的最优反应和利润代入即可凹化。只要是一个接收者和承诺信号，即使 C1 的 W 非线性也仍能做。早评的最优部分披露降级。

**供应者进入。** [SR077 作者原稿](https://web.stanford.edu/~kostasb/papers/strategic_release.pdf)图 1、§3.2 式 11、命题 3、§4 定理 1。平台提供需求消息，两个潜在卖方比较机会成本与单卖方或双卖方利润。最差垄断利润与最好双卖方利润之间存在间隔。失效率递增与第二组分布限制使后验对应的进入区间和平台偏好的均衡可比较，随后对平台利润取凹包。对应本轮 $E[D_Z\mid S]$ 的符号和分段利润。若多企业的具体组合决定报告类型，人数相同并不保证相同利润，原进入人数分类需要改为集合。凹化思路仍可在给定均衡选择后使用。

**延迟信息。** [SR086 作者稿](https://stanford.edu/~kostasb/papers/optimizing_for_supply.pdf)题名用 Service Platforms，[正式 MS 题名](https://doi.org/10.1287/mnsc.2023.4894)用 Two-Sided Platforms。§4 的稳态涉及服务者流入、佣金、标签、匹配率和继续服务价值。§5 和附录 A.2 给出两组充分条件。外部选择弱且全披露下已覆盖需求，命题 2–3 的正延迟改变 H 与 U 成交构成。全披露下市场只覆盖部分需求时，命题 4–5 的延迟还可扩大总交易。C1 的 Z 是付费标签可靠性，早评接收者正是决定是否提供原料的人。没有服务者留存状态，删除稳态条件后不能继续使用原延迟最优性证明。共同的分解是把谁参加、谁付款分开。

**私人类型。** [SR107 原文](https://www.zapechelnyuk.com/KMZL-Econometrica-2017.pdf)定理 1 与扩展。独立私有成本、二元选择、收益差线性时，接收者效用是关于成本阈值的凸函数，位于无信息与完全信息上界之间。由右导数恢复后验均值分布。若 C 仅有成本私有且事后会确认 H/L，可把参与收益写成线性阈值形式。若类型是需要区分哪些位置，固定一个标签规则改变不同类型的排序，就不能默认为一维成本。若没有后期确认，先算混合后的 W，不能把后验均值直接当作线性收益。

**免费样本与认证。** 对照上传原稿与[SR001](../../reviews/SR001_CN.md)、[SR002](../../reviews/SR002_CN.md)、[SR005](../../reviews/SR005_CN.md)。前两篇分别要保留卖方模仿和买方退出行动中的差异。第三篇[网页原文](https://arxiv.org/html/2511.07975v1) §4.2.3 和附录 D.5 对应固定价。网页转换编号与归档 PDF 有差异，以节号为准。[SR008 旧稿](https://eea-congress-files.s3.eu-west-3.amazonaws.com/2025-06/Informative-Certification.pdf?VersionId=VZ.okz1qtOzGeZmzqTMVGJDPn5H0stRR) 的定理 1、引理 2–3 与命题 1 区分卖方已有信念和认证者检验到的新硬信息。不能把平台持有的匹配日志等同企业私人任务。版本对照见[正式入口](https://doi.org/10.1093/restud/rdag083)。

[SR009 正式入口](https://doi.org/10.1016/j.jet.2026.106267)、[作者页](https://sites.google.com/view/peterachim/home)与[SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5560150)只取得摘要和引言线索。尝试了期刊、York、作者页、SSRN 下载与已存资料。未取得可逐式核对的全文。其内生质量与买方付费验证可能影响扩展，不作已覆盖或创新判断。

## 4. 本轮证据边界

检索采用题名和作者回查，并用 constrained information design、persuasion of a privately informed receiver、limits of price discrimination、conditional graph entropy、information disclosure supplier entry 等交叉检索。SR001、002、084、089 可读取已上传原稿。PMLR 正式入口可核对，部分 PDF 链接不可用时回到作者稿。表中 PARTIAL_TEXT_CHECKED 只代表这轮核过所列部分。没有把旧证明标签升级为新一轮逐页复现。补入经典与直接竞争研究，未引入普通期刊作为新的核心标杆。后续最可能推翻 B3 定位的是带有侧信息的有损编码、受限信息销售和有参与约束的机制设计。

## 5. 题录和原文入口

|文献|研究对象|本轮定位|
|---|---|---|
|[SR001](https://doi.org/10.1287/mnsc.2025.01256)|C 报价与质量信号|Zheng 上传34页稿 pp15–18 Lemma1 Prop1–2，pp20–21 Prop3–4，pp25–26 Prop7–8|
|[SR002](https://doi.org/10.1287/mnsc.2022.4534)|C 免费信息|上传 SSRN 3611003 pp13–19 Prop1 Lemma1–4 Thm1 Prop2|
|[SR004](https://proceedings.mlr.press/v267/ai25c.html)|A 生产前价值|arXiv 2412.18140 Def1,3–5 Thm1,3–5|
|[SR005](https://arxiv.org/html/2511.07975v1)|C 固定报价信号|arXiv 2511.07975v1 §4.2.3 D.5，HTML Thm8，归档PDF Thm6|
|[SR008](https://doi.org/10.1093/restud/rdag083)|C 认证与信息生产|2025-01-30 稿 §2 Thm1 Lemmas2–3 Prop1|
|[SR009](https://www.sciencedirect.com/science/article/pii/S0022053126001274)|C 付费验证|JET 2026 106267，期刊引言及作者页|
|[SR058](https://doi.org/10.1257/aer.20161079)|B 私人信息与菜单|作者2017-06-03稿 Prop1–2，后刊 AER 2018|
|[SR077](https://ideas.repec.org/a/inm/oropre/v71y2023i5p1619-1635.html)|C 披露与进入|Stanford 稿 §2–4 Ass1、Ass2式11、Prop3、Thm1 pp15–19|
|[SR084](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5297868)|A、B 付费访问和努力|2026-02-23 SSRN 5297868长稿 §§2–5 Thm1、2、3，A.1 Lemma A.1|
|[SR085](https://proceedings.mlr.press/v267/clinton25a.html)|B 真实贡献与独立选择|ICML 2025，arXiv 2407.15881 §§2–5 式7–8 Alg1–2 Thm1、4|
|[SR086](https://doi.org/10.1287/mnsc.2023.4894)|C 延迟披露与供给|Stanford Service Platforms稿 §§3–5 Prop1–5 App A.2 Ass1–3式15|
|[SR087](https://doi.org/10.1214/aoms/1177729032)|A 信息序|1953 Annals 24:265–272 DOI入口，另核SR105原文|
|[SR088](https://doi.org/10.2307/2938316)|B 多主体响应|Econometrica 1990 Thm5–6 及证明|
|[SR089](https://proceedings.mlr.press/v300/chen26c.html)|B 验证采购|AISTATS 2026，上传2502.16052v4 pp7–9 式7–9 Thm3.1–3.2、4.1|
|[SR101](https://doi.org/10.1257/aer.101.6.2590)|C 说服|AER 2011 §I–II Prop1 Cor2 App A|
|[SR102](https://doi.org/10.1016/j.jet.2012.12.012)|A 信息互补|2010-03-03稿 §2–3 Prop1，JET 2013|
|[SR103](https://doi.org/10.1257/aer.20130848)|B 市场分割|AER 2015 Thm1 Surplus Triangle|
|[SR104](https://web.mit.edu/medard/www/itmanet/papers/asilomar.pdf)|A、B 侧信息与函数恢复|Doshi等 Asilomar 2006 §II 特征图定义 Thm1|
|[SR105](https://digicoll.lib.berkeley.edu/record/112749/files/math_s2_article-08.pdf)|A 随机处理|Blackwell 1951 pp96–99 Thm6–7及前后定义|
|[SR106](https://doi.org/10.1287/moor.2022.1346)|B2 有约束披露|Doval与Skreta 2021-06-10稿 §3 Thm3.1 Prop3.1，后刊MOR|
|[SR107](https://doi.org/10.3982/ECTA13251)|C 私有门槛|Econometrica 2017 §2–4 Thm1及扩展|
