# 完整原始包清单及传输状态

所有以下 ZIP 在本轮容器中经过 zipfile.testzip()，无坏成员。SHA-256 为原始本地包，不是 GitHub 上已提交文本的 SHA。由于执行环境 DNS 无法连接 GitHub，当前使用 GitHub 接口传输文本；不把未传输的二进制包视为已上传。

| 原始文件 | 字节 | SHA-256 |
|---|---:|---|
| E0_E1_reproduction.zip | 45372 | 26592d90858b995fe7b34cbe9091ccf5845e6b23534e2401e41b0333dfb05574 |
| E2_E4_joint_production.zip | 132831 | 621185158e8047affae30232d95e9cd20e25652cc60354f3ffd8986fdf9e338f |
| E5_controlled_structure.zip | 585255 | a1e0f2a0554e535befaf04c811ff91ed9b09de6c8aa6d832d82e107b5b6546c3 |
| Round02_DM_R1.zip | 9921 | 306390ac81db9c410128e2d259eda69edda49aa584d5388f07091653469a1cb7 |
| Round02_DM_R1_R2_reproduction_20261203.zip | 302966 | dc16dc7aa3dd81faa8e16694e22341ae3fa6d407586633465697825b8f7d10d2 |
| Round02_DM_R2A_R3_R4.zip | 57857 | 793c4b595e5e04db4355148b805231a7b6811467ee7fd8a381d625155cae96b6 |

R2A_R3_R4 中已逐项核验与原始包相同的 Git blob：
- run.py 1bea72aa48ff98e9148dcfc49a2e895267b46084
- j_exg_original.py 46e7dddffea86639d92532a10ac47d8e7603b375
- estate_projection.txt 45b284c9b0790dcd108a4f0345d209baec63e8d0
- estate_projection.csv b228de6e00cd1b237b703dbab87034de5e9b4ab1
- r3_results.csv 6caf50fbef23eaa3f7573f8329cb4f526e546764
- r3_factor_summary.csv 906029cc5350221df3cd066a458192f0dcca47ac
- r2a_validation.csv a9c720b9274f2e4c51cf1608146a83af7463483a
- r3_summary.csv c1bdb744ab65f4412a25adb75f7a276082f077f2
- REPORT_CN.md e386bb1eca58bccdad3e4c71f8dec4e01dd4dc5e

原始 r2a_r4_results.csv Git blob 70d3cd82fff10b7c533599772bb7a2e21564bf4c，当前提交的是浮点显示精度转换后的 connector_export 版本，不是该 blob。原始 r2a_r4_summary.csv blob 944db457f67a4cda13d3484658ef1110ba9c9487。复跑生成的 CSV 及市场样例不要覆盖历史输出，应另存。
