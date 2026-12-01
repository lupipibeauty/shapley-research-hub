# 已有研究证据与现象综合矩阵

日期：2026-12-02。范围：存量档案的定向回溯；本轮未运行实验、未复算结果、未修改旧档案。下述路径均相对 `<SOURCE_WORKSPACE>\`。本地 `shapley` 是原始工作区；另一个 `shapley-research-hub` 是档案仓库。本矩阵以本地可查的原始结果和研究档案为准，不把目录、草案或 GitHub README 当作运行证据。

## 1. 证据记号与来源入口

| 记号 | 含义 |
|---|---|
| E | 已执行且有代码/配置/结果可追查；本轮只核文件，不重新执行 |
| P | 已有条件式数学证明或结构推导；不表示现实普遍成立 |
| C | 已构造并核对的反例或穷举；外推范围限于给定对象 |
| B | 官方业务材料支持对象或用途，但经济效果未实证 |
| D | 设计、计划、待运行或待补原始证据 |
| X | 环境/资源阻塞；不等于理论否定 |

文献证据另分 `L0`（作者在原文明说的局限/未来工作，有页码）、`L1`（定理或模型假设限定）、`L2`（实验没有覆盖）、`L3`（跨论文推断）、`E0`（全文或版本缺失）。总入口：`research/IDEA03_literature_limitation_atlas_v1/02_AUTHOR_EXPLICIT_LIMITATIONS.md`、`07_AUTHOR_EXPLICIT_EXTRACTION_BATCH1.csv`、`03_ORIGINAL_SCOPE_BOUNDARY_MATRIX.csv`；具体精读在 `research/IDEA03_story_literature_deepread_v1/`、`research/IDEA03_theory_extension_deepread_v2/` 和 `tmp/researchlab_v2/workspace/deepread/`。这是选题导航，不是独立复核全部文献的系统综述。

## 2. 六个正式 IDEA 与保险路线

| IDEA / 实验或理论对象 | 已观察现象（等级） | 过去的解释、停止或保留状态 | 可独立抽出的更一般问题 / 最强竞争理论 | 可追溯证据 |
|---|---|---|---|---|
| **01 整表价值与买方任务**：固定报表，候选不同 `G` | 独立 IDEA-01 因果实验**尚未完成**（D）；后续 R3 的二行动条件模型证明“数字未定而行动可定”，也可出现相反情形（P/C） | 早期将价值、玩家与层次合并讨论，尚无真实买方任务冻结；不应把 D1/P2/GNN 充当 IDEA-01 的完成实验 | 相同统计产品在不同任务和既有信息下，哪些输出对决策充分？竞争：Blackwell、Chen–Waggoner、Abbas–Hazen、Ai et al. | `IDEA01_report_value/README.md`；`research/IDEA_VALUE_GAME_CLASS_AUDIT_20261127_R3/02_LINKAGE_AND_DECISION_VALUE.md` |
| **02 精确方法与语义边界**：D1-P、P3-1B、P3-1C R1/R2/C2、LExaShap、M3 | P3-1C 的同目标 DNF 适配有代码与 oracle 对照（E）；LExaShap 批次 7,864 行中 7,773 PASS、91 未完成，后者分为 90 整数位数限制和 1 divisor 异常（E/X）；P3-1B 是准备后暂停，M3 仅设计（D） | 任务、玩家与 SQL 语义不能混同；实现和环境故障不构成理论复杂度下界 | 计算对象先固定再比较表示；强竞争：Livshits、Abramovich/LExaShap、Kara–Olteanu–Suciu、Standke–Kimelfeld | `IDEA02_exact_shapley_methods/README.md`；`materials/p3_1c/docs/02_H1H2同目标适配报告.md`；`materials/brbd/reports/02_暂停时复现进展.md` |
| **03-2A 联合价值有效性**：`v_fid`、`v_gap` 和历史压力函数 | 空/满联盟、负边际、线性分解的审计已完成（P/E）；早期 `k=1` 下 G1=GR、某些 GC 退化等已确认 | `COMPLETED_AS_GATE`：价值的非退化和解释性是算法实验准入条件，不独立构成新经济价值理论 | 何种实际买方任务使跨统计分量交互有意义？竞争：任务依赖信息价值、决策理论 | `IDEA03_shared_lineage_cost/IDEA03_2A_2F_LATEST_PROGRESS_20261119.md`；`experiments/IDEA03_stage0_fidelity_freeze_20261113/` |
| **03-2B/2D 来源结构与表示选择**：E/B/H 星形、TPC-H Q9 非星形 | E/B/H 超图按企业可分解，incidence/primal treewidth 恒为 1/2；N=10–64 的精确基线相合（E/P）。4096 个星形重连候选归为 12 个非同构代表；共享增多对不同表示给出相反规模方向（E） | 原“四格额外成本”未稳定出现；当前星形族太容易，2D 作为 2B 的局部观察收束。Q9 官方电路与 VE 方向相反；一处数值失败，不能说所有算法都轻松或都困难 | 哪些结构参数决定表示优势转换？竞争：知识编译、变量消去、模型计数、LExaShap | `IDEA03_shared_lineage_cost/experiments/IDEA03_2_joint_structure_v2/PREVIOUS_EXPLORATION_DIAGNOSIS.md`；`IDEA03_stage2B0_ordered_structure_gate_v1/05_STAGE2B_DECISION.md`；`IDEA03_stage3B1_q9_nonstar_cost_gate_v1/06_STAGE3B2_GATE_DECISION.md` |
| **03-2C/2F 多输出及多 G 复用** | 完全相同 Boolean 分量缓存、共享 ROADD 和 warm reuse 已有精确性/局部成本证据（E）；SQL 到多输出共享表示的冷启动整体收益及不同 G 的部分共享尚未完成（D） | 保留为计算研究候选；不能把“相同分量可缓存”包装成未知理论或完成的 2F 实验 | 多任务计算的哪些中间量可共享且保持同一游戏的全部玩家 Shapley？竞争：LMFAO、F-IVM、DBSP、模型计数 | `IDEA03_shared_lineage_cost/IDEA03_2A_2F_LATEST_PROGRESS_20261119.md`；`experiments/IDEA03_2_shared_compilation_tpch_v1/08_NEXT_RESEARCH_JUDGMENT.md` |
| **03-2E 负贡献与固定收入** | 某些比较/比例价值下负边际和负 Shapley 已核验（E/P） | 支付模型未启动（D）；贡献归因、非负支付、预算平衡与参与约束是不同规范问题 | 若买方任务价值可能下降，实际合同如何处理负贡献与参与？竞争：Shapley 公理、合作社激励机制、不完全博弈 | `IDEA03_shared_lineage_cost/IDEA03_2A_2F_LATEST_PROGRESS_20261119.md` |
| **04 GNN 摊销近似**：TPC-H 游戏和 RPV-GNN | 1,000 个 SF0.1 游戏、200 个 SF1 游戏已评估；移除图边时组合 OOD Share-L1 从 0.1086 升至 0.1768；MC-1024 仍更准（E） | 是同一来源模式的摊销近似；外部零样本没有稳定优势。代码只有正向边，不能称玩家隐藏状态通过两层消息传递接收下游 witness（E）；数据 lineage 快照待补 | 来源表示与推断的边界是方法论问题，经济研究问题尚未形成；竞争：MC、控制变量、FastSHAP 等 | `IDEA04_gnn_amortized_estimation/materials/status/RESULTS_FINAL_EXPERIMENTS.md`；`IDEA04_gnn_amortized_estimation/README.md` |
| **05 玩家粒度及 owner** | GNN 冻结 JSONL 有玩家—事实映射字段与生成规则（E）；独立每游戏物理事实映射 CSV 及对不同粒度的受控精确比较未完成（D） | 订单与订单行有外键不能推出同一玩家；不能把记录 Shapley 求和当成 owner 游戏 Shapley | 技术记录、控制者和经济收益主体何时可合并？竞争：Owen、Faithful Group Shapley、2D-Shapley | `IDEA05_player_granularity/README.md`；`IDEA04_gnn_amortized_estimation/README.md` |
| **06 多机构受限汇总**：机构级隐藏数据资产、可见视图 | W1/W2 同单机构与满联盟统计、不同机构 Shapley；114 个相容小世界给出每机构严格区间 `[1,2]`（C/E）；少量附加统计可能先识别特定机构（C/E） | 数学分离成立；受控汇总访问有官方业务依据（B），按此方式实际分账的合同未核实（D）。若价值只定义在可见视图，隐藏数据贡献缺口消失 | 产品可交付时，目标贡献的最小可审计统计证书是什么？竞争：query determinacy、不完备合作博弈、主动联盟值询问、MPC | `research/IDEA06_restricted_aggregate_identifiability/results/minimal_identifiability_results.json`；`03_MINIMAL_COUNTEREXAMPLES_AND_ORACLES.md`；`05_DECISION_REPORT.md` |
| **RISK-01 保险完整产品**：PERILS 风格暴露/损失 | V1 Python/SQL 复核；4 个地区×2 险种的合成机构暴露外推秩 2（E），来源是共同尺度公式而非真实行业风险低秩（P）；“报表变而评分不变”是有条件的代数命题，未做真实买方模型校验（P/D）。同覆盖率下比率抵消是条件式恒等式（P） | 官方确认行业基准与模型校验用途（B）；机构级事件损失与买方决策/合同证据不足。四轮报告已止于统计作用与经济作用的门槛，暂停继续加风险公式 | 买方什么时候把统计差异转成可观察的决策改善？竞争：适当评分、信息价值、统计充分性、不完全博弈 | `research/IDEA_RISK_01_insurance_summary_value/verification_20261127/`；`IDEA_RISK01_ROUND1_TASK_INFORMATION_AUDIT_CN.md`；`IDEA_RISK01_ROUND4_ECONOMIC_CONTRIBUTION_GATE_CN.md` |

## 3. 不能被“原选题收束”掩盖的负面结果

1. **IDEA-03**：四格成本交互在 N=20 的三个独立实例两正一负，且每格只计时一次；N=24 的四格共同触发结构状态上限。随后诊断显示星形分量可分解、价值只使用 35 坐标中的 2 个、H3-S6 在 G 之前形成全局状态，故不以“再加样本/玩家”修补原命题。见上述 RQ3 判断及诊断；当前有结构性解释，也有计时证据不足，两者可以同时成立。
2. **IDEA-02**：ProvSQL C2 是环境阻塞，LExaShap 91 项是具体运行异常，M3 未执行；都不能列为“算法被否定”。见 `IDEA02_exact_shapley_methods/README.md`。
3. **IDEA-04**：关系边有预测作用，但这不能支持玩家通过当前正向消息图接收全部下游来源；MC-1024 精度领先。见 `RESULTS_FINAL_EXPERIMENTS.md` 和 IDEA-04 README。
4. **IDEA-06**：反例说明可见结果不足以识别隐藏资产贡献；如果买方合同只购买视图、或允许完整联盟 oracle，问题会改变或消失。见 `research/IDEA06_restricted_aggregate_identifiability/05_DECISION_REPORT.md`。
5. **RISK-01**：真实业务用途已被官方支持，但 V1 机构、地点、市场代理属于合成/反向校准；不能凭秩 2 或总损失/比率差异声称经济贡献差异。见 RISK 第一、四轮报告。

## 4. 当前证据缺口

- 真实买方对整份统计产品采取什么行动、依据何种预先规则，以及独立结果如何评价：未形成可重复的使用证据。
- 机构出售的是隐藏数据资产、受控查询权，还是固定视图；收入 `R` 的毛/净口径、退出权与贡献结算规则：缺真实合同或制度材料。
- IDEA-05 的独立玩家—物理事实清单、IDEA-04 训练输入 hash 与代码版本快照：待补。
- 原文证据：Owen 1977 正文仍缺；部分 mono/dual 版本及顶刊正式发表版需要版本复核。不能把 `SCAN_AND_DEEP_COMPLETE_DRAFT` 或档案中的作者局限自动记为研究者已验收。
