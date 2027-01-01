# 离线核验与本机配置

Python 3.12.13，标准库。使用 Windows 用户环境变量 DEEPSEEK_API_KEY，DEEPSEEK_BASE_URL 默认 https://api.deepseek.com，DEEPSEEK_MODEL 默认 deepseek-flash。只接受官方 HTTPS 地址及指定模型。密钥仅用于请求头。关闭思考，温度 0，非流式。OpenAI 旧接口和离线模式保留。

在 R66_day45 的副本中依次运行 python -X utf8 -B verify.py、python -X utf8 -B run_agent.py、python -X utf8 -B test_adapter.py、python -X utf8 -B score.py replay.jsonl。verify.py 会写回示例，必须使用副本。2304 笔回放、384 对封存前后查询、24 个脚本会话及 2304 条独立评分通过。各投票顺序、提前购买、重复授权、查询上限、隐藏票隔离和连续无效动作通过。Windows 生成的三个文件换行是 CRLF，转换为 LF 后哈希与原归档一致。原文件逐字节验证通过，原归档未改。

从 DeepSeek_5D01 运行 python -X utf8 -B -m unittest -v。四项新增测试通过，覆盖实际请求格式、超时无重试、非法回复、落盘、冻结文件与全区标签交换。临时文件夹权限受限后改用 runs 下独立测试目录。脚本响应均为软件验证。python -X utf8 -B review.py 仅在本地日志目录执行，核验实际消息、原始回复、工具、封存、支付与独立评分。

真实运行命令为 python -X utf8 -B deepseek_one.py --one，已执行。目录存在即拒绝重复运行。原 run_agent.py 保留其接口。模型使用 max_tokens 160 替代 max_completion_tokens，移除 store、reasoning_effort，显式 thinking disabled。普通模式读取 content，若出现 reasoning_content 或非零推理用量则停止。非思考模式 top_p 固定 1。未改变经济参数、提示词和工具。
