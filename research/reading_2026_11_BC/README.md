# 本批次文件定位与状态说明

本目录当前的 `papers/` 是**第一轮导航卡/审计卡**，用于记录已定位 PDF、原文摘要翻译、跨论文边界和待核验点；它们不是 Luo 样本意义上的“完整精读档案”，不得被引用为全文已精读，也不得作为知识库或比较结论的证据。

## 正式精读档案的唯一模板

模板位于：

`<SOURCE_WORKSPACE>\tmp\researchlab_v2\workspace\deepread\精读模式模板_Luo样本.md`

此前 35 篇正式 v2 档案位于：

`<SOURCE_WORKSPACE>\tmp\researchlab_v2\workspace\deepread\<论文目录>\精读档案_v2.md`

每篇正式 dossier 必须同时具有：

```text
<paper_dossier>/
├─ source.json
├─ model_spec.md
├─ theorem_atlas.md
├─ algorithm_reconstruction.md
├─ experiment_matrix.csv
├─ 证据审计结果.md
└─ 精读档案_v2.md
```

`精读档案_v2.md` 必须完整叙述版本、研究问题、模型与假设、定理/证明/算法、实验、与本项目的关系，以及局限与证据状态；专题文件不能取代它。

## 切片与跨论文比较的关系

- `workspace/deepread_read_c1c2b1/<paper_id>/<pdf_sha256>/scan/`、`deep/`：DeepSeek 和本地抽取的**底层切片证据**，不是最终笔记。
- `workspace/deepread/<paper_dossier>/`：经原文页码复核后的**正式逐篇精读档案**。
- `research/reading_2026_11_BC/`：本轮队列、覆盖矩阵、研究问题和候选 Idea 审计；只在逐篇 dossier 完成后汇总，不替代逐篇档案。

本批次六篇尚未达到 `FULL_*_TEXT_AUDITED` 状态。下一步应先逐篇按 Luo 模板完成正式 dossier，再更新跨论文矩阵和候选 Idea。

长期门禁见：`tmp/researchlab_v2/workspace/deepread/00_长期精读与知识库入库标准.md`。
