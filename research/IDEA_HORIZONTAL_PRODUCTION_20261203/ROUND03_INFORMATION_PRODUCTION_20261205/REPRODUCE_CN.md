# 六轮复跑说明

六个原始ZIP逐字节保存（见ARCHIVE_MANIFEST.csv）。下载后解压到同一工作目录；各ZIP内含原始代码、结果与报告。建议将压缩包里的原始结果留作只读备份，另建复跑目录。

- DB_COOP_R1：python run.py（标准库）
- DB_COOP_R2：python run.py（scipy）
- DB_COOP_R3：python run.py（scipy、sqlite3）；已附R2冻结源。
- DSC_R1：OPENBLAS_NUM_THREADS=1 python run.py；再运行benchmark_vector.py（numpy、pandas）。依赖旧的R4C2归档中的两个成员。若没有完整旧ZIP，将DSC_REQUIRED_INPUTS_ONLY.zip复制到六轮解压根目录并命名为R4C2_estimator_policy_20261203.zip。这个文件仅含本轮所需的两个原始成员，非完整R4C2归档，不能代替历史R4C2实验；不要覆盖原文件。
- INFO_PRODUCTION_R1/R2：python run.py（sympy；R2另用标准库sqlite3）。

可直接阅读的报告、代码和较小结果在对应目录，较大CSV保留于原始ZIP，未改写。实验重跑的计时会变化。
