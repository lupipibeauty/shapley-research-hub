# 算法重建

## ExaBan：精确值

输入 query lineage 的正 Boolean 函数，递归编译为 d-tree。对文字/常数叶直接求值；对独立 AND，Banzhaf 相乘并乘以另一子函数的全赋值补集数量，model count 相乘；对独立 OR，使用独立函数的组合公式；对互斥 OR，Banzhaf 和 model count 直接相加。完全 d-tree 上得到每个变量精确 Banzhaf。

## AdaBan：确定性 anytime 区间

不预先完成全部 d-tree，而是边编译边计算区间。正 DNF 叶通过下界函数 L 和上界函数 U 估计 model count 与变量 Banzhaf；每个 d-tree 内部节点按 AND/独立 OR/互斥 OR 规则合并区间。区间只会收缩，达到相对误差条件后可以停止；最坏情况下仍可能指数步。

## IchiBan：排名/top-k

对所有事实维护区间，若某事实上界低于至少 k 个事实下界则丢弃；区间分离后输出精确或近似排名。该算法的输出目标是排名，不是支付向量。

## 复杂度与接口边界

论文的“线性/递归”成本是相对于已构造 d-tree 的大小；d-tree 构造可能因为 Shannon 展开发生指数膨胀。论文代码输入是 Boolean lineage，不是 SQL 原始关系，也不是记录包玩家或非线性整表评分。
