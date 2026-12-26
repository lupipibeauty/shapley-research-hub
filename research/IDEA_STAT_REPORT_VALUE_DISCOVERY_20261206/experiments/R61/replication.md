# 三个经济基准的计算复核

[返回总览](README.md) · [模型与结果](BENCHMARKS_CN.md) · [原输入](../R54_7B/input.json)

在本目录运行 Python 3，依赖 numpy 和 scipy。

```bash
python reproduce.py
python constrained.py
```

第一条命令按历史输入核对 64 种库存下每个参与名单的记录集。由 testbench.py 对连续成本积分，pair.py 筛选只换一笔已知费用的对照，check.py 用 Sobol 点复核。第二条命令求每种库存和企业已有信息条件下，维持基础业务期望利润的最小福利损失。

预期控制台输出为 [results.txt](results.txt) 和 [bound.txt](bound.txt)。本轮使用仓库同值输入独立重跑，两份摘要逐字一致。生成的 states.csv 与 constrained.csv 各有 10,560 行数据，按 F、R、C_ledger 对齐。前两列是费用副本和归区副本的位掩码，低位至高位对应 a2 至 a4，第三列为 C 已知的费用记录。逐情形结果由脚本生成。金额为合成模型单位，非实际市场收入。未重跑 SQL。
