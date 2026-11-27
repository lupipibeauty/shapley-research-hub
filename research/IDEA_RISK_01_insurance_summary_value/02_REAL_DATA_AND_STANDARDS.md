# 可获得的数据结构和真实数据库
| 来源 | 真实/标准 | 可用于什么 | 不足 |
|---|---|---|---|
| PERILS 2019 官方8行 CRESTA×LOB 暴露摘录 | 真实公开汇总 | 固定产品字段、验证统计规格 | 非提供者明细；全部地区需订阅 |
| PERILS Losses 公开事件/国家损失 | 真实汇总 | 事件表/国家级损失比较 | 细粒度订阅；无提供者 ID |
| OED 2.5.9 和更新的开放标准 | 标准及示例 | loc/acc/保额及地区与LOB字段 | 标准不是实际机构交易数据 |
| ORD 标准及 Oasis demo 模型输出 | 标准/示例 | ELT/PLT/EPT 等模拟损失报表 | 不是 PERILS 历史行业损失 |
| FEMA OpenFEMA NFIP Claims/Policies | 真实大规模脱敏保单/赔付交易，公开 API | 真实保额、赔付、时间、地区，做独立外部验证 | 大量脱敏，未提供可审计跨保险公司经济控制 ID |
| NOAA Storm Events | 真实事件/CSV | 灾害时间、区域与公开损失 | 与保险理赔非一一可验证联接 |
| GEM/OpenQuake | 开放部分模型与风险资料 | 风险暴露、震灾模型拓展 | 特定资产授权不同，非商业机构分账 |
| CLIMADA | 开源框架和示范资料 | 灾害、暴露、影响模型 | 不是实际保险机构损失数据 |
| CatIQ | 真实商业产品，需订阅 | 官方行业比较、商业模式 | 缺实际成员分账资料 |
 
**优先数据工作**：保留现有 PERILS 官方8行及OED校准构造作为结构锚点；从 OpenFEMA 官方 API 实际获取可验证的小样本并保存版本/哈希/字典；与 NOAA 的事件匹配必须标注不确定性。机构玩家先合成且显式标注，不能将政府脱敏数据中的地区视为真实保险公司。
 
主要入口：
- https://www.perils.org/products/industry-exposure-and-loss-database
- https://www.perils.org/losses
- https://github.com/OasisLMF/ODS_OpenExposureData
- https://github.com/OasisLMF/ODS_OpenResultsData
- https://catalog.data.gov/dataset/fima-nfip-redacted-claims-openfema
- https://catalog.data.gov/dataset/fima-nfip-redacted-policies-openfema
- https://www.ncei.noaa.gov/access/storm-events-database/
- https://docs.openquake.org/global_risk_model/
- https://github.com/CLIMADA-project/climada_python