# P4｜最强前作与三个候选命题的第一轮理论审计

状态：`ORIGINAL_TEXT_CHECKED_WHERE_NOTED`。这是一轮**理论对标**，不宣布创新成立，也不因一般定理出现就关闭保险场景。逐项状态和反例见 [矩阵 CSV](P4_THEOREM_COUNTEREXAMPLE_MATRIX.csv)。

## A. 联盟报告可恢复性

候选命题 A 是：在 P1 关系约束和公开列下，`Q(D_T)` 能否确定 `Q(D_S)`。这**直接属于查询确定性**：Ahmadian–Soloviev–Balliu 2024 [Definition 1，PDF 第 4 页](https://amir-ahmadian.github.io/publications/csf24.pdf)用两数据库在已知查询输出相同而目标输出必须相同来定义确定性，和 P2 使用的判据相同；[Nash–Segoufin–Vianu 2010](https://citeseerx.ist.psu.edu/document?doi=1daf511992a50bba31f9fb777f5c7a6bd80599a6&repid=rep1&type=pdf)已系统研究 view determinacy 与 rewriting。因此 P2 的“存在两个世界”反例是已知理论的一次应用。**剩余空间**只能是明确 P1 保险 SQL、机构分块、外推分母与缺报语义时的结构性条件、可计算证书或业务含义；当前没有证明其超出现有框架。

`D_S⊂D_T` 的原始事实增加，不等于已发布汇总信号形成 Blackwell 次序。即使确定性恢复失败，也无法推断“不如旧联盟有信息”。[Blackwell 1953 原文记录](https://projecteuclid.org/journals/annals-of-mathematical-statistics/volume-24/issue-2/Equivalent-Comparisons-of-Experiments/10.1214/aoms/1177729032.full)的书目已核对，**本地尚未逐页核对其原始证明与定理编号**，故此处仅用标准结论：确定性后处理是充分的 garbling 条件，非必要条件。后续若声称信息非单调，必须另给共同状态、先验与信号生成机制。R2/R3 已对一般信息次序作过审计，本轮不重发明。

## B. 多输出来源与经济信息

[Amsterdamer–Deutch–Tannen 2011 原文，第 1–2 页](https://arxiv.org/pdf/1101.1110)明确处理聚合查询的元组和单元格**值** provenance；因此 JOIN 后同一输入影响多列，并不是新发现。`d=L/E`、全地区严格求和则是函数依赖/代数重建，针对同口径发布列已由 P2 直接说明。来源共用是否使**买方决策价值**互补，不由 provenance 自动回答。[Chen–Waggoner 2017，第 11–12 页 Definition 2.2.2、Examples 2.2.1/2.2.2](https://arxiv.org/pdf/1703.08636)已经在给定先验和决策任务下形式化信息替代与互补，重复信号与 XOR 分别给出相反例子。这里的可能后续问题是：**哪种 P1 SQL 结构和买方诊断任务组合，足以推出特定价值性质**；当前并无此定理，更不能因两个事实经过 JOIN 就说经济互补。

## C. 行业统计对买方风险行动的作用

[PERILS 产品](https://www.perils.org/products/industry-exposure-and-loss-database)及 [RMS 行业与组合损失验证说明，第 49–50 页](https://www.tdi.texas.gov/submissions/rate_submissions/documents/rmsasop.pdf)支持行业数据用于模型验证，也强调行业比较与客户组合验证的差异。RMS 对历史行业损失作为独立验证还给出谨慎意见。 [Gneiting–Raftery 2007，第 2–3 页式 (1) 与 Theorem 1](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf)已覆盖适当评分的一般性质；评分目标必须与真正组合结果相符。 [Ai et al. 2025 官方论文页](https://proceedings.mlr.press/v267/ai25c.html)明确把买方原有信息和决策语境放入数据的工具性价值框架；其**官方英文 PDF 定理与证明本轮仍未逐项核验**，本地中文 `mono` 版只辅助定位定义和命题，不能据摘要说该理论没有覆盖本题。

行业汇总不能唯一分配到买方组合，属于成熟的聚合数据推断和部分识别问题。[Jiang–King–Schmaltz–Tanner 2019 原文，第 1–2 页](https://gking.harvard.edu/files/gking/files/ecological_regression_with_partial_identification.pdf)就用汇总信息得到个体层界，而非直接点识别。P3 的两个地点反例是这种一般现象；当前没有保险专属新界。若后来要给出“行业完整报表足以识别某类组合行动”或有用的紧界，需给出真实业务映射约束、同口径版本与最强 partial identification 比较。未来 `L^B` 的范围不能靠一场历史行业损失直接界定。

## D. 固定收入、机构玩家与算法

一般联盟价值若已定义，Shapley 等合作博弈方法可做归因；`R` 外生已知不能自动给出 `v` 或预算平衡支付公式。IDEA-06 和 R1–R3 已将“完整报告能否确定”“联盟价值能否确定”“机构贡献能否确定”分层；本轮未达到后两者的识别门槛。P3、D1-P、IDEA-03 已分别研究玩家映射、完整 SQL 报表与精确计算，不以本轮换保险故事重命名。强竞争论文的**同目标算法实现适配**不在本轮无实验任务内，尚不能判断算法效率空白。

## E. 当前理论状态

已覆盖：一般 query determinacy 判据、派生输出冗余、一般信息替代/互补定义、适当评分、聚合数据不必点识别、一般决策价值和 Shapley 形式。仍待核实：P1 保险 Q 的真实发布字段与缺失规则；机构来源身份；行业→组合预测映射；多表外推与机构分块组合下是否可形成**有用且不平凡**的结构定理。所有“尚待核实”不是“已有理论必然没有解决”。
