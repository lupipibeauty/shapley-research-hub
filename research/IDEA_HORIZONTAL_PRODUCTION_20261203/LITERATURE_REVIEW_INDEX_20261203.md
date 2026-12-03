# 文献同步及外审阅读索引（2026-12-03）
基线实验提交：4e4afa8b190950418dbe274ba1b53f089cf56b35。保留原 LITERATURE_AUDIT_CN.md、BIBLIOGRAPHY.bib、BIBLIOGRAPHIC_CORRECTIONS.md，不改历史实验。统一书目 BIBLIOGRAPHY_REVIEW_20261203.bib 共26条，12条原记录合并5条既有修正（含键名变化），另补14条。部分原条目的缩写作者仍待完整核对，不称全部元数据终审。新增书目仅为当前方向的增量，不代表全库去重或新发现14篇。
## A. 后续实验实际使用、但原12条书目遗漏的7篇
| 文献 | 实验关联 | 证据等级与外审任务 | 原文入口 |
|---|---|---|---|
| Luo et al. 2022 | R4-A/B2 | 已有假设1及定理1数学核验；官方程序未复现；检查独立效用与扩展的边界 | https://www.vldb.org/pvldb/vol15/p2761-luo.pdf |
| Luo et al. 2024 | R4-A/B2 | 门槛游戏归约及精确结果已核验；官方算法未运行；比较表示/运行成本 | https://doi.org/10.1145/3639311 |
| Grabisch & Roubens 1999 | R4-B | 交互指数原理论；原文完整定理审计待做 | https://ideas.repec.org/a/spr/jogath/v28y1999i4p547-565.html |
| Chen & Waggoner 2016 | R4-B | 信息替代与互补；须在同一任务下区分生产游戏与信息价值 | https://arxiv.org/abs/1703.08636 |
| Guardiola & Meca 2026 | R4-B2 | 单一否决者及核心分配强竞争；不能由标题断定完全覆盖 | https://doi.org/10.1007/s00182-026-00987-1 |
| van den Brink 2017 | R4-B2 | 许可结构综述；检查公共角色、替代来源及超图与许可游戏的区别 | https://doi.org/10.1007/s11750-017-0440-9 |
| van den Brink 1997 | R4-B2 | 析取许可价值；检验多来源替代下的归约 | https://ideas.repec.org/a/spr/jogath/v26y1997i1p27-43.html |
## B. 新增/重新纳入的7篇阅读候选（未做同题全文审计）
| 文献 | 为什么需要 | 原文入口 |
|---|---|---|
| Muto et al. 1988 | Big Boss 游戏原始类别，不能只读2026拓展 | https://www.jstage.jst.go.jp/article/economics1986/39/4/39_4_303/_article/-char/en |
| Deville & Särndal 1992 | 校准权重满足总体辅助变量约束；R4-C成熟基线 | https://doi.org/10.1080/01621459.1992.10475217 |
| Little 1993 | 后分层估计与不确定性；R4-C成熟基线 | https://doi.org/10.1080/01621459.1993.10476368 |
| D'Orazio et al. 2006 | 统计匹配、条件独立与联合分布不可识别 | https://doi.org/10.1002/0470023554 |
| Li et al. 2018 DANCE | 已研究面向相关分析的JOIN采购、质量和成本；R4-D/采购强竞争 | https://doi.org/10.14778/3297753.3297757 |
| Ai et al. 2025 | 历史主线已参考；数据生产的工具价值、任务与先验信息 | https://proceedings.mlr.press/v267/ai25c.html |
| Dawande et al. 2023 | 历史主线已参考；供给质量、收入分配、联盟稳定；与固定收入不同 | https://doi.org/10.1111/poms.13995 |
上述新增定位通过作者主页、期刊页面、机构出版记录或书目页核对；未声称原文逐页精读、算法复现或PDF已归档。本次未上传第三方PDF，不包含整个历史文献总库。后续外审应优先引用原文定理与假设，并记录没有获取全文的条目。Hall/运输可行性、凸包、线性规划是标准数学基础，不计为独立创新。另检查统计匹配的可识别性、信息比较、数据库来源及统计估计的现有方法，避免把通用数学性质误认作管理创新。
