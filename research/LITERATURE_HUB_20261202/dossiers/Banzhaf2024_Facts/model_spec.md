# Banzhaf Values for Facts in Query Answering：模型重建

## 1. 输入与玩家

论文研究正关系查询（SPJU/UCQ）的事实归因。内生事实对应 Boolean 变量，外生事实固定为 1。对查询输出元组构造正 Boolean lineage；同一输出的多个 grounding 产生 DNF 子句。Banzhaf 值对除目标变量外的所有 Boolean 赋值求边际差，未归一化定义为

\[
Banzhaf(\varphi,x)=\sum_{Y\subseteq X\setminus\{x\}}[\varphi(Y\cup\{x\})-\varphi(Y)].
\]

论文也说明可除以 \(2^{|X|-1}\) 或所有变量 Banzhaf 总和得到两种常见归一化（PDF pp.2–3）。

## 2. 查询结构

定义 hierarchical CQ：任意两个变量的原子出现集合要么包含、要么被包含、要么不相交；R(X), S(X,Y), T(Y) 是非 hierarchical 例子（PDF p.4）。论文研究自连接自由 CQ/UCQ 的 lineage 和 d-tree 编译，重点是单输出事实 Banzhaf、近似区间与排名。

## 3. 与当前 Shapley 报表的差异

Banzhaf 与 Shapley 的联盟权重不同，Banzhaf 不满足同样的效率性归一化。论文目标是事实—单查询答案，不是逻辑记录包—完整报表价值；不能用 Banzhaf 结果代替当前标准 Shapley 真值，也不能把 Banzhaf 的 d-tree接口直接当 V1/V2 求解器。
