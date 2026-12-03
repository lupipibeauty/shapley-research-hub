# Round02-DM R1/R2 复现进展包

本包保存作者 J-EXG 源码、R1 执行脚本、SQLite 生成的异质 JOIN 视图、查询并集核验、论文 Algorithm 4 与仓库代码差异测试，以及 R2 原始数据可获得性审计。

主要入口：
- `R1_R2_PROGRESS_REPORT_CN.md`：完整中文报告。
- `source_manifest.json`：作者代码版本与哈希。
- `author_code/j_exg_original.py`：与 GitHub blob 字节级一致的作者 J-EXG 原始脚本。
- `author_code/run_r1_author.py`：R1 原始程序运行入口。
- `author_code/r1_algorithm4_gap.py`：论文伪代码与公开代码差异测试。
- `author_code/r1_query_union_test.py`：多查询结果并集去重核验。
- `author_code/r1_budget_sweep.py`：预算变化及穷举 Oracle 对照。
- `r1_author_synthetic/`：SQL 生成的基础表、JOIN 视图、元数据、查询文件及输出。

注意：R1 验证的是已物化候选 JOIN 视图上的 J-EXG 核心选择阶段。公开仓库没有 Algorithm 3 的自动候选发现实现；R2 原始 IMDB/NewRealEstate 数据未取得，不能标记为完整复现。
