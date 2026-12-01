# Kara 2024 算法/归约复现路线

## A. Boolean Shapley 到计数

1. 固定 Boolean lineage/function φ 与变量玩家集合。
2. 对焦点变量 i 构造 φ|i=1 和 φ|i=0。
3. 对 k=0,…,n−1 计算两个函数的 k-model count。
4. 乘以 Shapley 权重并求和得到 i 的支付。
5. 若需要从普通 model count 反推固定大小计数，按变量 OR-substitution 生成 n+1 个复制实例，解 Vandermonde 线性系统（引理 3.3）。

## B. 电路路线

先把 lineage 编译为 deterministic/decomposable circuit（如 OBDD 或 d-DNNF），再在每个 OR-substituted 变体上执行模型计数。论文只证明多项式可行性；工程复现需记录：来源构造、编译时间、节点数、边数、计数时间、所有玩家总时间和峰值内存。

## C. CQ 路线

将 endogenous 关系按 query stretching 增加唯一属性，使 lineage 的 OR-substitution 与 stretching lineage 可双向变换。对 self-join-free CQ，先核对 hierarchical 条件，再选择 tractable 或 hardness 分支。当前项目必须额外记录：逻辑记录包是否绑定多个物理事实、Basic/OptionalAttribute 是否共享玩家、COUNT(*) 与 DISTINCT 是否改变 Boolean 目标。

## 不得做的错误适配

- 不能先枚举 4096 个联盟支付，再反向构造 Boolean 输入并宣称算法加速。
- 不能把 V1/V2 的数值分数直接当作 Boolean 函数输出。
- 不能把 d-DNNF 对 Boolean lineage 的计数复杂度直接等同于 SQL、JOIN、来源编译和整表评分的端到端复杂度。
