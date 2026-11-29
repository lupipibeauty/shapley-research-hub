# 从第二轮核验到 GitHub 科研工作流（迁移草案）

> 历史迁移快照：本文的“尚未创建 GitHub 仓库”描述仅适用于当时。当前入口请先读 `RESEARCH_STATUS.md`、`RESEARCH_MAP.md`，保险方向另见 `research/IDEA_RISK_01_insurance_summary_value/README.md`。

> 状态：待用户审核；尚未在真实 GitHub 创建仓库、Issues、分支或 Pull Requests，也未重跑任何实验。

## 核心结论
- 第二轮核验完成了 Git 历史、GNN 玩家映射、消息方向、P3 子任务身份、M3 身份和 LExaShap 失败分类等核对。
- 原项目未找到可恢复的 Git 历史，因此以后只能从**新基线**开始 Git 版本历史。过去实验应以原始代码路径、运行配置、日志、哈希和本次审计材料说明来源。
- 本仓库起步只建立**研究目录与文档规范**。不得自动搬动整个 Windows 工作区、上传大文件或批量创建 62 个 Issues。

## 阅读顺序
1. `RESEARCH_STATUS.md` 了解总目标和五个候选研究方向。
2. `research/ROUND2_FACTS.md` 了解哪些核验已解决、哪些仍缺证据。
3. `research/IDEAS.md` 了解每个研究问题的真实状态。
4. `research/experiment_index_round1.csv` 查找已登记 62 项历史任务，注意第一轮判断仍有需按第二轮纠正之处。
5. `docs/GITHUB_MIGRATION_PLAN.md` 查看迁移步骤和停止门禁。
6. `docs/CODEX_STAGE3_TASK.md` 给 Codex 作为下一步执行指令。先干运行环境检查与本地准备，不自行联网、建仓或修改历史。

## 术语
- 研究系列：历史工作的分类，如精确求解、作者复现、学习式估算。
- Idea：值得长期追问的研究问题，可以关联多个历史系列与实验。
- Issue：记录一个问题或一项有验收标准的工作；可有父子层级。
- Git 分支：短期独立代码变更，不应当作为 Idea 唯一的身份或长期状态。
- Run：一次实际执行；必须有输入、配置、日志、结果和结论，并且不得覆盖。
