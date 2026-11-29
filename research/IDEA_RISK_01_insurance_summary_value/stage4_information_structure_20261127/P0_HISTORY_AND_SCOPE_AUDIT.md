# P0｜历史继承、证据边界与本轮范围

日期：2026-11-27。状态：`DOCUMENT_AND_THEORY_ONLY`。本轮用户明确要求**暂不做实验**；以下所有“核对”均为读取既有文件和原文，不是重跑。逐文件路径、字节数与 SHA256 见 [P0_EVIDENCE_REGISTER.csv](P0_EVIDENCE_REGISTER.csv)。`shapley` 当前目录不是 Git 仓库，独立 `shapley-research-hub` 的状态文件仅只读参考，本轮无 Git 操作。

## 1. 已有证据与可继承结论

| 研究线 | 实际原始依据 | 本轮可继承内容 | 限制 / 状态 |
|---|---|---|---|
| PERILS V1 | `../verification_20261127/source/PERILS_OED_2019_research_prototype/sql/rebuild_perils_extrapolation.sql`、`../verification_20261127/output_verification.json`、`../verification_20261127/sql_verification.json`、`../IDEA_RISK01_PHASE1_3_REPORT_CN.md` | 既有 Python、DuckDB 复跑核对了 8 个公开暴露单元及合成输入的机构退出；固定市场代理下总 TIV 在单 LOB 内约简到 `M_z T_l/P_l`，两 LOB 输出矩阵数值秩 2。 | **历史模拟结果**。官方 2019 爱尔兰温带气旋 8 行只是公开暴露摘录；96 个地点、32 个账户、4 个提供机构、保费和市场代理为合成或反向校准。无机构真实明细、事件损失、独立样本外买方评价。该 SQL 是仿照公开说明的原型，非 PERILS 内部 SQL。 |
| PERILS V0.3 与 V0.4 | `../handoff_v03_20261127/IDEA_RISK01_研究对象问题假设边界_V0.3_20261127.md`、`../RISK_DECISION_MODEL_REVIEW_V04_20261127.md` | 整体出售一份报表，固定收入 `R`，独立机构为玩家。买方行业信息与自身组合损失须分开；分位数型缓冲决策仅为候选下游用途。 | **研究模型 / 数学核对**，并非 PERILS 的现实分账制度或实际买方动作。 |
| IDEA-01 | `../../../IDEA01_report_value/README.md` | 整表价值需要外部买方任务；不能仅由坐标数或报表完成度定义。 | 未有已冻结的保险经济价值实验证据。 |
| IDEA-03 | `../../../IDEA03_shared_lineage_cost/IDEA03_2A_2F_LATEST_PROGRESS_20261119.md`、`../../IDEA03_3_branch_audit_20261114/10_FINAL_DECISION.md` | JOIN / provenance / 多输出计算与表示问题已有独立算法研究。 | 不把本轮信息结构推论冒充精确求解创新。 |
| IDEA-05、P3、D1-P | `../../../IDEA05_player_granularity/README.md`、`../../../projects/aggregate_report_shapley_structure_v12/P3_1C/P3_1C_manifest.json`、`../../../aggregate_report_shapley/docs/model_spec_d1p.md` | 记录级物理玩家、事实包与机构级经济玩家必须分开；既有报表骨架和语义检查可借鉴。 | 不能把外键连接自动视为同一玩家；旧游戏的玩家集合、SQL、G 不能迁移为本保险游戏。 |
| IDEA-06、R1–R3 | `../../../IDEA06_multi_institution_aggregate_revenue/README.md`、`../../IDEA06_restricted_aggregate_identifiability/04_STRONGEST_PRIOR_THEORY_AUDIT.md`、`../../IDEA_VALUE_GAME_CLASS_AUDIT_20261127_R2/08_FINAL_SYNTHESIS.md`、`../../IDEA_VALUE_GAME_CLASS_AUDIT_20261127_R3/03_THEORY_POSITION_AND_HANDOFF.md` | 查询确定性、决策风险等价、联盟价值与贡献可识别是不同层次；已审过一般信息价值和不完全博弈的强竞争理论。 | 一般命题不能因改用保险数据而重新命名为新理论；具体 SQL 结构下的可判定条件仍待研究。 |

## 2. 冻结对象和现有缺口

`N` 是独立数据提供机构，`D_i` 是机构控制并可交付的多个表中的事实，`D_0` 为固定合法背景。对每个联盟 `S`，同一个 `Q` 生成 `Y_S=Q(D_0∪⋃_{i∈S}D_i)`；仅 `Y_N` 作为整体产品出售，`Y_S` 是反事实；既定可分收入 `R` 与后续数据决策价值 `v(S)` 分离。固定机构映射、时间/灾种/地区/险种、市场基准、缺失语义、输出骨架与版本。当前最先分析 PERILS **CORE 型**暴露＋历史事件损失统计；其真实产品确实包括两类数据，但本地 2019 摘录只有暴露，故 P1 的事件损失表与查询是**研究用设计对象**，不声称还原官方内部数据库。[PERILS 产品说明](https://www.perils.org/products/industry-exposure-and-loss-database)。

关键证据缺口：①机构级实际可交付事实和真实控制权；②同一地区、LOB、事件及暴露时点的真实事件损失；③实际发布字段、修订版、抑制/缺报规则；④买方从行业报告到自身组合分布的映射与独立验证标签；⑤向机构分配固定 `R` 的真实交易制度。这些缺口不妨碍数学反例，却阻止现实经济效果、正式创新或分账合理性的实证声明。

## 3. 本轮状态规范

`OFFICIAL_FACT` 为官方公开材料明示；`HISTORICAL_SIMULATION` 为既有合成实验；`MATHEMATICAL_DERIVATION` 为逐条前提下的推导；`DESIGN_ONLY_UNRUN` 为新拟模式/SQL；`BUSINESS_HYPOTHESIS` 为尚未证实的买方动作；`EVIDENCE_BLOCKED` 为缺材料。所有新 SQL 和数字反例均不曾执行，不写作“通过验证”。
