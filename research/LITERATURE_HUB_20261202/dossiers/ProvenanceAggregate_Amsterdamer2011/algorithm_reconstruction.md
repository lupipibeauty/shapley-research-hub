# 算法/表示重建

1. 把输入 tuple 标记为 K-semiring provenance token。
2. 对 JOIN、选择、投影传播乘法、加法和投影语义。
3. 对聚合值使用带来源的 annotated aggregate expression，而不是只给最终 tuple 一个 token。
4. 对 SUM、MIN、MAX 等不同聚合选择相应的 monoid/semimodule。
5. 若聚合结果继续参与比较或连接，保留形式化比较表达式，最后再由具体 homomorphism 解释。

当前项目若采用该路线，必须额外构造记录玩家绑定和 Shapley 边际贡献的计算层；论文自身没有这一步。
