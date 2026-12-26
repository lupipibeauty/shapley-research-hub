# Info Bazaar 交易复现与统计报告原型 v0.1

先读 baseline.json 的交易流水，再对照 baseline.py。最后打开 joint_results.json 的第一组和 joint.py。在仓库 experiments/R62 下运行，保留相邻的 R54_7B 目录。示例均为合成数据。

## 本地运行
Python 3.12，建议在 R62 目录新建虚拟环境。Windows PowerShell 下用以下命令。

    py -3.12 -m venv .venv
    .\.venv\Scripts\python -m pip install -r requirements.txt
    .\.venv\Scripts\python baseline.py
    .\.venv\Scripts\python joint.py
    .\.venv\Scripts\python -m unittest -v

Linux 或 macOS 使用 python3.12 -m venv .venv 后，将上述解释器换成 .venv/bin/python。依赖文件固定本次使用的直接依赖版本。无需下载 NLTK 语料。joint.py 会在当前目录重建 joint_results.json。不要使用 -O，部分一致性检查使用 assert。

## 原作和替换范围
原论文 https://proceedings.colm.cc/paper_files/paper/2024/hash/ad1efab57a04d93f097e7fbb2d4fc054-Abstract-Conference.html
作者仓库 https://github.com/tn-learn/info-bazaar/tree/62e539900cc3d3d5fd76fef035d6de93bda77171
upstream 为 MIT 原仓库选取的文件，保留 LICENSE 和原说明，不是完整仓库。按 simulator.py 中 VendorAgent、BuyerAgent.process_quotes、select_quote、accept_or_claim_quote、synthesize_final_response 的顺序读。schema.py 定义商品、交易状态和判重字段。

baseline.py 在单独进程中加载原 Mesa 市场、原 BM25 检索、报价筛选与付款。用 AST 单独导入作者的 BM25 购买函数，跳过旧 guidance 模块初始化。按单行分词，简化数值类型处理和根问题登记。关闭向量检索、重排、追问和自由文本综合，仅交付已购段落。四份模拟报价、预算10，卖方每人只有一段，检索部分仅检验流程。original 走原 BM25 购买函数。metadata 和 inspect 走自编同一个关键词重合规则，平分时优先低价，分别只看元数据和可看正文。两者仍沿用卖方内容检索、内部判重，限制的是最终决策输入。字段 views 记录自编选择器的输入，原 BM25 不写此字段。拒绝信息保留在程序内部，非安全隔离。不要用样例胜负评价模型。
设置 same_document=False 可运行不同来源但正文相同的例子。原判重键包含来源，候选截断和同分处理可能改变购买，见 test_distinct_documents。

作者没有附完整语料和向量库。本包未复现论文数值或运行原 GPT、Llama、辩论提示。可选 local_llm.py 使用本机已启动的 127.0.0.1:8000/v1/chat/completions，无鉴权，设置 LOCAL_MODEL 为本地模型名后运行。它仅替换报价选择，要求返回单个编号或 PASS。仅做过语法检查，未接真实模型。默认脚本不发出模型请求。

## 统计产品的改写
joint.py 沿用原代理账户和转账，另写生产、评价和授权规则。角色由 ROLES 控制，不沿用原程序单一买卖身份。仓库版直接读取 research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/experiments/R54_7B/input.json，已核对与旧包的 R54.json 相同。每种库存给出8份潜在名单的入表记录，64种库存共512份。使用已有计算结果，没有重跑 SQL，也没有让模型读取真实企业数据。
A 供费用，C 供编号，两者都可购买。D 供归区，先按固定现金承诺。B 只买。企业可以不供仍买。用 R60 中 C 的经营价值公式作为统一教学基准，按企业已知记录扣重。价格延用 15/2 与 17/3。已有信息、成本、奖励、信念及联合规则是本次演示设定。只模拟报告覆盖与购买权，未生成实际金额报告。
M0 只知道候选费用和归区副本同时存在的笔数 k，对同组库存等权。M1 用可检验库存计算两种参与条件下的净收益。M0、M1 都假设另一家参与概率为一半。M2 假设 A 和 C 只有双方同意才一起供数，拒绝则两者都不供，未执行不收费。按联合成功相对共同退出有严格收益时同意，属于一种行为规则。private_audit 是研究者日志。完整报告只按执行授权生成。成本作为资源消耗计入福利，购报款与奖励作为转移支付。金额为归一化分数。
三个机制不是均衡比较。默认零收益不贡献，M0、M1 都是 CD，M2 为 ACD。改为零收益也贡献，三个机制都为 ACD。A 在前两种机制中一半概率得 5/6，一半损失 5/6。另枚举完全信息下独立行动的纯策略纳什均衡，64 种库存都只有 ACD。不要据此宣称协调失败或代理有效。下一步先用相同信息下的最优回应替代固定信念，另行验证评价误差是否改变采购。代码中的 exact 计算只作参考，不代表模型性能。
