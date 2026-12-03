# 复跑顺序（补充归档说明）

进入 R1_R2，在工作副本运行以下命令。原始源码和确定性变体分开保留；确定性变体只将 list(remaining) 改为 sorted(remaining)。

```bash
python author_code/run_r1_author.py
python author_code/r1_query_union_test.py
python author_code/r1_budget_sweep.py
python author_code/r1_algorithm4_gap.py
python author_code/r1_shared_cost_author.py
python author_code/restore_e5_instances.py
python author_code/r1_e5_hashseed_sweep.py
python author_code/r1_e5_deterministic.py
```

restore_e5_instances.py 是归档时新增的恢复辅助脚本，不是历史实验代码。已在原始 E5 本地脚本上验证可生成与原冻结 JSON 字节一致的27个实例（SHA-256 dee6bb92184dc386556eb0e6a04d5872cfaf38ccf165e765f7de67f4773c0d00）。如果环境中生成值不同，使用原始 ZIP 中的冻结 JSON。保留历史输出，不在原始档案内直接复跑。完整 R1 原始结果、缓存、全部实例和早期独立实现仍由原始 ZIP 保存。
