# Standke 与 Kimelfeld（2025）模型专题

## AggCQ

聚合合取查询写作 `A = α ∘ τ ∘ Q`：先执行无自连接 CQ `Q`，再由局部或非局部 value function `τ` 将每个答案映射为数值，最后用聚合函数 `α` 对结果 bag 汇总（p.6–7）。论文主要研究 localized `τ`，即 `τ` 只由某一个关系原子的属性决定，并假设其可在多项式时间计算。

## 玩家与联盟

数据库事实分为 endogenous 与 exogenous；玩家集合是 endogenous facts，联盟价值为 `A(C∪D_x)-A(D_x)`（p.7）。这与当前逻辑记录包玩家不同，除非对事实绑定和联盟等价作额外证明。

## 层次类别

`∃-hierarchical → all-hierarchical → q-hierarchical`，另有更严格的 `sq-hierarchical`。∃-层次只检查存在变量；all-hierarchical 检查所有变量；q-hierarchical 还限制自由变量与存在变量的原子包含关系（p.5–6）。
