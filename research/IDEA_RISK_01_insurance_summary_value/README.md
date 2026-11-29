# IDEA-RISK-01：保险业多源完整汇总统计产品

本目录保存保险业研究路线的历史交接资料和 2026-11-27 独立核验。研究边界仍为**完整产品整体出售、外生收入 R 已知、独立数据机构为经济玩家**。历史核验与阶段四理论分析分开存放；阶段四没有运行新实验、定义新分配规则或计算 Shapley。

- [阶段四信息结构与经济价值理论总报](stage4_information_structure_20261127/IDEA_RISK01_STAGE4_SYNTHESIS_CN.md)：含历史证据清单、候选关系模式和未运行 SQL、联盟报告可恢复性纸面反例、买方识别及强竞争理论审计。
- [近期进展与实验现象诊断（2026-11-30）](RISK_RECENT_PROGRESS_AND_DIAGNOSIS_20261130.md)：解释 V1 为什么主要测到外推敏感性与低秩，区分数据限制、实验指标错位和理论问题。

- [本轮详细中文报告](IDEA_RISK01_PHASE1_3_REPORT_CN.md)
- [V0.3 研究边界和正式交接](handoff_v03_20261127/IDEA_RISK01_研究对象问题假设边界_V0.3_20261127.md)、[V0.3 文件哈希](handoff_v03_20261127/V03_FILE_SHA256.csv)
- [保险风险决策价值模型核对与新研究问题](RISK_DECISION_MODEL_REVIEW_V04_20261127.md)
- [已归档研究边界](00_SCOPE_AND_ASSUMPTIONS.md)、[原三项实验结论](01_E0B_RESULTS.md)、[原数据标准调查](02_REAL_DATA_AND_STANDARDS.md)、[原执行协议](03_CODEX_EXECUTION_PROTOCOL.md)
- [下载文件、出处、日期与 SHA256](verification_20261127/DOWNLOAD_MANIFEST.csv)
- [官方字段摘录](verification_20261127/OPENFEMA_SELECTED_FIELDS.csv)
- [真实样本概况](verification_20261127/SAMPLE_PROFILE.json)
- [Python 复跑及数值核验](verification_20261127/output_verification.json)
- [DuckDB 原 SQL 复跑核验](verification_20261127/sql_verification.json)
- [原始 V0.3 研究边界](handoff_v03_20261127/IDEA_RISK01_研究对象问题假设边界_V0.3_20261127.md)
- [既有实验结果表](verification_20261127/experiment/RESULTS.json)、[T1 逐格数据](verification_20261127/experiment/T1_leave_one_out_coverage.csv)、[T2 公式核验](verification_20261127/experiment/T2_formula_identity.csv)、[T3 记录控制](verification_20261127/experiment/T3_provider_record_exposure_impact.csv)

`handoff_20261127` 是本地输入快照；`verification_20261127` 是隔离的复跑与真实数据下载目录。GitHub 仅同步研究报告、证据索引和小型结果 CSV/JSON；原始合成输入、外部下载数据、运行环境与代码仍留在本地项目。`verification_20261127/uv_cache` 是临时 DuckDB 环境，不属于版本控制材料。
