# R2 原始数据复现所需材料

为避免要求上传不必要的大型文件，J-EXG 的 R2 先只需要两个评估数据池，不需要 PRICE 的全部24个预训练池。

## 方案 A：直接提供作者脚本输入（最省事）

对 IMDB 或 NewRealEstate，每个评估池提供：

1. `base_folder` 中被候选 `join_graph` 引用的原始基础 CSV。
2. `view_folder` 中所有候选 JOIN 视图的同名 JSON/CSV 文件对。
3. 查询文件，包含 target schema 和 query predicates。
4. 固定的 `price_cache.pkl`，或每个基础来源的价格映射。

这足以运行作者公开 J-EXG 脚本，但无法补算作者代码未包含的 Algorithm 3 候选发现成本。

## 方案 B：提供原始关系表（更完整）

- IMDB：21张基础关系表，论文报告37列、约6200万行。
- NewRealEstate：7张拆分后的关系表，论文报告35列、约140万行。
- 若有作者生成的 join schema graph、候选 repository、目标 schema、query set、随机种子，也请一并提供。

如果只有原始表，我们可以按论文 Algorithm 3 描述独立重建候选发现流程，但必须将其标记为我们的重建实现，而不是作者公开代码原样运行。

## 推荐先后

先提供 IMDB 的 `base_folder + view_folder + query_file + price_cache`，先完成一个原始评估池的 R2。NewRealEstate 的完整数据再单独补充。
