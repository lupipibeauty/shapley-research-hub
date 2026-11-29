# IDEA-RISK-01：PERILS V1 核验、真实数据库调查与买方任务选择

日期：2026-11-27。状态：**实验结构核验完成；公开真实样本已下载；经济价值及机构收益分配尚未建模。** 本报告的“真实证据”指官方产品说明、官方公开文件或其 API 返回；“模拟结果”指冻结的虚构机构实验；“理论推论”指由已写明的公式或文献假设推出的判断；“待核实”指当前文件不能支持的事实。

## 1. 研究边界和历史继承

本路线讨论多家独立保险数据机构提供的关系型事实，经标准化、JOIN、地区与业务类别汇总，形成**整体出售的一份风险统计产品**。收入 `R` 外生已知；经济玩家是机构，地点和保单记录是生产及追溯单位。联盟比较须固定底层数据库、查询、机构映射、公共信息、缺失语义及 `R`。机构退出只是反事实信息实验，并不表示真的向买方交付残缺产品。PERILS 的公开资料证明其收集公司数据并出售统计服务，**没有证明它按本研究设想给提供机构分配订阅收入**。[PERILS 产品说明](https://www.perils.org/products/industry-exposure-and-loss-database)、[指数服务](https://www.perils.org/products/industry-loss-index-service)。

本轮已读取交接包中的 `report/保险多源汇总统计产品_研究边界假设与当前问题_20261127.md`、`codex/05_PRIOR_WORK_NO_REPEAT.md`、`experiment/`、`source/` 和相关历史继承目录。D1-P、P3 已处理 JOIN、COUNT DISTINCT、NULL 与报表语义；IDEA-01 讨论整表价值但尚缺保险买方评价依据；IDEA-03 研究 provenance 与精确求解；IDEA-05 区分记录与机构玩家；IDEA-06 和 R1–R3 已审计查询确定性及一般信息价值。这些结果只作为边界和方法继承，不把行业情境更换当作已有理论的新发现。[交接历史清单](handoff_20261127/PERILS_20261127_研究推进与Codex交接/codex/05_PRIOR_WORK_NO_REPEAT.md)。

**关键判断的证据标签**：PERILS/CatIQ 的产品存在及公开字段、OpenFEMA/NOAA 下载内容为`真实证据`；V1 机构退出与秩 2 数值为`模拟结果`；固定代理下秩不超过业务线数为`理论推论`且由模拟数据印证；选巨灾模型校验先行是`研究建议`；PERILS 机构明细、真实买方独立标签和实际机构收益机制均为`尚待核实`。下文不能把一种标签提升为另一种。

## 2. 第一阶段：PERILS V1 独立复跑

### 2.1 输入的三层证据

| 层次 | 实际材料与粒度 | 可以支持什么 | 不能支持什么 |
|---|---|---|---|
| 官方真实输出 | 2019-04-04 PERILS 爱尔兰温带气旋公开**摘录**，4 个 CRESTA 区 × 商业/住宅 2 类，共 8 行，列出风险数、Buildings、Contents、BI、免赔估计 | 真实产品的字段、地区×业务线口径；对公开 8 行的数值比对 | 完整订阅产品、机构级原始数据、损失事件、真实机构分账 |
| 虚构机构输入 | P01–P04，OED 风格 96 条合成地点、32 条合成账户；每个地点是一组模拟风险，并非一个官方风险 | 固定关系模式和可重复退出反事实 | 真实公司、真实保单、真实机构覆盖率或重复风险身份 |
| 反向校准参数 | 合成公司保费、合成覆盖率及从官方 8 行倒推的市场代理权重 | 使满联盟 TIV 数值匹配公开摘录；检查实现是否自洽 | 独立预测验证、PERILS 真实估计参数或质量改进 |

上述分层有原始 `source/.../README.txt`、`manifest.json`、`data/official`、`data/oed_input`、`data/auxiliary` 及 PERILS [官方 PDF](https://www.perils.org/files/News/2019/Exposure-Database/PERILS-Press-Release-Update-Exposure-Database-2019-4-April-2019.pdf) 支撑。官方 PDF 已单独下载并经页面图像和排版文本核对；SHA256 见 [manifest](verification_20261127/DOWNLOAD_MANIFEST.csv)。

### 2.2 复跑方式与原始结果

原始文件未改动。将交接代码复制到 `verification_20261127` 后执行：

```powershell
py -3.7 research/IDEA_RISK_01_insurance_summary_value/verification_20261127/experiment/run_three_tests.py
py -3.7 research/IDEA_RISK_01_insurance_summary_value/verification_20261127/source/PERILS_OED_2019_research_prototype/scripts/rebuild_with_pandas.py
py -3.11 research/IDEA_RISK_01_insurance_summary_value/verification_20261127/verify_outputs.py
py -3.11 research/IDEA_RISK_01_insurance_summary_value/verification_20261127/verify_sql.py
```

最后一步用 DuckDB **2.0.1** 执行复制的原始 `sql/rebuild_perils_extrapolation.sql`；原环境没有 DuckDB，运行时依赖隔离在 `verification_20261127/uv_cache`。Python 3.7.9、Pandas 1.3.5 用于历史脚本，Python 3.11.6、NumPy 2.4.6 用于核验脚本。程序及 SQL 输入文件的哈希在 [INPUT_SHA256.csv](verification_20261127/INPUT_SHA256.csv)。复跑标准输出和错误输出均保存在 `verification_20261127/*.stdout.txt` 与 `*.stderr.txt`。

| 检验 | 本轮独立结果 | 证据性质 |
|---|---:|---|
| 机构退出 × 8 单元 | 32/32 覆盖率下降；20/32 行业 TIV 下降、12/32 上升 | 模拟结果；[逐格 CSV](verification_20261127/experiment/T1_leave_one_out_coverage.csv) |
| 历史 CSV 对复跑 CSV | T1 32 行、T2 恒等 120 行、T2 敏感性 40 行逐数相同；T3 4 行最大浮点差 `1.53×10^-5` 欧元 | 模拟结果；[数值核验](verification_20261127/output_verification.json) |
| Python/Pandas 8 行重建 | 相对官方校准目标最大绝对差 `1.53×10^-5` 欧元 | 模拟结果，**并非样本外准确率** |
| 原 SQL/DuckDB 8 行重建 | 96 地点 JOIN 32 账户得到 96 行；与 Pandas 最大差 `7.63×10^-6` 欧元，与官方目标 `1.53×10^-5` 欧元 | 模拟结果；[SQL 核验](verification_20261127/sql_verification.json) |
| 15 个非空联盟 × 8 个行业 TIV 单元 | 数值秩 2（相对阈值 `10^-12`）；简化式最大残差 `3.05×10^-5` 欧元 | 模拟结果 + 公式推论 |

这些浮点差相对于数十亿欧元量级可视为计算舍入；不能据此宣称现实估计误差很小。原始三项实验也显示把一条合成记录拆成两条时行业 TIV 不变；它检验行分割不变性，**并未检验两家机构持有同一真实保单**。[原始结果 JSON](handoff_20261127/PERILS_20261127_研究推进与Codex交接/experiment/RESULTS.json)。

### 2.3 外推公式的约简证明与适用边界

令联盟 `S` 在 CRESTA 区 `z`、业务线 `l` 的收集 TIV 为 `T_zl(S)`，该业务线收集总 TIV 为 `T_l(S)=Σ_z T_zl(S)`，提供机构保费总额为 `P_l(S)`；固定市场保费代理分配到该单元的金额为 `M_zl>0`。V1 将 `P_l(S)` 按收集 TIV 比例分配，再定义市场覆盖率：

`c_zl(S) = {P_l(S) T_zl(S)/T_l(S)} / M_zl`。

若 `T_zl(S)>0`、`T_l(S)>0`、`P_l(S)>0`，V1 的行业总保额外推为

`I_zl(S) = T_zl(S)/c_zl(S) = M_zl T_l(S)/P_l(S)`。

因此 **同一业务线内，联盟造成的全部地区总保额变化只通过一个标量 `T_l(S)/P_l(S)` 传播**。对 `L` 个业务线，将每个业务线的固定市场代理列向量记为 `m_l`，则 `I(S)=Σ_l [T_l(S)/P_l(S)]m_l`，所有可估联盟输出组成的矩阵秩至多为 `L`；当前 `L=2`，本轮观测到秩恰为 2。这是 **V1 所写简化公式及固定 `M_zl`** 的数学性质，不能提升为 PERILS 所有实际业务方法的定理；PERILS CORE/EXTENDED 的输入和估计方式不同，实际也可能因覆盖不足采用判断处理。[PERILS 产品范围](https://www.perils.org/products/industry-exposure-and-loss-database)、[PERILS 十周年方法说明](https://www.perils.org/files/News/2019/Company-news/10-Years-of-PERILS.pdf)。

局部地点的 `T_zl` 在行业**总** TIV 式中消去，不等于数据机构退出没有影响：它会同时改变 `T_l/P_l`。建筑、室内财产、营业中断等分项若以各自收集分子除以共同覆盖率，仍可保留地区内构成信息；风险数、免赔估计和事件损失不受上述总 TIV 秩界直接约束。某联盟缺少单元或分母为零时结果应标为 `NOT_ESTIMABLE`，不能填 0 后应用秩界。继续仅增加 V1 的地区或虚构机构，不能消除这一结构约简，也不能替代独立验证。

## 3. 第二阶段：真实数据、关系模式与授权调查

### 3.1 真实来源矩阵

| 来源与实际访问结果 | 可见粒度、字段与连接键 | 许可/获取 | 本题可用性和质量限制 |
|---|---|---|---|
| **PERILS 2019**：官方 PDF 已下载，8 行摘录 | `CRESTA ID`、描述、LOB、风险数、Buildings/Contents/BI、免赔；键为公布的 CRESTA×LOB×年份/灾种，不含机构键 | 公开摘录；细粒度产品需平台订阅 | 可锚定真实**爱尔兰温带气旋暴露**输出；无法建立真实提供者级 JOIN 或损失标签；满联盟校准存在循环性。[官方 PDF](https://www.perils.org/files/News/2019/Exposure-Database/PERILS-Press-Release-Update-Exposure-Database-2019-4-April-2019.pdf) |
| **PERILS CORE/EXTENDED 与事件页**：官方产品页已核 | CORE 有公司直接提供的暴露与损失；EXTENDED 为损失单品并汇合多来源；公开事件页以事件、国家、灾种、日期、全国损失为主，CRESTA×LOB 细节限订阅 | 订阅/授权；事件概况公开 | 可定义买方使用过程，但不能把 CORE 关系模式套到 EXTENDED。[产品](https://www.perils.org/products/industry-exposure-and-loss-database)、[事件页](https://www.perils.org/losses) |
| **CatIQ**：官方产品页已核 | 加拿大灾害事件，省或 FSA/高层 CRESTA、LOB、索赔类型；平台可导出 CSV/Excel | 核心平台订阅；未取得提供机构明细 | 为独立商业产品对照；不能冒充公开原始多公司数据库。[CatIQ](https://public.catiq.com/products/) |
| **Oasis OED 2.5.9**：标准与本地 V1 样例已核 | `loc.csv`: `PortNumber+AccNumber+LocNumber`；`acc.csv`: `PortNumber+AccNumber`，再由地区、灾种、LOB 与暴露列汇总。V1 用 `AccUserDef1` 存虚构机构、`XCRST` 存自定义 CRESTA | 标准仓库公开；数据格式不等于真实数据许可 | 能规范暴露输入与关系 JOIN；没有历史事件实损。[OED 字段](https://oasislmf.github.io/2.5.9/oed/reference/fields.html)、[仓库](https://github.com/OasisLMF/ODS_OpenExposureData) |
| **Oasis ORD 2.5.9**：标准已核 | ALT/EPT/MELT/SELT/PLT 等模型结果，以 `SummaryId`、`EventId`、期间、损失、重现期等关联 | 标准公开；具体模型结果按各数据集授权 | 支持模拟巨灾结果的结构表示，**不是**真实保险索赔。[ORD 字段](https://oasislmf.github.io/2.5.9/ord/reference/fields.html) |
| **OpenFEMA NFIP v3**：官方 API 实际下载 25 保单、25 索赔、100 个带 EDN 的索赔；另存目录元数据和 84/87 字段字典 | 保单内部 `id` 与索赔内部 `id` 各自唯一，**不存在公开的保单—索赔逐条外键**；索赔可见 `eventDesignationNumber`、日期、州/县、保额、赔付，保单可见有效期、地区、保额、保费 | 公开匿名数据；API 元数据 `license` 为空，网页完整使用条款仍待逐项核实 | 提供真实美国洪水保险事实，但没有 WYO 提供机构身份；地区被匿名化，部分事件键缺失；不能与 PERILS 爱尔兰风暴并成同一产品。[NFIP FAQ](https://agents.floodsmart.gov/flood-maps-and-data/faqs-about-nfip-data)、[索赔 API](https://www.fema.gov/api/open/v3/NfipClaims?%24top=25) |
| **NOAA Storm Events**：官方目录、格式说明已核；实际下载 1950 年 Details gzip，223 行、51 列 | Details、Location、Fatalities 可用 `EVENT_ID` 连接；`EPISODE_ID` 表示事件组；实际文件的 223 个 `EVENT_ID` 均唯一，仅含 Tornado | 官方公开文件；具体再分发要求待核 | 本次小文件只检验真实 CSV schema，**不是**洪水验证样本；天气财损**不是保险已赔损失**，NOAA `EVENT_ID` 无已证实的 NFIP `EDN` 精确外键，跨库只能在冻结规则下按时空与灾种匹配。[NOAA 目录](https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/)、[字段说明](https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/Storm-Data-Bulk-csv-Format.pdf) |

### 3.2 可复现下载与字段审查

本轮保留官方响应原文和 SHA256：[DOWNLOAD_MANIFEST.csv](verification_20261127/DOWNLOAD_MANIFEST.csv)。PERILS PDF 为 224600 字节，SHA256 `dd016c84c79e07a251f8c543e0bd8bf76741c9f9fbf28f8471d09080e807a35b`。NOAA 样本 gzip 为 10508 字节，SHA256 `1e35567c59a1d71795a307409f0a104c0056a8337a071adf97ef0e0d84849c54`。OpenFEMA 索赔 v3 普通 25 行、带 EDN 的筛选 100 行、保单 v3 25 行分别保留原始 JSON；字段类型与**官方定义原文**摘出到 [OPENFEMA_SELECTED_FIELDS.csv](verification_20261127/OPENFEMA_SELECTED_FIELDS.csv)，完整原始字段字典也保留在 `external_data/`。本轮先尝试的 v2 `FimaNfipClaims` URL 返回 404，随后根据官方目录切换 v3；这是版本发现，不是数据丢失。目录当日给出索赔约 273 万条、保单约 7478 万条；**这不是本轮下载数量**。API 数据持续刷新，重新请求同一 URL 未来可能得到不同哈希。

25 条普通索赔中 `eventDesignationNumber` 全空，25 条保单全在 NJ 且同一生效日；按非空 EDN 取的 100 条索赔只有两个 EDN（`TX0120` 98、`PR0220` 2）。这些均为 API 顺序/条件样本，**不代表全国分布**。[SAMPLE_PROFILE.json](verification_20261127/SAMPLE_PROFILE.json)。FEMA 明确指出匿名化数据不能凭公开字段逐条连接一份具体保单与具体索赔，且地理位置处理、旧政策覆盖、支付日期等限制需遵守；它还提醒不宜把该公开样本当商业巨灾模型训练输入。[NFIP 官方 FAQ](https://agents.floodsmart.gov/flood-maps-and-data/faqs-about-nfip-data)。因此只承诺用公开数据练习合法的**同口径分组汇总**及留出时间/地区验证，不伪造实体级外键。

### 3.3 最小可核关系模式与缺口

**V1 合成关系**：`Account(PortNumber, AccNumber, PolNumber, AccUserDef1[synthetic_provider])` 以 `(PortNumber,AccNumber)` 连接 `Location(PortNumber,AccNumber,LocNumber,GeogName1[CRESTA],OccupancyCode,BuildingTIV,ContentsTIV,BITIV)`；外生 `ProviderPremium(provider,LOB,premium)` 与 `MarketProxy(CRESTA,LOB,market_premium)`。96 地点 JOIN 32 账户后的 96 行已在 SQL 复跑中验证。`AccUserDef1` 和 `XCRST` 是研究者构造，不是 PERILS 内部字段。[V1 数据字典](handoff_20261127/PERILS_20261127_研究推进与Codex交接/source/PERILS_OED_2019_research_prototype/docs/data_dictionary.csv)。

**真实 NFIP 关系**：`Claim(id,EDN,dateOfLoss,state,countyCode,censusGeoid,coverage,paid)` 与 `Policy(id,effectiveDate,terminationDate,propertyState,censusGeoid,coverage,premium)` 的 `id` 仅是**各表内部键**。可分别按时间、州/县或可用 GEOID 作汇总后比较，不能按 `id`、地址或推测的个人信息连接。`NOAA_Details(EVENT_ID,EPISODE_ID,date,state,county,eventType,propertyDamage)` 可连接 NOAA 自身 Location 表；与 NFIP 只能建立有匹配不确定性的地区—日期—灾种关系。**真实提供机构→保单/索赔归属表缺失**，现有公开 NFIP 无法直接检验机构联盟贡献。

## 4. 第三阶段：两项买方任务的同口径比较

| 判断项 | 候选一：巨灾模型校验 | 候选二：行业损失指数保障评估 |
|---|---|---|
| 真实买方用途 | 保险人/再保险人把年度行业暴露与事件后行业损失按地区、LOB 对照已有灾害模型，检查模型对事件损失和地区分布的预测；PERILS 明示模型验证、基准比较用途。[PERILS 数据库](https://www.perils.org/products/industry-exposure-and-loss-database) | 有风险转移需求的买方用行业损失指数作触发信号，比较自身组合损失与指数支付；PERILS 指数服务明示 ILS/ILW 和加权 CRESTA/LOB 触发。[PERILS 指数](https://www.perils.org/products/industry-loss-index-service) |
| 所需完整报表与底层事实 | 暴露年份、地区/LOB/保障类型 TIV 与风险数；事件、版本、累计行业实损；独立模型预报、事件足迹与暴露配对。底层应有机构、地点/账户、保费、事件索赔、地区/LOB 维表 | 同一地区/LOB 事件行业损失、发布版本、触发定义与加权方式；还需**买方自身**资产/损失及保单或合约条件。机构级底层事实同左，评估资料另有买方组合 |
| 独立验证标签 | 预先冻结的模型对未用于校准的历史灾害的预测；持出机构/时段的最终核定损失或独立统计；同事件、币种、保障及结算期匹配 | 买方组合在同一事件的最终实际损失与按已定合同计算的指数赔付；观察基差的方向、规模及尾部保障效果 |
| 当前可行性 | PERILS 公开产品用途明确；NFIP/NOAA 可支持**美国洪水**方法性演练，但不能直接校验爱尔兰风暴 PERILS 产品；未获可证明独立的 PERILS 同总体模型预测和真实标签 | PERILS 指数确有商业使用，但指数另行授权且买方组合及合同触发数据未获；NFIP 无独立公司组合身份，不足以直接验证实际买方基差 |
| 主要偏差 | 反向用 PERILS 目标校准后再评分会泄漏；灾害样本选择、损失发展、暴露年份变化、区域/保障口径不一致；只看全国总误差会掩盖地区偏差 | 只以指数与行业总损失相关性代替买方基差；事后优化权重；只挑已发生严重灾害；缺失买方私有损失时用行业自身标签循环验证 |
| 成熟理论直接覆盖 | 预报验证的适当评分、校准与判别，以及用实际赔付检验巨灾模型的组合/行业损失；不能把常规验证或创造一个评分函数当创新。[NAIC 巨灾模型手册](https://content.naic.org/sites/default/files/inline-files/Catastrophe%20computer%20modeling%20handbook%20-%202011_0.pdf)、[RMS 模型验证原文](https://forms2.rms.com/rs/729-DJX-565/images/tc_2012_principles_model_validation_us.pdf)、[Gneiting–Raftery 2007](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf) | 指数化巨灾保障与**基差风险**已是成熟保险经济学/金融问题，地区细分、组合权重和触发选择已有强竞争。[Cummins–Lalonde–Phillips 2004](https://www.sfu.ca/~rjones/econ410/readings/CumminsLalondePhillips2004JFE.pdf)、[Teh 等 2019](https://onlinelibrary.wiley.com/doi/10.1111/jori.12242) |
| 本路线仍需研究 | 若有独立标签，**一份多输出产品中机构信息对校验任务的边际作用**如何定义、何时仅能部分识别；这不是新评分规则的主张 | 若能获买方损失与指数授权，**提供机构退出如何影响完整指数产品对不同买方组合的保障作用**；不能仅凭行业曲线变化宣布价值 |

### 4.1 明确选择

**下一阶段先以“巨灾模型校验”为主任务，行业损失指数保障评估保留为第二任务和强竞争对照。** 理由是主任务与整体出售的 PERILS 暴露—损失统计产品自然对应，有可引用的官方买方用途，且对独立预测与留出实损的验证条件可以事先清楚列明。指数任务具有直接保险经济意义，但 PERILS 的指数服务是单独的交易产品；在没有买方私有组合损失、合约触发和相同事件指数数据前，无法检验真实基差。此选择是**证据准入与可行性判断**，不是认为模型校验更有理论创新。[PERILS 数据库](https://www.perils.org/products/industry-exposure-and-loss-database)、[PERILS 指数](https://www.perils.org/products/industry-loss-index-service)。

### 4.2 独立验证方案，不在本轮执行

1. **先固定一个统计总体和产品**：如 PERILS CORE 某国某灾种某年—事件系列；若只有 NFIP，可单独建立“美国洪水公开数据方法演练”，绝不与爱尔兰风暴混成真实产品。确认地区映射、LOB、币种、事件日期、暴露日期与损失发展版本。
2. **冻结基准预测和标签**：模型参数在验证事件前锁定；所有参与校准的事件及官方目标单元排除出测试。若能获取保险人内部最终结算损失，评估者与提供方分离；公开数据只作聚合的外部旁证。按事件/年份/区域分组留出，避免同一风暴的相邻地区同时进训练与测试。
3. **预先定义结果指标**：事件总损失和区域×LOB 的误差、校准及不确定度；若模型输出概率分布，用适当评分规则；同时分解暴露误差、危险度/脆弱性误差和赔付发展误差。统计改进、业务决策改进和固定收入 `R` 的分配是三个不同量。
4. **核对可独立性**：追踪模型是否用了 PERILS 公开/订阅输出校准，事件最终值是否与待评的同一 PERILS 来源循环；如果不能排除，标 `VALIDATION_NOT_INDEPENDENT`，仅报告一致性。
5. **指数任务的补充门槛**：取得同事件的买方自有组合损失、指数版本与合同/加权规则；事件前冻结权重，报告绝对/相对基差、尾部缺口和极端事件覆盖。没有这些数据时不以行业指数自身作为“真实买方损失”。

## 5. 最强竞争文献的同题对照

| 文献/既有结果 | 已解决的同层问题 | 这里尚需真实证据或限定条件 |
|---|---|---|
| [NAIC, 2011 巨灾模型手册](https://content.naic.org/sites/default/files/inline-files/Catastrophe%20computer%20modeling%20handbook%20-%202011_0.pdf) 第 VI 节；[RMS, 2012 模型验证说明](https://forms2.rms.com/rs/729-DJX-565/images/tc_2012_principles_model_validation_us.pdf) 第 13–14 页 | 组合实损与行业实损检验是成熟实践；需要对应暴露、保险保障、损失发展和相同事件，行业比较不确定性高 | 本项目若仅展示“行业统计可用于巨灾模型校验”已被直接覆盖；须观察多机构完整产品的来源变化对**同一买方校验任务**究竟提供了什么增量信息 |
| [Gneiting & Raftery, 2007](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf) 及成熟巨灾模型验证 | 预测分布如何用适当评分规则评价；不能把创造一个评分函数当创新 | 来源机构变化对应的完整报告质量是否可用独立模型/损失标签度量，目前未证实 |
| [Cummins, Lalonde & Phillips, 2004](https://www.sfu.ca/~rjones/econ410/readings/CumminsLalondePhillips2004JFE.pdf)；[Teh 等, 2019](https://onlinelibrary.wiley.com/doi/10.1111/jori.12242) | 巨灾指数证券基差、地区指数/触发与买方组合匹配；“用保险指数降低基差”不是空白 | 多机构底层数据对一份指数报表的边际信息贡献要有合法机构映射和真实买方损失，否则不能与该文献比较强弱 |
| IDEA-06、R1–R3 的 Blackwell/决策信息价值审计 | 信息可以改善某些决策；输出不确定与决策价值不可互换；查询可确定性理论成熟 | 保险模型校验任务中哪些行动/损失真正受这份报表影响，须实际买方流程与独立结果证据 |
| IDEA-03/05 的 provenance、机构玩家与精确归因审计 | 记录级、机构级归因不同；SQL 结构和求解基线已有大量工作 | 当前 V1 只有虚构机构及低秩总 TIV，尚不足以提出新的计算困难 |

以上“尚需”是研究问题，不是创新性已成立，也不据单篇成熟文献否定整条机构收益分配路线。

## 6. 下一阶段的建模任务与准入证据

**建议任务**：建立一份“模型校验买方任务事实规范”，先锁定产品/灾种/地区/LOB/年份/发布版本、买方会对照的模型输出、最终损失标签及其独立性；画出 `机构→账户/地点/保费/索赔→地区/LOB/事件→完整报表→校验决策` 的数据流程，逐边标记真实、合成或不可得。以此判断能否定义非循环的任务质量；只有这些核验完成，才讨论固定 `R` 下机构收益分配的价值基础。

优先获取同一统计总体的独立模型预测与最终损失，以及合法的提供机构来源映射。若拿不到 PERILS 订阅级输入，公开 NFIP 样本只能做**美国洪水方法演练**；不能用其结论替换爱尔兰风暴的真实买方结论。下一阶段亦需确认 PERILS 的完整数据访问和相关使用许可、CatIQ 订阅导出、OpenFEMA API 使用条款及 NOAA 匹配误差。当前没有真实机构分账数据、没有有效保险经济价值 `G`、没有 Shapley 计算或新定理。

## 7. 文件与可复核状态

- 历史输入：`handoff_20261127/`；原 ZIP SHA256 `0784b18ad00fbd4a5c8dd6576e809bc42229ca9515ad0cb3dd71586cb7330549`，内容未改。
- 复跑代码、原样输入和输出：`verification_20261127/{experiment,source,verify_outputs.py,verify_sql.py}`；[原输入 SHA256](verification_20261127/INPUT_SHA256.csv)，[结果核验](verification_20261127/output_verification.json)，[SQL 核验](verification_20261127/sql_verification.json)。
- 官方下载原文及字段：`verification_20261127/external_data/`；[下载 manifest](verification_20261127/DOWNLOAD_MANIFEST.csv)，[字段摘录](verification_20261127/OPENFEMA_SELECTED_FIELDS.csv)，[样本 profile](verification_20261127/SAMPLE_PROFILE.json)。
- **已核**：V1 程序/SQL 可复跑、公式约简、公开 PDF 字段、FEMA v3 官方 API 实际响应；**推论**：低秩限制单纯扩量实验；**待核**：PERILS/CatIQ 订阅级结构与许可、真实机构数据与买方校验标签、指数买方组合损失、公开 FEMA 数据的完整再分发条款。
