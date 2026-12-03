# 执行说明

## 运行作者原始 J-EXG

本包中的 `author_code/j_exg_original.py` 与 GitHub `code/heterogeneous/j_exg.py` 的 blob SHA 一致。默认配置路径需要按本机环境修改。

当前环境为 pandas 2.x，作者源文件调用了已移除的 `error_bad_lines`、`warn_bad_lines` 参数。`run_r1_author.py` 展示了仅在运行器层处理兼容性的做法，不修改源文件。

## R1 当前覆盖范围

- 已通过 SQLite 生成基础关系表及候选 JOIN 结果。
- 已用作者原始 J-EXG 程序执行预算选择。
- 已用穷举 Oracle 核验小实例。
- 已检查查询结果并集去重。
- 已复现共享成本导致的低价值选择。
- 已在 E5 冻结实例上测试 hash seed 敏感性。

## 尚未完成

- 论文 Algorithm 3 的自动 joinable collection 发现及候选子图生成。
- 原始 IMDB 与 NewRealEstate 数据上的 R2 实验。

本包中的共享成本和 E5 测试用于算法边界审计，不替代原论文 Table 5 复现。
