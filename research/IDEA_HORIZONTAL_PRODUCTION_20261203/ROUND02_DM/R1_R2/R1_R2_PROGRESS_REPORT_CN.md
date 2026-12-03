# Round02-DM：J-EXG 原始程序复现进展

日期：2026-12-03

## 1. 本轮目标与边界

按研究计划，先复现作者原始 J-EXG 的 R1 核心机制与 R2 原始数据实验，再开展 R3（共享成本边界）和 R4（记录数量价值假设放松）。

本轮已完成 R1 的作者程序核心执行、SQL 视图输入核验、查询结果去重核验及论文伪代码与公开实现的差异审计。R2 已完成数据与代码可获得性核查，尚不能完成原论文数据上的复现。

## 2. 原始代码版本

- Repository: https://github.com/DataAutonomyLab/DM
- Commit: `8e888b80fb3c6d5e29172fcf94cc7b9d113b6e4f`
- J-EXG source: `code/heterogeneous/j_exg.py`
- Git blob SHA: `46e7dddffea86639d92532a10ac47d8e7603b375`
- 本地文件 `author_code/j_exg_original.py` 与该 Git blob 字节级一致。

执行环境为 Python 3.13.5、pandas 2.2.3。作者源程序使用 `error_bad_lines` 和 `warn_bad_lines` 两个已从 pandas 2.x 移除的参数。本轮只在运行器中包装 `pandas.read_csv`，移除这两个兼容性参数；没有修改作者源文件及 J-EXG 选择逻辑。

作者仓库的 `environment.yml` 指定 Python 3.7、NumPy<1.19、Keras 2.3.1、TensorFlow 1.15.5。J-EXG 本身只依赖 pandas 等基础库，不需要加载 J-MLG 的 TensorFlow 模型。

## 3. R1-A：作者 J-EXG 程序核心复现

### 输入构造

用 SQLite 建立四张原始关系表：`A.csv`、`B.csv`、`C.csv`、`D.csv`。通过真实 SQL 等值 JOIN 物化三份候选联合视图：

- `view_ab = A JOIN B`
- `view_cb = C JOIN B`
- `view_db = D JOIN B`

每个视图都提供作者脚本要求的同名 JSON 元数据和 CSV 结果文件。查询文件要求输出 `id, region, loss`，并筛选 `loss` 在 0 至 1000 之间的记录。基础来源价格固定为每个来源 1，避免随机价格影响复现。

### 结果

| 预算 | J-EXG 选择 | 支出 | distinct tuples | 穷举最优值 | 最优值保持率 |
|---:|---|---:|---:|---:|---:|
| 1 | 空集 | 0 | 0 | 0 | 不适用 |
| 2 | AB | 2 | 4 | 4 | 100% |
| 3 | AB、CB | 3 | 7 | 7 | 100% |
| 4 | AB、CB、DB | 4 | 9 | 9 | 100% |

预算为3时，A、B、C 三个基础来源只支付一次，其中 B 被 AB 和 CB 共同使用。J-EXG 正确计算了共享基础来源的增量成本，并与全部候选视图子集穷举得到相同结果。

这证明作者脚本的候选视图评价及共享成本贪心部分在该 SQL 测试中可以正确运行。该结果不是原论文数据集上的复现，也不代表 J-EXG 在一般实例上都能达到最优。

### 查询结果并集核验

对 `view_ab` 使用两个存在重叠的查询：

- 查询1返回4条记录。
- 查询2返回3条记录。
- 两个查询重叠3条记录。
- 直接相加得到7，但作者代码计算的去重并集为4条，与独立集合运算一致。

因此，脚本的多查询去重逻辑在该实例中通过核验。

## 4. R1-B：论文 Algorithm 4 与公开代码的差异

论文期刊版 Algorithm 4 第19–20行，在贪心过程结束后，还会比较一个预算可行的单一候选产品与贪心集合的价值，并返回价值较高者。

但公开仓库 `code/heterogeneous/j_exg.py` 的 `exact_greedy()` 在贪心结束后直接返回当前贪心集合，没有这一最终单候选比较。

为检验该差异，构造三个互不重叠的候选产品：

| 候选 | 基础来源成本 | distinct tuples | 价值/成本 |
|---|---:|---:|---:|
| AB | 2 | 4 | 2.00 |
| CD | 2 | 4 | 2.00 |
| EFG | 3 | 5 | 1.67 |

预算为3。公开代码的贪心实现选择 AB 或 CD，价值为4；论文伪代码的最终单候选比较会选择 EFG，价值为5。穷举最优值也是5。

这是一项代码与论文伪代码的可复现差异，不应被悄悄修补。后续实验需要同时保留：

1. `J-EXG-Repo`：严格运行公开仓库代码。
2. `J-EXG-Paper`：按论文 Algorithm 4 补上最终单候选比较。

两者分别报告，不混为一个算法版本。

## 4.1 R1-C：将此前的共享成本反例交给作者原始 J-EXG 程序

为避免只用自写算法验证反例，本轮另用 SQLite 生成 H-Lj 与 X-Y 两类候选 JOIN 视图，并直接运行与 GitHub blob 字节级一致的作者 `j_exg.py`。

设公共来源 H 的成本为 `k^2`，每个关联来源 Lj 的成本为1。每个 H-Lj JOIN 产生2条互不重复的记录。另设独立组合 X-Y，成本为 `k+1`，产生3条记录。预算为 `k^2+k`。

| k | J-EXG 原始代码价值 | 全局最优价值 | 价值保持率 |
|---:|---:|---:|---:|
| 2 | 3 | 4 | 75.00% |
| 3 | 3 | 6 | 50.00% |
| 4 | 3 | 8 | 37.50% |
| 5 | 3 | 10 | 30.00% |
| 8 | 3 | 16 | 18.75% |
| 12 | 3 | 24 | 12.50% |
| 20 | 3 | 40 | 7.50% |
| 50 | 3 | 100 | 3.00% |
| 100 | 3 | 200 | 1.50% |

`k<=12` 的最优值通过候选视图子集穷举核验；更大规模使用解析最优值。作者原始代码在全部实例中都选择 X-Y，价值保持率为 `3/(2k)`。

这表明此前的共享成本反例不仅能被自写的 J-EXG 风格函数复现，也能由作者公开的原始程序直接复现。它仍然是一个特定候选结构下的算法边界测试，尚未完成与 GBMC 等方法的比较，因此不能据此提出新算法贡献。

## 4.2 R1-D：在 E5 冻结实例上运行作者原始代码

将 E5 的27个代表实例、12家来源和24项任务转换为作者脚本的候选视图目录表示。每个最小生产 witness 对应一个候选 JOIN 视图；基础来源价格设为1。预算分别为3、6、9。对每个实例的全部4096个来源联盟计算 Oracle。

由于作者代码使用 `remaining = set(view_catalog.keys())`，并通过 `list(remaining)` 遍历候选视图，等密度候选的选择顺序会受 Python hash seed 影响。本轮用 `PYTHONHASHSEED=0,...,9` 重复10次。

| 指标 | 10次运行范围 |
|---|---:|
| 达到全局最优的任务数 | 69–75 / 81 |
| 每次运行的平均价值保持率 | 97.31%–98.83% |
| 最差单任务价值保持率 | 60.00%–76.92% |
| Algorithm 4 单候选回退带来的额外最优命中 | 0次 |

10次运行的最优命中数平均为71.1/81。这里的差异不是随机数据变化，而是同一批冻结实例下，候选集合的哈希遍历顺序变化造成的贪心平局处理差异。

因此，先前 Round02-R1 包中的 E5 结果来自独立的 paper-style 实现，不应与本轮作者原始代码结果混用。本报告及 `e5_exact_author_source_results.json`、`e5_hashseed_sensitivity.json` 是当前应采用的精确源代码复现记录。

## 5. 公开代码没有覆盖的部分

论文完整 J-EXG 包含两个阶段：

1. Algorithm 3 `CandidateConstruction`：建立列级关联图，识别可连接的数据集集合及连通子图。
2. Algorithm 4：物化候选 JOIN 视图，再运行精确 distinctiveness 贪心选择。

但作者公开仓库的 `code/heterogeneous/` 目录只有 `j_exg.py`、`j_mlg.py`、摘要生成和模型相关文件，没有独立的 `CandidateConstruction` 实现。`j_exg.py` 直接读取已存在的配对 JSON/CSV 文件，不会从原始数据表自动构建关联图或物化候选 JOIN 视图。

此外，脚本的计时从读取已生成的 view pairs 之后开始。因此它本身不记录候选关联发现和 JOIN 视图物化成本。论文第8.3节说明运行时间排除的是 joinable collection identification；Algorithm 4 的候选物化则是 J-EXG 的计算步骤。复现时必须单独记录这些阶段，不能直接把脚本内部的 `total time` 当作论文完整 J-EXG 端到端时间。

## 6. R2：原论文异质数据实验的可获得性审计

论文第7.2节 Table 2 的两个评估数据池为：

| 数据池 | 基础数据集数 | 列数 | 总行数 |
|---|---:|---:|---:|
| IMDB | 21 | 37 | 62M |
| NewRealEstate | 7 | 35 | 1.4M |

默认评估设置还包括：候选仓库大小 `|D|=40`，采样分配参数 `alpha=0.5`，采样率范围 `s_min=0.1`、`s_max=0.2`，默认一条 JOIN（两个基础表），查询集大小 `|Q|=20`，预算比例 `B-ratio=0.5`，基础数据集的单位记录价格独立取自 `(0,1]`。

当前可获得性核查结果：

- DataAutonomyLab/DM 仓库没有 `data/imdb/` 默认目录，也没有论文使用的 NewRealEstate 七张基础关系表。
- 仓库内的 `data/estate/` 和 `data/airline/` 是小规模样例，不等同于 Table 2 的异质评估池。
- 论文说明 IMDB 等24个数据池来自 PRICE。PRICE 仓库 README 指向一个约17GB的 Google Drive 数据包；当前执行环境无法访问该外部文件。
- NewRealEstate 是作者根据 HomeSeeker 的 RealEstate 数据集重新拆分构造的。论文描述其字段分组，但没有随 DM 代码仓库提供完整七表数据。
- J-EXG 公开脚本还需要已生成的 JSON/CSV JOIN view 对、基础表价格映射和查询文件。它们没有包含在当前 DM 仓库中。

因此，R2 目前不能被标记为完成。不能用小样例或自行生成的关系表替代作者原始 IMDB/NewRealEstate 数据后，宣称复现了论文 Table 5。

## 7. R2 所需材料

若要运行作者原始 J-EXG 脚本，最低限度需要：

1. `base_folder`：所有 `join_graph` 中引用的原始基础 CSV 文件，文件名必须一致。
2. `view_folder`：每个候选 JOIN 产品的一对同名 `.json` 和 `.csv` 文件；JSON 至少包含 `join_graph` 字段。
3. `query_file`：查询数量、目标 schema 及各查询的列和值范围。
4. `price_cache.pkl` 或完整基础表数据及价格随机种子，以固定基础来源价格。

如果要复现论文 Algorithm 4 的完整时间，还需要原始表、关联列图及候选 JOIN 生成过程，或可以独立执行的 Algorithm 3 实现。

不需要为了 J-EXG 下载 PRICE 的全部24个预训练数据池；它们主要服务于 J-MLG 的训练。若先做 J-EXG 原文基准，优先取得 IMDB 和 NewRealEstate 两个评估池即可。

## 8. 下一步门禁

- R1 核心选择机制：通过。
- R1 查询并集去重：通过。
- R1 公开代码与论文伪代码一致性：发现单候选回退差异，需保留双版本。
- R1 自动候选发现 Algorithm 3：公开仓库缺少实现，尚未复现。
- R2 原始 IMDB/NewRealEstate 数据实验：数据缺失，阻塞。
- R3、R4：暂不把本轮合成测试当作原论文复现结果；待 R2 数据路径明确后，按计划开展共享成本与价值函数放松实验。

## 9. 原始来源

- 期刊论文：https://link.springer.com/article/10.1007/s00778-026-01005-2
- J-EXG 原始代码：https://github.com/DataAutonomyLab/DM/blob/main/code/heterogeneous/j_exg.py
- DM 仓库：https://github.com/DataAutonomyLab/DM
- PRICE 数据与代码说明：https://github.com/StCarmen/PRICE
- HomeSeeker RealEstate 数据来源论文：https://doi.org/10.1016/j.jvlc.2018.02.001
