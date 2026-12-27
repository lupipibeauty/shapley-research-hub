# R65-1 与 R65-2　退出后可生产的统计报告与双重身份
2026-12-27。沿用 [V0.9](../../BASE_MODEL_V0.9_CN.md) 和 [研究约束](../../RESEARCH_GUARDRAILS_V1.4_CN.md)。主问题是平台怎样在企业授权前评价报告价值，进而改变统计生产。

1. [R65-1.md](R65-1.md) 从共同退出价值出发求解单一关键授权者的最优采购。成本区间见 [bands.csv](evidence/bands.csv)，松弛见 [robust.csv](evidence/robust.csv)，实际分组与反事实授权见 [path.txt](evidence/path.txt)。
2. [R65-2.md](R65-2.md) 将同一备用生产路径转换为不同私有价值。平均退出价值相同仍可产生相反福利效应。见 [等均值核验](evidence/balanced.csv)、[合同](evidence/contracts.csv)、[信号](evidence/signals.csv) 和 [真实底表核验](evidence/structural.txt)。均为条件结论。合同金额是模型量。
3. [Pilot.md](Pilot.md) 是企业受托评价诊断。现有模板可由[普通规则](evidence/rule.txt)完全解出。未调用大模型。后续检验未见表述和账本重叠识别，先以相同计算器隔离语言理解的影响。

## 复核
独立复算包 R65-1.zip 和 R65-2.zip 内各有 README.md。Python 3.12，numpy、scipy、pandas。第一轮依次运行 python solve.py、python robust.py、python path.py inputs inputs/before.csv.gz inputs/assignment.csv.gz。第二轮依次运行 python audit.py、python disclosure.py、python structural.py inputs、python pilot.py、python rule.py > pilot/rule.jsonl、python score.py pilot/rule.jsonl。原始订单和代码均在仓库外。真实分组来自 R64-2C，授权备用为构造。joint=1 表示合并。qmin、qmax 代表最优完整交付率范围。wmin、wmax 为福利范围。

R65-3 需要检验可核验的条件支付和信号可见权限。R65-4 再与强传统机制及文献统一比较。尚未确认新颖性或大模型必要性。
