# R47 复现与失败记录

这次检查的是企业可从哪些凭证中选择，以及平台看见这些凭证后是否真愿意报出模型中的价格。历史费用值用来核 SQL，经济期望按合成模型推导。记录行数不能当成独立观察数。

## 运行

从仓库根目录运行。使用 Python 3.12.16 标准库和 SQLite，无随机抽样，无外部依赖。不加优化参数，保留断言。

~~~bash
cd research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/experiments/R47_STRATEGIC_SUBMISSION
python study.py
sha256sum -c SHA256SUMS
~~~

脚本只覆盖本目录的生成结果。两次干净计算的 CSV、JSON 和控制台结果一致。SHA256SUMS 记录结果与代码。若本地自动转换换行符，先用 LF 工作副本比对。

输入固定在 [f7e7f4c](https://github.com/lupipibeauty/shapley-research-hub/commit/f7e7f4c9f0f79ebd64d737a10e85c8c1a89a4d26)。[R42 SQL](../R42_C1_SQL/report.sql) 与 [R44 目录](../R44_C1_PARTIAL_INFO/) 中的 cost_obs.csv、crosswalk.csv、shipment.csv、region.csv 直接读取。R45 的四状态、R44 的私有集合按原记录显式编码，另加 H4、H5 和只缺 e3 的状态。未运行旧轮次的网格或模拟程序。

## 核对方法与文件

|文件|数据行|怎样复查|
|---|---:|---|
|[subsets.csv](subsets.csv)|560|7 个映射条件，各有 32 个物理子集。按类型权限保留 80 个可行组合。Q 中 R44_0 至 R44_3 沿历史顺序，missing 是 R42 的原缺键，minus_e3 为新状态。I、D、used_A、report_R1 分别为拥有、提交、实际新增和地区一入表。local_A 为只做本地任务，joint_A 为含全国预算。SQL 浮点总额和均值核对容差 1e-9，决策价值用分数|
|[market.csv](market.csv)、[deviations.csv](deviations.csv)|12、448|三组配对、两覆盖、锁价及改价。R 为交齐的全市场概率，share_L_full 是按 L 条件化。posterior_L_common 为 S 后验，锁价时只记录、不用于改价。p_low 是 S 后给低价的概率。profit_B_flexible 是向 B 按实现价值收费的反事实|
|[boundary.csv](boundary.csv)|9|逐个先验转折点算差，邻点异号时精确插值。prior_lo、prior_hi 为空表示未出现严格负区间。b=0 取极限|
|[H](sensitivity_H.csv)、[H4](sensitivity_H4.csv)、[H5](sensitivity_H5.csv)|各 4,158|先验 0.01 至 0.99，b 为 1/14 至 42/14。dn、dWB、dsale 均为补键后减补键前。b 只改变 A 的共同估值部分|
|[joint_tasks.csv](joint_tasks.csv)|300|三配对、两个先验、五种外包成本、锁价和改价、五种任务权重。dspread 是每单位损失权重的期望变化。break_even 只在基础差非负而附加差为负时填。例子筛 H、3/5、reuse、17/72、120|
|[early.csv](early.csv)、[early_opt.csv](early_opt.csv)、[early_deviations.csv](early_deviations.csv)|214、15、8,216|后验 0 到 1，每步 1/40，并入临界点。临界点保留最大和最小交齐率。后验 0 或 1 时，另一状态的价格不影响收益。比较所有网格两点混合与解析最优值|
|[joint_opt.csv](joint_opt.csv)、[joint_deviations.csv](joint_deviations.csv)|21、1,120|common 为统一费率五个端点，late_adjust 为晚说明，signal_adjust 为按消息调整。g_low 和 g_high 是额外 m 条合计净报酬。x_low、x_high 是后验。再以 21 个等距报酬加端点，后验每步 1/12 加解析后验核对|
|[reward_opt.csv](reward_opt.csv)|18|单独给额外包付报酬的合同。18、buyer_specific、best_posted 分别为固定价格、按计数提取 B 的价值、事前选 B 的单一成交价。只在这一项中共同包报酬另行固定|
|[three_types.csv](three_types.csv)、[three_deviations.csv](three_deviations.csv)|12、832|L 概率保持 3/5，增加 F 并相应减少 H 类概率。逐个核验两种提交下三档报价的收益和企业所有偏离。full_mass 包括 F，Lfull_mass 不含 F|

偏离表中的 regret 是该类型最优收益减去某个备选提交收益。所有正概率采用的行动都须为零，未采用的行动可同样最优。报价只需比较有限个可支付价值，在相邻价值之间提高报价不会减少销量。SQL 之外的门槛、概率与效用用 Fraction 计算。脚本验的是指定策略与信念，不是任意离轨信念、任意合同和所有动态博弈的求解器。

## 没有通过的猜想和修正

1. R45 四状态的 32 个选择足以产生本轮的改价动机。失败。能影响结果的 a3、a4 为两类型共有。完整可扣重时，其他凭证只会增加成本。须另用 R42 完整映射并删一条外部映射作对照。若回到普通汇总，这个排除结果不能照搬。
2. A 少交必然让 B 使用价值下降。失败。原 H 在 4,158 格中，笔数减少 0 格，全国任务价值下降 0 格，按 18 成交率下降 3,250 格。H5 分别为 521、0、3,250。H4 为 1,385、1,077、3,250。格数依赖人为网格。一般结论看命题 2。
3. 只给 A 加地区二常数足以展示多任务。失败。它能移动平台后验临界值，但两项预测仍可合并成固定权重。改用 B 有外包选择的跨区任务，并保留零权重对照。
4. 事后改价的最优利润损失是缺少的交齐率乘以价差和外部净收益中较小的一项。断言失败。全量激励同时改变了 A 的购买收入，需单独计算。正确上界取两项的较小者，分别为未交齐部分的外部净收益和原交齐概率乘以价差，见评价报告第 4 节。
5. 固定价格和奖励下的部分说明优势能延续到联合优化。失败。放开统一费率后晚说明在三组都可逼近最优。允许费率随公开消息调整后，完整早评可逼近更高上界。整组结果仍依赖 B 的成交门槛。
6. 联合优化调试曾触发收益断言。将零报酬也改为分数，并单独处理后验 0、1 时重合的临界政策。现按可逼近的较高交齐率记录边界。后验网格与阈值重合时去重。所有原始偏离表保留。
