# LExaBan/LExaShap 算法重建

## 1. 来源编译

把 SQL groundings 转成 Boolean lineage。`Lift` 识别 cofactor-equivalent/interchangeable 变量；`LiftedCompile` 在可独立分解时使用 OR/AND 节点，否则进行 Shannon expansion，并将提升信息保存在 d-tree 中（p.5–6）。

## 2. Boolean 梯度

对 d-tree 递推子树的模型计数和相关导数。Theorem 3.6 给出全部变量的 Banzhaf 和 Shapley 复杂度；梯度方法的价值在于共享全玩家计算，而非先求单玩家支付再缓存。

## 3. 聚合扩展

COUNT/SUM 通过 BNP/semimodule 的线性项展开；MIN/MAX 通过可能值集合和计数替换计算。GROUP BY 采用组级扩展。AVG 与任意跨坐标非线性联合评分并未在论文中作为已解决接口。

## 4. 复现验收边界

- R1：先运行论文原始数据/查询，核对 lineage、d-tree、成功率、超时和运行时间。
- R2：以相同记录玩家和相同联盟价值适配 D1-P；不能把已有精确支付反编码成 lineage 输入。
- 必须分开计时：SQL/ProvSQL grounding、来源编译、lifting、d-tree 编译、Shapley 梯度与端到端。
- 若 V1/V2 无法直接进入 semimodule，结论应区分“数学可归约”“源码接口不支持”和“资源不足”。
