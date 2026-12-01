# 聚合来源理论证据表

|主题|原文位置|结论|当前关系|
|---|---:|---|---|
|tuple-level provenance 的局限|p.1–3|聚合值的来源不能只标注输出 tuple|解释为何 COUNT/SUM 需要值级来源|
|K-semimodule / tensor product|p.3–8|把聚合值和来源表达一起表示|为联合统计状态提供代数参考|
|set/bag compatibility|p.8–11|幂等聚合与 set、非幂等聚合与 bag 的兼容条件不同|直接对应 COUNT(*) 与 DISTINCT 的语义分离|
|homomorphism commutation|p.11–14|满足条件时可先做来源计算再映射到具体代数|不等于能直接算 Shapley|
|聚合后比较和进一步操作|p.14–17|形式化比较可能需要额外 provenance token/约束|对应 HAVING、比例和门槛的状态扩展|
