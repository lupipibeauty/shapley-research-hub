# R4 后续实验归档（2026-12-03）

继承 ROUND02_DM 的 R4 统计估计任务，完成 R4-A（独立记录效用表示）、R4-B（生产关系与统计价值关系）、R4-B2（固定记录权重表达机构贡献的结构边界）。本阶段停止继续扩大实验。三轮均为受控实验及数学核验，非已确认创新点。

## 阅读顺序
1. [R4-A 报告](R4A/REPORT_CN.md)
2. [R4-B 报告](R4B/REPORT_CN.md)
3. [R4-B2 报告](R4B2/REPORT_CN.md)

## 完整原始档案
- [R4-A](archives/R4A_Independent_Utility_Coverage.zip)
- [R4-B](archives/R4B_Production_Structure.zip)
- [R4-B2](archives/R4B2_Contribution_Representation.zip)

三个 ZIP 保存原始代码、输入、输出及校验清单。各阶段目录另提供可浏览的关键文件；复现应优先下载完整 ZIP 并按相应报告运行，不能假定浏览目录包含所有依赖。R4-B2 以 R4A_Independent_Utility_Coverage.zip 为输入，该 ZIP 需要与 R4B2 目录同级。

## 判断与边界
- Luo 2022 固定效用分解成立；统计价值不可加，不意味着机构 Shapley 一定不可由固定记录权重表达。
- R4-A 12/12 市场的统计贡献可事后精确匹配。R4-B 的局部交互反转不能视为整体交互反转。
- R4-B2 固定权重的贡献向量位于记录游戏 Shapley 向量的凸包。角色份额约束及二部图运输可行性可解释若干不可表示情形；完全可替代的公共来源组仍可能存在贡献份额偏差。
- R4-B2 原市场路径删减是反事实控制，不是观测到的市场变动。未复现 Luo 官方实现，未完成最强竞争文献全文审计，不宣布新算法、理论创新或真实收入损失。
- 该轮不将采购与收益分配强行合并。后续是否开展 R4-C 另行决定。

## ZIP SHA-256
```
2bf95bd57f8c55deeb2dab75cf22eb8ade24ba3d188c5f3b910bec44e78951ce  R4A_Independent_Utility_Coverage.zip
54ba383a06c622262e2f0596b78c0990a1ff818e45388f58df62cfdae71f3ef2  R4B_Production_Structure.zip
683d8ad82bc0a7e99197592c340465fea2df49ab5ff160fc7524f868b6b9b2bb  R4B2_Contribution_Representation.zip
```
