# 候选子 Idea 审计（不是已成立创新点）

| 候选 | 当前证据 | 最强邻近工作 | 最小可证伪命题 | 当前判定 |
|---|---|---|---|---|
| IDEA-01-1 任务依赖的完整报表价值 | Ai、Abbas–Hazen 已显示价值依赖决策情境/已有信息 | 工具性价值、BPI/CEI | 给定同一报表，若无行动/收益模型，不能唯一识别货币价值 | `UNCLEAR`：需全篇定义与反例 |
| IDEA-01-2 报表信号到行动 | Cui 的信息进入库存/服务；SPO 区分预测与行动损失 | Cui、SPO | 预测 MSE 改进而最优行动不变时，报表贡献排序可不变 | `PARTIAL`：先建立可核验任务 |
| IDEA-01-3 买方信息差异下排序 | Abbas–Hazen 已给跨问题排序边界 | BPI/EUI/CEI | 不同买方先验/行动集可改变记录贡献排序 | `UNCLEAR`：可能只是既有价值函数代入 |
| IDEA-04-1 直接 Shapley 摊销的语义/成本审计 | FastSHAP 与 RPV-GNN 都摊销 | FastSHAP、RPV-GNN | 同一误差下，真值标签成本使总成本不优于 SQL/MC 基线 | `PARTIAL`：需要统一账本 |
| IDEA-04-2 JOIN witness 结构化代理游戏 | TN-SHAP-G 与 LExaShap 提供两端 | TN-SHAP-G、LExaShap、BDD | 代理图若不表达联盟 SQL 语义，代理精确不推出真游戏精确 | `UNCLEAR`：需正式映射/误差界 |
| IDEA-04-3 昂贵 SQL oracle 的主动选择/残差修正 | ShaplEIG 尚未全文核验；控制变量文献待读 | ShaplEIG、MC-CV | 在同一 SQL oracle 预算下，选择策略降低支付误差 | `NO_NOVELTY_EVIDENCE`：先读 ShaplEIG |
| IDEA-04-4 多买方共享来源的摊销 | 仅问题线索，无全文覆盖 | 数据库多查询共享/知识编译 | 可复用来源缓存不推出 Shapley 结果可复用 | `UNCLEAR`：需数据库竞争文献 |

结论：本轮不建立任何新 Idea 分支。只有在同目标、同玩家、同价值函数和可反驳命题均通过核验后，才提交立项建议。
