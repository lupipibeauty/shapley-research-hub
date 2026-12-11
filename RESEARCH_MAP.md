# 研究方向总图

本仓库按研究方向组织。历史研究线与当前新方向并行保留，不能将不同研究问题的证据混用。

| 方向 | 核心问题 | 主要材料 | 当前状态 |
|---|---|---|---|
| 当前主线：统计报表交易前价值评价 | 统计报表的披露方式、内部结构和买方已有信息如何影响剩余价值、采购和卖方策略 | research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/ | 文献优先、四层路线已制定；无确认创新 |
| IDEA01：报表价值 | 数据库报表中的价值如何定义 | IDEA01_report_value/ | 历史候选账本；与当前主线的对象和价值定义需区分 |
| IDEA02：精确 Shapley | 联盟值、玩家绑定与精确/复现算法 | IDEA02_exact_shapley_methods/ | 已有方法覆盖与语义边界档案 |
| IDEA03：共享谱系成本 | 共享来源是否改变重复计算成本 | IDEA03_shared_lineage_cost/ | 历史实验线；设计与证据分开保存 |
| IDEA04：GNN 摊销估计 | 同一来源模式下能否学习贡献估计 | IDEA04_gnn_amortized_estimation/ | 课程实验已完成，保留方法边界 |
| IDEA05：玩家粒度 | 玩家绑定粒度如何影响价值分配 | IDEA05_player_granularity/ | 候选账本，需以映射证据为准 |

## 当前主线入口

- [统一基础模型 V0.7](research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/BASE_MODEL_V0.7_CN.md)
- [研究转向与场景说明](research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/README_CN.md)
- [R15 四层研究执行方案](research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/reviews/R15_FOUR_LAYER_EXECUTION_PLAN_CN.md)
- [文献精读与场景对照模板](research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/reviews/LITERATURE_REVIEW_TEMPLATE_CN.md)
- [SR001 完整精读报告](research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/reviews/SR001_CN.md)
- [SR005 完整精读报告（含R13/R14及对照卡）](research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/reviews/SR005_CN.md)
- [全部现行精读入口](research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/README.md)

每个方向尽量保持“问题与设计、主要代码、实验结果、证据与限制”四层结构。未执行方案、执行失败和待核实事项不得与已完成实验混在一起。
