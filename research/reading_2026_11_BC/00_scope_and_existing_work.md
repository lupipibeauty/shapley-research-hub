# READ-C1 / READ-C2 / READ-B1：范围与既有工作核对

日期：2026-11-12。状态：第一批六篇原文已定位；本文件只记录既有事实，不修改历史实验。

## 本轮对象与边界

- **READ-C1（IDEA-01）**：买方任务、信息结构、行动与价值/价格的经济定义。
- **READ-C2（IDEA-01）**：真实决策任务如何把信息转化为行动和收益。
- **READ-B1（IDEA-04）**：学习式 Shapley、代理游戏与主动联盟选择；与 SQL 真值/精确算法的可比性。
- 固定收入池 \(R\) 不是联盟价值 \(v(N)\)。只有在规则明确、\(v(N)>0\) 且比例归一化适用时，才讨论 \(x_i=R\phi_i(v)/v(N)\)。

## 已有档案：不得重复包装

| 历史对象 | 已核验事实 | 本轮用途 | 本轮不得做的事 |
|---|---|---|---|
| P3 | 已有物理事实玩家、JOIN/COUNT DISTINCT 与独立真值/算法核对；P3-1B、P3-1C R1/R2/C2 不是同一任务 | 作为显式 SQL 联盟价值与玩家边界的对照 | 不把历史 P3 结果称为新学习式基准 |
| D1-P | 全图—省—市层次、7 节点×5 指标坐标的报告实验材料已归档 | 作为“完整报告”抽象接口 | 不假定其已包含真实买方效用/行动模型 |
| M3 | 审计结论：仅设计阶段；没有 M3 BDD 执行证据 | 作为尚未完成方案 | 不写成已跑实验或成熟竞争算法 |
| IDEA-04 / RPV-GNN | 已有固定来源模式下的摊销贡献估计、正向消息传递、消融/外推/成本结果 | 与 FastSHAP、TN-SHAP-G 的目标和成本账本对照 | 不声称满足 Shapley 全部公理或已证明跨数据库迁移 |
| LExaShap / Abramovich | 有来源编译和 R1/R2 核对；91 个未完成实例中 90 个整数位数限制、1 个 divisor 异常 | 精确 SQL 来源计算的强对照 | 不把未完成实例写成已修复 |

主要证据路径：`IDEA02_exact_shapley_methods/materials/`、`IDEA04_gnn_amortized_estimation/materials/`、`research_audit/20261110_followup/`。

## 本轮 PDF 与精读库核验

已从上传 BibTeX 解析 46 条记录，在独立本地数据库 `tmp/researchlab_v2/Codex_Research_Lab_v2/workspace/knowledge_read_c1c2b1.sqlite` 建立索引。六篇核心文献均定位到 Zotero 的常规 PDF 附件（未以 mono/dual 替代）：Ai 35 页、Abbas–Hazen 14 页、Cui 等 37 页、Elmachtoub–Grigas 46 页、FastSHAP 23 页、TN-SHAP-G 34 页；共 189 页，文本抽取器未报告低文本页。

但部分 PDF 的可复制文本存在字体编码乱码；首批 DeepSeek `scan/deep` 输出只能作为**切片草稿**，所有公式、定理编号、页码、图表与实验结论仍须回到渲染页面核验。尚未核到附录或官方代码的，标记 `APPENDIX_UNVERIFIED` / `CODE_UNVERIFIED`。

## 停损规则

1. 目标、玩家、\(v(S)\)、oracle 或成本口径不能对齐时，标记 `NOT_SAME_TARGET`，不比较数值误差。
2. 没有完整 PDF、页码或原文定位时，不能把摘要/模型草稿升级为理论证据。
3. 本轮不训练新 GNN、不运行大规模 SQL 实验、不创建未审批准 Idea 分支。
