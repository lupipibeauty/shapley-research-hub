# P1｜完整产品、关系模式与固定查询草案

状态：`DESIGN_ONLY_UNRUN`。本目录的 [P1_SCHEMA.sql](P1_SCHEMA.sql) 和 [P1_QUERY.sql](P1_QUERY.sql) 是**待核验的 DuckDB 风格研究草案**，本轮未建库、未运行、未取得事件损失事实，不是 PERILS 内部 SQL，也不是已冻结的实证 fixture。用户本轮要求暂不做实验，因此“冻结”仅指先写清候选分析对象和条件，待研究者确认真实字段/口径后才能成为正式实验 Q。

## 1. 主产品选择及证据边界

首选 PERILS CORE 型历史行业暴露与事件损失完整统计产品，同一版本、灾种、国家、暴露年度、事件、地区与业务线口径。PERILS 官方说明 CORE 同时包含直接向原保险公司采集的行业暴露与损失，并在市场层外推；EXTENDED 为不同方法的损失产品，不能混用。[PERILS 产品说明](https://www.perils.org/products/industry-exposure-and-loss-database)。本地 2019 爱尔兰温带气旋公开摘录支持 CRESTA×业务线的暴露字段，却没有同口径事件损失或提供机构记录；见 [前期核验](../IDEA_RISK01_PHASE1_3_REPORT_CN.md)。故 `EventLoss` 与下面的共同覆盖外推属于**理论设计**。

## 2. 关系、键及控制权

| 表 | 研究键 / 主要字段 | 业务意义及归属 |
|---|---|---|
| `Provider` | `provider_id` | 机构身份；机构是经济玩家。 |
| `Account` | `(provider_id, account_id)` | 机构账户；与地点构成可审核 JOIN，不与其他机构账户自动去重。 |
| `Exposure` | `(provider_id, location_id, period)`，`account_id, region_id, lob_id, tiv` | 地点暴露事实；`provider_id` 控制该事实，地点不是独立经济玩家。 |
| `ProviderPremium` | `(provider_id, period, lob_id)`，`premium` | 机构已收保费；与暴露事实属于同一机构但不是同一物理记录。 |
| `EventLoss` | `(provider_id,event_id,region_id,lob_id)`，`loss` | **候选**已报事件损失单元；显式 0 是真实零报告，缺行代表未提交，二者不可互换。粒度为机构×事件×地区×业务线，**不含可证实的地点/保单级链接**。 |
| `MarketBenchmark` | `(period,region_id,lob_id)`，`market_premium` | 外生固定市场保费代理，属于 `D_0`。 |
| `Region`, `LOB`, `Event`, `ReportVersion` | 固定维度和版本键 | 外生 `D_0`；地区、险种和事件发布骨架不可随联盟变化。 |
| `coalition_members` | `provider_id` | 仅在研究反事实中选择联盟；不是已售产品字段。每次只替换此表内容，**不修改 SQL**。 |

`Exposure→Account` 与 `Exposure→Region/LOB` JOIN 是业务字段核验；`EventLoss→Event/Region/LOB` JOIN 固定历史事件口径。损失与暴露只能按同事件相关的地区×险种**聚合单元**相接；现在没有可据以把某笔损失对应到某个地点、保单或另一机构相同实体的键。`ProviderPremium` 只为外推提供业务线层分母。跨机构真实实体重复身份尚未取得；不能根据同一地区或同一事故推断同一标的。

## 3. 查询步骤和输出

1. 固定 `period/hazard/release_version`，从 `Exposure JOIN Account` 汇总 `T_{z,l}(S)`、地点数和有暴露机构数；从保费表求 `P_l(S)` 与 `T_l(S)=Σ_zT_{z,l}(S)`。
2. 用固定公开背景 `M_{z,l}>0` 定义候选 `c_{z,l}(S)=P_l(S)T_{z,l}(S)/(T_l(S)M_{z,l})`，只有分母和样本齐全时可估。暴露外推 `E_{z,l}(S)=T_{z,l}(S)/c_{z,l}(S)`。这重用 V1 的**研究原型公式**，不能称为 PERILS 全部产品的实务算法。
3. `EventLoss` 在同一 `event,region,lob` 聚合 `A_{e,z,l}(S)`。只有联盟中有该单元暴露的机构均提交了损失记录（含显式 0），才定义候选 `L_{e,z,l}(S)=A_{e,z,l}(S)/c_{z,l}(S)`；否则为 `NULL` 并输出 `MISSING_SUBMISSION`。用相同覆盖率外推损失是**明确待检验的研究假设**，非官方方法事实。
4. 在同口径 `E>0` 时导出 `d_{e,z,l}=L_{e,z,l}/E_{z,l}`。固定事件×地区×业务线骨架输出 `sample_tiv, sample_loss, coverage, industry_exposure, industry_loss, loss_rate` 和状态列；零分母、空联盟、未报、真实零分别标识。全国/省级输出仅在地区构成无重叠、版本一致且无额外调整时才可由细分单元严格求和；此轮不擅自增加全国输出。

`Q` 的业务意义是完整产品整体输出；暴露、损失、损失率、市场覆盖率虽是多列，不按列分别售卖。历史 `G`、Shapley 目标与 `R` 本轮均不进入 SQL。

## 4. 研究价值与风险点

同一 `Account` 可能支撑多地点暴露；同一机构保费进入多个地区的共同覆盖外推；同一地区暴露 `T` 同时影响 `E`、`L`、`d`。这些是实际**关系与计算依赖**，并不自动意味着经济信息互补。尤其在正值且共覆盖假设下，`d=A/T`，所以市场基准与保费在损失率中消去；如果真实损失另有调整、修订或独立覆盖率，则该等式失效。缺失和零值语义会改变可恢复性，必须在后续官方字段核对后冻结。

## 5. 本轮研究者确认的选择

研究者已确认按“PERILS 型暴露＋损失完整理论产品”推进，事件损失均标设计对象。2019 暴露摘录不包含该同口径损失事实；本轮任何关于损失率和模型校验的分析都属条件性推导，均不把合成损失当真实观测。
