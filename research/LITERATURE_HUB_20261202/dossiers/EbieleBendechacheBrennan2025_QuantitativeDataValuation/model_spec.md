# 对象、定义与适用边界

本文是系统性综述与分类法，不提出一个可直接在数据库实例上运行的联盟博弈。它研究的对象是“定量数据估值方法”：给数据、元数据或二者，以及一个使用场景，方法输出一个数值性价值；该价值的含义可为决策支持、内容比较或任务效用，而非必然是货币支付（§3--§5，PDF pp.7--20）。

## 研究问题与证据范围

作者用 PRISMA 风格流程在 IEEE、ACM、Web of Science、Science Direct 和 AISeL 中检索，在 2024-02-29 以前发表、并提出至少一种定量估值方法的研究；最终纳入 75 篇（摘要及 §2，PDF pp.1--6）。这是“文献样本的分类/分析”，不是一项用统一数据集重新评测各算法的基准实验。

他们将数据界定为对世界事实的、为未来使用而捕获或计算并储存的表征（§3.2，PDF p.9）；在综述语境中，数据价值是与特定主体、目的、时点和数据状态相联系的量。原文同时强调 data/information/knowledge 的术语在既有文献中并无统一划分（§3.1--§4，PDF pp.8--14）。因此，任何把该综述写成“存在一个普适的 Shapley 价值函数”的表述均不成立。

## 分类的显式结构

分类法的元特征为：(i) 输入类型；(ii) 数据价值计算的应用情境；(iii) 所用定量技术大类（§5.1，PDF pp.14--17）。

* 输入：metadata、data itself、bimodal（两者）；
* 情境：decision making、content analysis、utility analysis；后者再区分 online 与 offline；
* 技术：MCDM、mathematical modelling、ML、explainable ML、information theory 等（§5.1，PDF pp.15--18）。

这是一套“方法地图”，不是可推出 Shapley 公理的数学模型。对本项目，玩家、联盟、SQL 语义、空联盟价值和报表坐标仍须由 D1-P/GNN 的问题定义独立给定；不能由 Ebiele 等人的 taxonomy 自动补齐。
