# ProvSQL 复现/适配路线

1. 安装 PostgreSQL 扩展及作者 benchmark。
2. 运行原论文 TPC-H provenance 示例，记录查询改写、电路节点/门数量和概率求解时间。
3. 用同一 SQL 构造 D1-P 的物理事实 lineage，不改变玩家和联盟定义。
4. 仅在 Boolean/COUNT DISTINCT 目标上检查是否能把 provenance 作为同目标输入。
5. 对 COUNT(*)、SUM、V1、V2 分别登记接口支持和数学等价性，不能把概率求解结果当作 Shapley。
