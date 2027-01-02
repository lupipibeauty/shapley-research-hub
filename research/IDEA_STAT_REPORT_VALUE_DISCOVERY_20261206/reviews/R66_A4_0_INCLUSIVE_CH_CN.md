# R66-A4-0 第五篇 Inclusive Cognitive Hierarchy
Koriyama & Ozkes (2021), JEBO 186:458–480, DOI 10.1016/j.jebo.2021.04.016.
正式版核验摘要及章节摘录：https://www.sciencedirect.com/science/article/pii/S0167268121001578
详细模型、实验表格依据2018工作论文：https://www.amse-aixmarseille.fr/en/file/722/download?token=6d8-DKGq
## 理论
ICH截断层级分布至自身k而非k−1；同层最佳反应需要固定点。原文对渐近扩张的最佳反应分析显示L/CH偏差发散而ICH有界；非扩张条件下均有界。理论适用范围以原文条件为准，不直接推广至离散异质授权。
## 实验
2018版§3–4：140人7场，每人4阶段各15轮；群体规模5/9/19，收益500:500或900:200。表2 L/CH/ICH最大对数似然：n5 −415.3/−366.4/−190.7；n9 −416.3/−334.3/−210.6；n19 −414.8/−338/−210.7。K=2截断，τ不能解释为实际平均推理层数；事后问卷无激励。正式版完整表格及证明未逐项核验。
## 自有理论工具
独立同伴贡献概率下，∂G_i/∂p_j=E[H_ji(S)]，H_ji=d_i(S+j)−d_i(S)。平滑最佳反应F_i=logistic(γ_iG_i)时，∂F_i/∂p_j=γ_iF_i(1−F_i)E[H_ji]。局部固定点谱半径小于1为光滑同步迭代局部稳定充分条件。成熟数学工具，不是LLM行为证明；生产互补不必然导致策略互补。
## 实验迁移
复用R66-5AB身份披露/相同模型/显式预测处理；CH、ICH、BNE为候选基准，不预设真实LLM采用任何一种。区分配置披露、实际推理能力及信念准确性。暂停扩展认知层级模型。
第四篇Stepwise Thinking in Strategic Games with Incomplete Information仅摘要审查，全文待取得。
下一步转向信息改善与市场效率竞争理论，优先 Angeletos & Pavan (2007) Efficient Use of Information and Social Value of Information。无付费调用。