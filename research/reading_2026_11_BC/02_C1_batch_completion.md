# READ-C1 第一批：精读完成状态（2026-11-12）

本批按“原文 PDF → 页码/切片 → 单篇 Luo 式正式 dossier”完成，尚未据此进行跨论文结论合并、创新性判断或知识库正式入库。

| 序号 | 文献 | 正式 dossier | 状态 | 仍需人工复核 |
|---|---|---|---|---|
| C1-01 | Ai (2025), *Instrumental Value of Data Production* | `workspace/deepread/Ai2025_InstrumentalValueDataProduction/` | FIRST_PASS | 公式、图表和必要附录的视觉核对 |
| C1-02 | Abbas & Hazen (2025), *Value of Information* | `workspace/deepread/AbbasHazen2025_ValueInformation/` | FIRST_PASS | 公式、图表和必要附录的视觉核对 |
| C1-03 | Coyle & Manley (2024), *What is the Value of Data?* | `workspace/deepread/CoyleManley2024_ValueData/` | FIRST_PASS | 综述图表/表格的视觉核对 |
| C1-04 | Bergemann, Bonatti & Smolin (2018), *The Design and Price of Information* | `workspace/deepread/BergemannBonattiSmolin2018_DesignPriceInformation/` | PARTIALLY_VERIFIED_FIRST_PASS | §4/§6 特例构造、附录证明和最终 AER 版差异 |
| C1-05 | Ebiele, Bendechache & Brennan (2025), *Quantitative Data Valuation Methods* | `workspace/deepread/EbieleBendechacheBrennan2025_QuantitativeDataValuation/` | PARTIALLY_VERIFIED_FIRST_PASS | Figure 7、Table 8 逐格视觉检查及被引原论文回溯 |

每个 dossier 均含 `source.json`、`model_spec.md`、`theorem_atlas.md`、`algorithm_reconstruction.md`、`experiment_matrix.csv`、`证据审计结果.md` 与 `精读档案_v2.md`。其中综述论文的“算法”栏描述的是综述流程/分类法，而非虚构的估值器。

## 严格未做事项

- 没有把综述里的二手 Shapley 叙述视为被引算法的原始证据；
- 没有把信息定价、买方支付意愿、数据质量、模型性能和 SQL 联盟价值混为同一价值函数；
- 没有因某篇论文出现 Shapley 或 GNN 就写成对当前 RPV-GNN/D1-P 的理论验证；
- 没有运行新的 Shapley/GNN 实验，也没有修改历史实验或 Git 历史。

## 入库门禁

下一步应先对标记为视觉待核的页面做人工图/公式复核，再按 `workspace/knowledge_base/00_知识库入库与比较门禁.md` 形成可追溯知识单元。跨论文覆盖矩阵、READ-C2/READ-B1 的比较和 IDEA 卡审计应在此门禁之后进行。
