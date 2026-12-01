# Kara 2024 定理、证明和适用条件证据表

|位置|结果|证明/技术要点|对本项目的边界|
|---|---|---|---|
|p.5 命题 2.3、式(2)|Shapley 等于固定大小模型计数差的加权和|按前驱联盟大小分组；权重为 \(k!(n-k-1)!/n!\)|要求 Boolean 价值函数与变量玩家语义|
|p.5 命题 2.5|所有变量 Shapley 之和等于 \(φ(1)-φ(0)\)|对式(2)求和后相邻规模项抵消|不能把含负文字/非标准空联盟的支付和误当作 1|
|p.6–7 定理 3.1|Shap(C) ≤P 固定大小计数 \#*C；\#*C ≤P \#C；\#C ≤P Shap(Ĉ)|通过 OR-substitution 和多项式插值/Vandermonde 系统|是函数类问题的 Cook 归约，不等于对任意 SQL 报表已有可运行接口|
|p.7–10 引理 3.2–3.4|三条归约的具体构造|变量替换、空析取、复制变量和 Vandermonde 方程|证明使用的是 Boolean 模型计数 oracle|
|p.11 定理 4.1|确定且可分解电路上的 Shapley 在 FP|OR-substitution 可在 O(|C|+总出现次数) 规模内编译；d-DNNF/OBDD 模型计数可多项式计算|若当前来源电路能编译成此类电路，可作强基线；编译成本必须单独计时|
|p.14–16 定理 5.1|自连接无关的 CQ：hierarchical 时 Shapley 在 FP，非 hierarchical 时 FP#P-hard|stretching 保持层次性；hierarchical lineage 的模型计数可处理；非层次性归约到正二部 DNF 计数|只适用于 Boolean CQ lineage、事实玩家和数据复杂度语境|
|p.14 引理 5.3/5.6|query stretching 与 lineage OR-substitution 可双向多项式变换；stretching 保持 hierarchical|构造新增单独存在的变量并用数据库变换恢复 lineage|不能跳过玩家绑定和 bag/DISTINCT 语义核验|
|p.18–23 附录 A/B|补全命题 2.3、2.5、非层次 CQ 的等价类构造和 stretching 证明|给出计数恒等式、具体数据库构造与多项式变换|附录支持正文定理，但未覆盖当前 V1/V2 实值整表目标|

## 证明审计结论

已从原 PDF 正文 p.4–16 和附录 p.18–23 核对上述关键推导；未核验论文以外的实现代码，也未把其定理外推为 D1-P 的完整报表算法。
