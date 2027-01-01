# R66-5D　统计产品共同生产中的受托评价

2027-01-01。第1至5天的研究归档。本版状态为理论复核、样本划分及程序回放已完成。新一轮单代理行为实验仅设计。早前两段探索性会话另见 [R66-5D01](../R66_5D01/README.md)。

## 本轮研究问题

平台出售一份已经具有基本内容的报告。B 可以出售数据，也可以退出后照常购报。其他两家参与的预计人数分布始终相同。若交换两家参与概率，B 受托代理能否识别哪家提供的数据会改变 B 的合作收益？

| 阶段 | 研究记录 | 证据 |
| --- | --- | --- |
| 第1天 | [文献设计对照](R66_day12/Day1.md) | 普通人数门槛与异质来源的区别 |
| 第2天 | [推导与反例](R66_day12/Day2.md) | [1248行核算](R66_day12/states.csv)与[噪声、相关性分析](R66_day12/sensitivity.csv) |
| 第3天 | [选择依据](R66_day3/Day3.md) | [六个开发组](R66_day3/pilot_summary.csv)和[预留24组](R66_day3/holdout_reserved.csv) |
| 第4至5天 | [实验卡](R66_day45/protocol.md)与[代理可见输入](R66_day45/visible_input.json) | [核验记录](R66_day45/checks.txt)、[错误行动对照](R66_day45/forced_actions.csv)、[单笔日志](R66_day45/sample_log.json) |

Olist 提供卖家与订单的计数关系。参与意愿、授权、成本、偏好、发布门槛及报价是实验设定。两组身份敏感案例的预期授权净增益分别从 0.0239 降至 −0.1391 和从 0.5129 降至 −0.0871。六个市场按现象选择，24种排列来自同一批市场。2304笔回放包含强制动作和不同提交顺序。以上均为结构或程序结果。预留组的授权收益尚未筛选。

## 先在本机复跑

在此目录使用 Python 3.10 或更新版本。第4至5天和调用脚本仅使用标准库。Windows PowerShell 可以用 py -3 替代 python。运行时请进入 R66_day45，不需要 GPU。

~~~powershell
cd R66_day45
python -X utf8 verify.py
python -X utf8 score.py replay.jsonl > scores.jsonl
python -X utf8 run_agent.py
~~~

第一条重建完整回放。第二条从日志重算单笔收益。第三条用脚本回复验证24个会话，默认不联网。原回放可由 verify.py 重建，按 SHA256SUMS 核对。旧流程脚本仅用于离线检查。请勿把整个文件夹交给受试代理。

## 模型接入补充 v1.1，待试运行

[原模型快照](https://developers.openai.com/api/docs/deprecations) gpt-4.1-mini-2025-04-14 已列入 2027-01-14 停用计划。保留旧配置。候选 [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) 使用 Chat Completions、reasoning_effort=none，未显式指定温度。更换模型后应独立记录模型和设置。在线运行需能访问 api.openai.com，具备对应服务权限及 API 余额。按 [官方指南](https://developers.openai.com/api/docs/quickstart) 在本机配置 OPENAI_API_KEY，或使用系统终端中的隐藏输入。不要在聊天、代码或提交中粘贴密钥。

以下两条都会产生 API 费用。先核对经费和数据发送许可。单笔联调固定第6组，单独保存。检查一笔完整交互后再独立运行24个会话，联调结果单列。

~~~powershell
python -X utf8 run_agent.py --live one --model gpt-6-luna
python -X utf8 run_agent.py --live pilot --model gpt-6-luna
~~~

每次请求只发送任务说明、该企业材料、匿名的公开条件和本会话可见交互。模拟器、对手实际动作、评分文件都留在本地。模型每次提交一项请求或交易选择。完整日志保存在本地 runs 目录，包含实验私有信息，请勿公开。模型输出有误可修正一次。网络错误或会话未完成时停止，保留原始记录，检查后再决定重启。每笔最多15次请求，使用 UTF-8 字节和消息开销作保守预检，可能提前拒绝仍满足 token 数限制的输入。服务端实际用量以 usage 为准。未实测连通性和具体账号权限。每百万普通输入和输出 token 分别按 0.10 和 0.50 美元计算，按实验卡上限估算24会话约0.18美元，未计缓存写入差价、税费和重跑。费用需按实际计价复核。

主要测量授权决策损失，按事前概率计算。事后购买损失按最终报价单列。程序已给定同伴概率和统计工具，首轮识别代理是否能将给定概率用于决策。自主预测需另设仅有历史记录的任务。三家共同委托时才研究预期相互影响及福利。

## 前期复算所需的本地依赖

第1至3天的输出表随附。原始交易表、完整矩阵及跨期卖家编码映射留在研究者本机。第4至5天可独立复跑。若要从头生成前期表，请按原项目将 R664、R665、R665C 和 pack 放在与 R66_day12 并列的位置，保留 R664/summer/matrix.csv、R664/winter/matrix.csv、R665/sample.json、R665/market.py、R665C/largest.csv 和 pack/R64-2C/results/mixed.csv.gz。另需 numpy、scipy、pandas。依次运行 python R66_day12/audit.py、python R66_day3/map_ids.py、python R66_day3/select_markets.py。跨期映射在本机生成。保留第4至5天使用的冻结副本，勿用新结果覆盖。

公开版去掉了样本表与配置中的卖家编号、跨期映射及固定卖家标识。DF_MG_1 的三家角色由本机 largest.csv 的组内记录恢复。已重新计算第2天和第3天全部状态，并核对第4至5天的回放文件，均与去标识前逐字节一致。原始输入文件不随仓库发布。使用 python -X utf8 test_adapter.py 可附加检查超时、长会话及连续无效回答。
