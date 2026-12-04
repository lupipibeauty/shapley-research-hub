# DB-COOP-R3：生产边界与机构层贡献

## 目的
继承 DB-COOP-R2 四机构两信息模型，不再研究价格。区分全部事实可联合重组与只能在既定生产团队内部重组两种反事实生产规则。固定机构、事实、任务、团队划分、价值函数与完整收入，检验团队商博弈等价是否保持机构 Shapley/Owen。团队内仍允许全部可行生产组合，不是某次物理查询计划或唯一选定 witness。普通完整信息作为基准。

## 原文锚点
Luo et al. 2022, On Shapley Value in Data Assemblage Under Independent Utility, p2764–2765 Assumption 1/Theorem 1/2: https://www.vldb.org/pvldb/vol15/p2761-luo.pdf 。最小生产组合包括替代来源；截图访问失败，正文文本核验。Dosso et al. 2022 Information Systems 109 102060, sec4.3/5.1–5.2, https://www.research.unipd.it/retrieve/11f01ed3-d002-4157-87a1-94a6dc9e8c90/2022_InformationSystems.pdf ，p9截图核验，比较来源/责任/Shapley固定信用分配。Owen 1977 原著未取得；依据 Two-step values for games with two-level communication structure (https://link.springer.com/article/10.1007/s10878-017-0194-1) 的 Owen 定义与商博弈性质。一般团队总额等价不保证内部贡献等价是成熟理论直接推论。

## 设计
N=(A1,A2,B1,B2)，X=(A1 or A2) AND B1，扩展结构 X=(A1 or A2) AND (B1 or B2)，Y=A1 AND B2。G(X)=a=4,G(Y)=b=4,G(X,Y)=a+b-c，c∈{0,3}。对所有15种划分 P，v_raw(S)=G(Q(S)), v_stat(S)=G(union_B Q(S∩B))。团队商博弈只观察完整团队并集。所有16个机构联盟均执行 SQLite DISTINCT JOIN 核验，计算标准 Shapley 子集/排列交叉核验及 Owen 分组排列，核验组内和等于商博弈 Shapley。60组配对，120个机构游戏；960次SQL核验。原始R2代码副本 SHA256 aef9214a27805cc35e2afa32889b533ef45fc8e909ba5279fdc0232b5556930a。

## 结果
16组完整产品等价，14组商博弈完全相同。其中10组底层价值不同，8组普通机构Shapley不同，8组Owen不同（同8组），2组虽底层不同但两种分配均一致。统计样本为相同结构和价值的受控配对，非现实频率。
主要例：原始结构、P={A1,B2},Q={A2,B1},c=3。团队各自价值4、4，完整价值5。商Shapley均(5/2,5/2)。raw Owen=(5/4,1,3/2,5/4)，stat=(5/4,5/4,5/4,5/4)，R=1000时A2增加50,B1减少50，其他不变。普通机构Shapley raw=(5/3,2/3,5/3,1), stat=(5/4,5/4,5/4,5/4)，不满足固定团队总额要求时不应混作Owen。raw允许P完整进入后B1独自和A1联合生产X，stat需A2。按Owen的组间和组内等概率排列，转移为(a-c)/4。
扩展结构的同一P、Q：商Shapley=(3,2)，raw/stat两者机构Shapley与Owen均(3/2,1,1,3/2)。两处不同联盟A1+B1与A2+B2各损失a；对称差值游戏的四个普通Shapley相等且总和0；Owen也由分组对称和商博弈性质为零。对一般a,b,c满足0≤c≤min(a,b)成立。基向量精确验证。

## 理论结论及边界
令d=v_raw-v_stat≥0，完整产出相同时d(N)=0；商博弈相同时d在整组并集为0。Owen线性及商博弈性质仅能推出各组内部差值之和0。对任一组B、其他完整组并集U及组内子集T，如果Q(U∪T)=union_{C∈P}Q((U∪T)∩C)，则对应边际贡献相同；全体此类状态成立是保证所有Owen相同的充分条件，但非必要（差值可抵消）。本轮属成熟理论的结构化应用，不是新的分配定理。生产规则是反事实设定，不能推断现实收入损失、合作行为或实际合同；也不能用执行SQL物理计划替代该规则。无外生隐私假设；若本期各来源事实上能跨团队重新整合，就应使用raw反事实。无新大规模实验，无Git操作。

## 研究判断
本轮将R2的市场层现象收回至已知收入的机构分配，确认团队层市场等价不足以说明机构层贡献等价。Owen已覆盖计算及分组一致性，不继续设计新分组算法。后续可重新精读 Data-Sharing Markets: Model, Protocol, and Algorithms to Incentivize the Formation of Data-Sharing Consortia，研究数据共享与协作产品的形成条件及支付对象，而非重复扩大分组枚举或寻找现实合同一比一匹配。

## 复现
python run.py；依赖 Python 3.10+, scipy（冻结R2入口导入）；sqlite3标准库。脚本优先读取相邻DB_COOP_R2/run.py，独立解压时使用R2_frozen_source.py；原R2不执行、不覆盖。输出 partition_results.csv, two_block_coalitions.csv, run.log。
