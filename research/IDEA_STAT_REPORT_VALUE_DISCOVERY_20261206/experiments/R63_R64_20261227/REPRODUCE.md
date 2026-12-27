# 复算说明与证据分级
全部命令从独立实验包根目录运行。档案仓库保留文字、配置、各阶段小型结果和文件指纹。原始 Olist 压缩包需从 [Kaggle 官方页](https://www.kaggle.com/olistbr/brazilian-ecommerce)取得，输入版本见 R64-2C 报告。环境 Python 3.12.16，SQLite 3.55.0，NumPy 2.3.5，pandas 2.2.3，SciPy 1.17.0。将 DATA 指向压缩包绝对路径。原始交易与外部源码未进入 GitHub。压缩 CSV 重跑可能因时间戳导致二进制散列变化，应比较解压内容。

```bash
export DATA=/path/to/olist.zip
(cd R63-B3 && python check.py)
(cd R63-C4 && python check.py)
(cd R64-2 && python theory.py && python run.py "$DATA" && python summarize.py)
(cd R64-2B && python build.py ../R64-2/results)
(cd R64-2C && python run.py "$DATA" ../R64-2B/assignment.csv.gz && python audit.py "$DATA" && python extra.py)
```

| 轮次、状态 | 检验对象和边界 | 小型证据 |
|---|---|---|
| B3 已完成 | 嵌套网络、确定性合同，七个成本点复算 | [输出](evidence/B3.txt) |
| C1、C2、C3 已完成 | 固定贡献、信息凹化、有限加价。C3 程序覆盖 h=0 的 C2 情形 | [前序报告](R63-C3_R64-2.md) |
| C4 已完成 | 一般条件证明及有限 LP 松弛，65 个利润核验和 23 个授权严格差异核验。模型金额不来自 Olist | [利润](evidence/checks.csv)、[供数](evidence/supply.csv) |
| R64-1 已完成 | 三个平台公开方法核对，未验证真实客户合同 | [制度记录](README.md) |
| R64-2 已完成 | 12 月滚动订单任务、两窗口三门槛，报告误差不等于收入 | [汇总](evidence/previous.txt) |
| R64-2B 已完成 | 种子 63，配对角色对照，未运行自主均衡 | [角色数](evidence/months.csv) |
| R64-2C 已完成 | 六表四授权，角色与控制权构造，独立重建和阈值复核 | [生产](evidence/production.txt)、[交叉差](evidence/cross.csv)、[独立重建](evidence/audit.txt)、[模拟汇总](evidence/expected.csv)、[门槛对照](evidence/sensitivity.txt) |
| 多企业内生参与与自然语言评价 仅设计 | 没有将前述技术对照当作真实交易或模型调用 | 待后续 |

运行历史摘要在随包 reports 中。R64-2C 的月份 CSV 含内部计算的全部候选组，release 表示发布资格。mixed 中 only_seller 是仅两项候选中的卖家保留，only_route 同理，其余所有人保持授权。withdrawals 针对组内出现过的主体。模拟按月重抽，相同 rep 组成一个年度重复。log 中 unique 为真实进入至少一个窗口的订单数。明细对照优先读报告中的分母与时间条件。
