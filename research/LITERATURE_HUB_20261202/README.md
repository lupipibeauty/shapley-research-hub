# 文献库、精读证据与研究问题总入口

更新：2026-12-02。本目录是上传到 GitHub 的**检索与证据入口**。书目收录、精读草稿、原文核验和已成立研究结论是不同状态；表中的数量不得相加。本仓库为私人研究档案，原始 PDF、Zotero 附件、DeepSeek 切片缓存和第三方代码继续保存在原工作区或官方来源。

## 先按需求阅读

| 目的 | 入口 | 证据边界 |
|---|---|---|
| 查全部 Zotero 导出条目 | [942 条元数据](BIBLIOGRAPHY_RECORDS_METADATA.csv)；[600 个题名组快照](ZOTERO_TITLE_GROUPS_SNAPSHOT.csv) | 942 是导出记录数，600 是题名规范化结果；未完成 DOI/版本级全库合并。元数据导出删去摘要、附件路径和个人字段。 |
| 查以前整理的文献 | [174 行工作簿整理记录](WORKBOOK_LITERATURE_NOTES_UNVERIFIED.csv) | 排除了 1 行虚构示例；其中 1 个重复题名，得到 173 个题名组。“创新点”“局限性”是原工作簿整理文字，未经原文逐条核验。 |
| 读 Research Lab 精读 | [47 组主档案索引](DOSSIER_INDEX.csv)及[dossiers/](dossiers/) | 保存主精读、模型、定理和证据审计的小型文本，不含 PDF/切片。`NO_CONFIRMED_ACCEPTANCE` 不等于研究者逐页验收。 |
| 读已有全库范围图 | [57 项文献范围矩阵](../IDEA03_literature_limitation_atlas_v1/03_ORIGINAL_SCOPE_BOUNDARY_MATRIX.csv)及[范围说明](../IDEA03_literature_limitation_atlas_v1/01_CORPUS_SCOPE_AND_EVIDENCE_STATUS.md) | 57 是项目文献实体，不是新增 57 篇；其中包含 47 组主档案及其他审计层。 |
| 快速看作者局限 | [作者明确局限](../IDEA03_literature_limitation_atlas_v1/02_AUTHOR_EXPLICIT_LIMITATIONS.md)、[31 篇补提取表](../IDEA03_literature_limitation_atlas_v1/07_AUTHOR_EXPLICIT_EXTRACTION_BATCH1.csv)、[12 月证据台账](../LITERATURE_LIMITATIONS_REAUDIT_20261202/LITERATURE_LIMITATION_EVIDENCE_REGISTER.md) | `L0` 必须有原文位置。其余见下方等级。 |
| 查理论成熟度和不同方向 | [六层成熟度](../IDEA03_literature_limitation_atlas_v1/04_RESEARCH_MATURITY_DASHBOARD.md)、[跨论文张力](../IDEA03_literature_limitation_atlas_v1/CROSS_PAPER_THEORY_TENSIONS.md)、[研究者想法来源](../IDEA03_literature_limitation_atlas_v1/IDEA_PROVENANCE_LEDGER.md) | 张力和种子不等于创新。 |
| 查最新原文核验 | [Ai G1](../IDEA_C1_Ai2025_G1_20261202/)、[Dawande G1](../RESEARCH_PROBLEM_REDISCOVERY_20261202/G1_DAWANDE2023_THEOREM_AND_ECONOMIC_MODEL_AUDIT_CN.md)、[六篇增量图谱](../LITERATURE_INCREMENT_20261202/LITERATURE_LIMITATION_AND_THEOREM_ATLAS_ADDENDUM.md) | 六篇中 N06 的期刊全文版本尚未核验，不能把旧会议定理号写成期刊定理号。 |
| 查选题现状 | [定位卡](RESEARCH_CANDIDATE_MAP.md)、[历史证据矩阵](../RESEARCH_PROBLEM_REDISCOVERY_20261202/IDEA_RESEARCH_EVIDENCE_AND_PHENOMENA_MATRIX.md)、[研究问题回溯](../RESEARCH_PROBLEM_REDISCOVERY_20261202/RESEARCH_PROBLEM_REDISCOVERY_REPORT_CN.md) | C1–C4 均为候选，尚无已宣布创新点。 |

旧批次的 [11 篇 READ-C1/C2/B1 首轮档案](../reading_2026_11_BC/) 状态为 `DOSSIER_FIRST_PASS`；理论补充 [5 组](../IDEA03_theory_extension_deepread_v2/)与[故事审计](../IDEA03_story_literature_deepread_v1/)也已在仓库。它们同 Research Lab 有大量重叠。`SCAN_AND_DEEP_COMPLETE_DRAFT` 只是机器处理状态，不是验收状态。

## 局限与创新判断的分层

- **L0**：作者原文明确写出的局限或后续工作，需页码、章节和版本。
- **L1**：定理、模型、输入或观察条件带来的适用范围；不能把“证明没覆盖”写成“结论失效”。
- **L2**：实验、数据或代码没有检验的条件。
- **L3**：跨文献或与本项目结果比较形成的研究者疑问。
- **E0**：原文、正式版本或附录不足，暂不能核验。

本项目**目前没有经过同题最强竞争、真实任务与原始证据全部检验而可直接宣称的创新点**。工作簿“创新点”栏指原记录对各篇论文贡献的整理或读者想法，绝非本项目已证明的新颖性。首先看原文研究对象和 L0，再看 L1/L2，最后才映射本项目的候选问题。

## 增量与版本记录

这次新增[6 篇优先核验＋8 篇候选](../LITERATURE_INCREMENT_20261202/NEW_PAPERS_VERIFIED_AND_DEDUPED.csv)；[15 篇已收录强竞争](EXISTING_STRONG_PRIORS.csv)不重复导入。候选与历史材料的关系见[最新定位变化](../LITERATURE_INCREMENT_20261202/RESEARCH_POSITIONING_FROM_NEW_LITERATURE_CN.md)。本次只归档书目元数据、工作簿整理、精读文本和证据摘要，未向 Zotero 写入新条目，也未重新运行实验。

原始 ZIP 与 BibTeX 的 SHA-256、条目口径和导出数量见[构建清单](BUILD_MANIFEST.json)。GitHub 快照中的 `<SOURCE_WORKSPACE>`、`<ARCHIVE_REPO>`、`<USER_HOME>` 是去标识化占位符；绝对路径不能直接点击。要做原文级复核，请使用 DOI/官方链接和 `source.json` 的版本、PDF 哈希，再回本地 Zotero 或原项目核对。
