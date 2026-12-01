# F-IVM 算法重建

1. 解析关系查询并选择 variable order。
2. 将查询分解成 factorized view tree。
3. 用 ring 的加法/乘法表示 COUNT、SUM、协方差等 payload。
4. 对插入和删除生成 delta views，从叶到根传播。
5. 共享多个统计量的中间 view，避免分别重算每个聚合。

当前研究若使用 F-IVM，只能作为动态 SQL/统计状态维护基线；必须额外定义玩家增量、联盟状态和 Shapley 更新公式。
