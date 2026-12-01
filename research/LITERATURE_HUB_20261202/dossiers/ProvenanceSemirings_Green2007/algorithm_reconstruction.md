# Provenance Semirings：方法重建

1. 为每个输入 tuple 分配变量 x_t。
2. 运行带标注的 RA：并用 `+`，连接用 `·`，投影对同一输出 tuple 的证明求和。
3. 得到 N[X] 中的 provenance polynomial；需要具体语义时，用半环同态替换变量并计算。
4. 对递归 Datalog，使用固定点和形式幂级数；All-Trees 判定有限性，Monomial-Coefficient 计算指定单项式系数。

这套流程可用于构造 D1-P 的来源电路，但不能直接输出标准 Shapley。Shapley 仍需在玩家变量层面定义联盟评价。
