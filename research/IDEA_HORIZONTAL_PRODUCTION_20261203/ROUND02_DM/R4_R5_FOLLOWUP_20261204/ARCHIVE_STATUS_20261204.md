# 2026-12-04 后续六轮归档状态（增量清单）

本清单更新此前 ARCHIVE_INTEGRITY.md 的范围，不改动历史清单或报告。当前为 PARTIAL_GITHUB_ARCHIVE。全部六个原始 ZIP 在工作目录通过 ZIP CRC 完整性校验；当前 GitHub connector 可提交文本及 blob，不能直接读取容器本地大二进制，容器直连 GitHub DNS 失败，故下列 ZIP 尚未上传。旧四轮原始报告已在 2c7dbb2 提交；新增两轮报告、五个原始脚本及五个原始 CSV 逐字节匹配 Git blob SHA。四个接口导出 CSV 只供阅读，浮点或行终止符可能不同。不能用它们冒充原始结果。全部原始代码、输出、日志及大联盟矩阵以 ZIP 为准。待补传目标为本目录 archives/。最新完整补传包包含这六份原始 ZIP 及检查脚本；补传后另写状态文件。保留历史报告中的当时状态描述。

|原始ZIP|字节|SHA256|Git blob SHA|条目数|
|---|---:|---|---|---:|
|R4C1_population_mean_20261203.zip|2343718|5a1cb0f43249a807d0b5a7f45e34e44c19a2d2de5895a273e2deaa3857a1b584|f45432a13402d7bd6eb18903abd2986f37aaf7eb|20|
|R4C2_estimator_policy_20261203.zip|21863599|d1d7cf9655834b10b24e8d63b69a41041d0fb336218f639ae0d9f214930466cf|be7e72f8b6e7ef00e79531c4b364e5a941b8be4a|40|
|R5A0_matched_supply_20261204.zip|13709084|780505aadfe63fdbaf08a972c28e7aa9793f9ac6f5ab122b3fee57a4845a10db|21040fd184efe3a823233a6fff7dd526cea59f7d|27|
|R5A1_mixed_report_20261204.zip|12559381|f9dfc9798cc761490a0c7babb1451f12149e460ef142fa600c38554054f370b2|ad3e7898f151787c5960621633ddeb9fc4cba59e|68|
|COTRA_R1_20261204.zip|18783|566d7dc753009cadea947f0b739e3f43283c4a9fbc973cf532529205c7c183f6|6ac7db206a80634707a297cc1e7cf7941e6b1440|5|
|ADS_R1_reconnection_20261204.zip|1069338|2dea8ce7fe6cfa160cc3d8d4edd75b54388c6b28826ec8da39a23eb0929b54ba|3df67dd7bb7bf8bf2490affebc0a2228419b020d|21|

## 新增原始文件

|路径|Git blob SHA|
|---|---|
|COTRA_R1/REPORT_CN.md|17d76d88a5927b19ec130ba75a7b9875e48be9df|
|COTRA_R1/run.py|3296d58f2af2639f709dce484ca7c52f292595db|
|ADS_R1_reconnection/REPORT_CN.md|2f5b99d9555554a3fbbf1c62942df0cf7438b24a|
|ADS_R1_reconnection/ads_r1.py|0fca9ddb0c714763fc81f3449e1031b3340c9cd6|
|ADS_R1_reconnection/supply_choice.py|ef426c79265d0197368c1b2cb97709e1d4ea027f|
|ADS_R1_reconnection/reconnection.py|96b5152f3b4c8e249dc7c60980f711c4640953b1|
|ADS_R1_reconnection/matched_virtual.py|1be6816859fe8b634e171b965d7d72a0ef4cc014|
|ADS_R1_reconnection/certificates.csv|8d212c3834b9aac0c9a67a1bda061b4fdabe9e89|
|ADS_R1_reconnection/worlds.csv|0ae743a6aa190e63c02efe2fd6be0c717f3e2919|
|ADS_R1_reconnection/moderator_by_market.csv|575d792d9ce30971ef0489e05b528d9b6df84878|
|ADS_R1_reconnection/moderator_examples.csv|35fab7c81ad9ab0e71dfa746f251ed567bcad7f3|
|ADS_R1_reconnection/moderator_matched.csv|e29824e0f2c2d28af70ef9ba8dd05a3e4dcd73b6|

## 新增阅读导出

|路径|导出 SHA|原始 SHA|
|---|---|---|
|COTRA_R1/grid_connector_export.csv|1f8ff273e26d787acb153267bda44aae060b5954|e40e44b531c0bd0e5a40c99030bef550dadfd7cf|
|ADS_R1_reconnection/identification_bounds_connector_export.csv|beac97494d99790451490282c013ab78a00656c6|b5eef4f99227acd60b7e908e789895c2aa62d47a|
|ADS_R1_reconnection/matched_virtual_summary_connector_export.csv|bd6f6799c968ff5f212a3e94645b5006cb4523c2|1aecbe2e229234b9f8490f3fe6132ed3e8a0d008|
|ADS_R1_reconnection/moderator_summary_connector_export.csv|a7b11bf8abdef2e72f6f186b1f108ca3a0d86cb9|a9128cd0733e0b4558fc8c9a0124b97ed17b331f|

## 复现入口

COTRA_R1/run.py、ADS_R1_reconnection/ads_r1.py 和 supply_choice.py 可在独立副本直接运行（numpy/pandas/scipy/sqlite3）。reconnection.py 与 matched_virtual.py 必须取得原始 R4C2 ZIP，放在脚本目录上一级；验证 SHA256 后在临时工作目录解压 ADS 原包并复制 R4C2 原包至上一级，禁止覆盖归档输出。所有六轮完整复现应在临时目录解压原 ZIP 并按照各自 REPORT_CN.md 操作。仅报告及 CSV 导出版不能声称已复现。
