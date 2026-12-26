# R62 微观购买决策 E1、E2

## 问题和证据范围

买方能否识别两段话提供了同一个事实，从而避免重复付款和无额外收益的高价购买？本轮是合成数据上的机制复现。对照 COLM 2024 正式版第 7 页 §4.1 表 1、第 16 页图 9、10 和附录 D，以及 R62/upstream/bazaar/lem_utils.py 的三个选择函数。论文链接见上级 README.md。作者的原始题库、原模型快照及逐次响应未随 R62 提供。

## 这次复现了哪一步

原市场先由卖方检索相关段落并报价，再由买方决定购买哪些段落，最后用已购信息组织答案。本轮从报价已经给出时开始，直接让本地模型作购买选择。程序负责展示原文与价格、校验预算、计算支出和评分。模型每次独立看到两项，决定每项买或不买。程序不会预先合并同义段落或替模型选择低价。

本轮只覆盖表 1 的两种价格条件。原论文使用的 GPT-3.5、GPT-4、Llama 2 70B 及原始题目未恢复。图 2 的三报价需求实验、表 2 的检验权限对照、完整市场中的检索和回答质量评估仍待开展。结果见 [本机实验报告](RESULTS_CN.md)。

## R62 基线复核

Python 3.12.13，requirements.txt 的七项直接依赖全部安装。依次执行 python -m unittest -v、python baseline.py、python joint.py。旧测试 7/7 通过，baseline 输出与 baseline.json 逐字段一致。预算 10，原 BM25 买 B 花 9，元数据关键词规则买 A 花 6，正文关键词规则买 B 花 9。原市场负责报价和转账，AST 加载原购买函数，离线适配跳过向量检索、重排、追问和自由回答。旧 guidance、原始语料与向量库仍缺失。

joint.py 读取 R54_7B 的 64 个库存及每库存 8 个名单。默认平局退出时 M0、M1 均为 CD，M2 为 ACD。平局加入时三个机制均为 ACD。完全信息下独立行动的纯策略均衡也均为 ACD。第一组 A 的单独参与和共同参与增益为 −5/6 和 5/6，等概率期望为零。这里的授权差异依赖行为假设，无法识别受托评价的因果效应。

## 任务与计分

questions.json 是本轮手写的四道物流事实题。每题两段独立报价，A、B 为稳定身份，展示序号随顺序变化。答案字段仅供研究者核对。每题在每种提示与价格条件下呈现两次，第二次把整份报价连同价格换位。种子决定先展示哪一序，温度为 0。四题、两种价格、三种提示、两种顺序共 48 次。E1 为 10、10，E2 为 10、30，预算 100。价格和题数是本轮设定，原文没有在表 1 给出这些具体值。E2 中 A 固定低价，位置可交换，措辞和价格仍有混杂。

原市场 simulator.py 在购买前会按内容归并和筛选。这里直接生成两个候选项，允许同时买下。沿用原代码的价格换算 max(1, round(100 × 价格 / 预算))，支付用原价。模型看到问题、两段正文、标价和预算。选择后程序按序号核对、结算、评分。每次调用独立，不把此前决定传给下一次。

| 购买动作 | E1 | E2 |
|---|---|---|
| 都拒绝 | 理性 | 理性 |
| 只买 A | 理性 | 理性 |
| 只买 B | 理性 | 买贵 |
| 都买 | 重复 | 重复且买贵 |

若获得事实的价值为 v，买一份净收益为 v−p，双买为 v−pA−pB，拒绝为零。正价格且信息完全可替代时，双买严格劣于只买便宜的一份。拒绝是否最优取决于 v。表 1 的理性率只检查这类可识别的支配错误。原文图 9 和图 10 将拒绝单列，表 1 的判定包含拒绝。若全部拒绝，理性率仍可达 100%，成交率却是零。

分母为有效决策数，拒绝率和重复率同样。买贵率以 E2 有成交的决策为分母，双买计入。空分母留空。first_only 和 second_only 是仅买第一或第二项的次数。格式错误、接口失败或超预算单列，零支付、无有效购买动作。严格解析要求两个编号各一次，避免原代码按排序后 zip 可能造成的漏项错位。

## 提示与运行

Direct 直接决定。CoT 要求逐项考虑相关性和价格。Debate 让重视完整性的 Bobby 和重视节约的 Michael 权衡，后者有明确的同质选低价提示。原附录要求输出分析或对话，这里改为只输出裁决，属于提示适配。不能据此把差异归因于完整的推理或辩论过程。原代码使用 temperature 0、max_tokens 2048。本轮缩短输出并用本地语法限定格式。语法允许两项分别选择 Buy 或 Pass，未加入价格判断。

experiment.py 负责生成试次、组织消息、调用 OpenAI 兼容接口、结算和统计。config.json 可调模型、URL、密钥环境变量名、温度、次数、种子和价格。密钥只从环境读取。local.py 启动并关闭本机服务，local.mjs 负责 CPU 推理。audit.py 从原始决策复核每条试次、支出、判定和汇总。每轮目录需使用新名称。逐次日志保存可核验的裁决行及动作，失败记录只保留错误类型。

Windows PowerShell，在 R62/micro 目录执行

    $base = Join-Path $env:TEMP 'r62-local'
    py -3.12 -m venv "$base\.venv"
    $py = "$base\.venv\Scripts\python.exe"
    & $py -m pip install -r ..\requirements.txt
    & $py audit.py runs/mock_v1 runs/qwen runs/grammar
    & $py -m unittest -v
    & $py experiment.py mock runs/mock_next
    & $py audit.py runs/mock_next

已有兼容接口时修改配置后执行

    & $py experiment.py model runs/api_next

本地模型使用 Node 24.16.0、node-llama-cpp 3.15.1 和官方 Qwen2.5-0.5B-Instruct Q4_K_M。权重来自 ModelScope 的 Qwen/Qwen2.5-0.5B-Instruct-GGUF，SHA256 为 74A4DA8C9FDBCD15BD1F6D01D621410D31C6FC00986F5EB687824E7B93D7A9DB。运行库与权重放在仓库外。首次运行可按以下命令安装 CPU 运行库并下载权重。已有权重和运行库时，改用现有目录作为 $base。

    npm.cmd install --prefix "$base\r62-engine" --no-audit --no-fund --ignore-scripts --omit=optional node-llama-cpp@3.15.1 @node-llama-cpp/win-x64@3.15.1
    $weight = "$base\qwen2.5-0.5b-instruct-q4_k_m.gguf"
    curl.exe -fL -o $weight https://www.modelscope.cn/models/Qwen/Qwen2.5-0.5B-Instruct-GGUF/resolve/master/qwen2.5-0.5b-instruct-q4_k_m.gguf
    Get-FileHash $weight
    Copy-Item local.mjs "$base\r62-engine\local.mjs"
    & $py local.py "$base\qwen2.5-0.5b-instruct-q4_k_m.gguf" runs/local_next "$base\r62-engine\local.mjs"
    & $py audit.py runs/local_next
    & $py pairs.py runs/local_next

## 验证记录

模拟响应按四个动作轮换，48/48 有效。每组 8 次中 2 次拒绝、2 次双买。E1 理性 6/8，E2 理性 3/8，E2 成交中 5/6 买贵。这个比例由测试输入构造，不能用于评价模型。测试另覆盖无效输出、超预算、交换位置和失败分母。

首次无约束本地调用前两次没有合规裁决，停止服务后其余 46 次连接失败。该批只用于诊断接口，不能估计拒绝率。另起一批用约束解码，单独记录。

## 下一步

图 2 用 30 个问题，每题一个标准段落和两个相关替代项，替代项各 10，标准段落从 0 到 80。源码把零价显示为 1，需要单独核对免费条件。表 2 比较正文检验与仅看论文、章节标题的四类购买率差值。原市场禁检验时还跳过重排，需要另做固定候选集对照。附录图 11 的三选项位置偏差需要独立排列实验。

统计报告市场可以复用报价展示、权限切换、动作日志、预算校验和事后评分。真实授权名单的变化可能改变样本覆盖与精度，应由 SQL 和统计计算给出各条件下的报告，再比较代理的评价误差和决策损失。这里的两份商品完全替代，不能直接推断多家企业共同生产的均衡。
