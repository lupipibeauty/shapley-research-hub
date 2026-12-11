# SR001 完整精读：Data Evaluation: Mechanisms and Implications
整合日期2026-12-12。唯一现行精读报告，整合R16–R24与后续对话。证据：FULL_MODEL_CHECKED / PARTIAL_COVERAGE。34页主文工作稿的研究路线、模型、命题与扩展已读；39页在线附录已获取并初步核对，未独立复现全部证明及实验。未确认新理论缺口。

## 1 来源、问题发现和贡献
Hong Zheng, Lin Tian, Guo Li, Management Science, online 2026-07-13，DOI 10.1287/mnsc.2025.01256。用户上传34页稿；SSRN记录2026-02-26修订，未逐式比对正式刊载版。
- 主文：https://pubsonline.informs.org/doi/10.1287/mnsc.2025.01256
- 官方附录：https://pubsonline.informs.org/doi/suppl/10.1287/mnsc.2025.01256/suppl_file/mnsc.2025.01256.sm1.pdf
- 工作稿：https://papers.ssrn.com/sol3/Delivery.cfm/4624315.pdf?abstractid=4624315&mirid=1

§1–2 pp3–9：数据购买前难以判断价值，充分展示又可能提前提供信息。本文选定卖方向下游竞争对手出售历史销售数据的场景，分析如何通过销售行为使买方识别价值，免费样本的作用及卖方评价意愿。作者所称缺口为价值事前不可验证时卖方调整销售决策使买方识别价值，结合数据无形性、可分割性；不是首次研究信息出售、免费样本、信号博弈或竞争者数据交易。这是作者的贡献定位，非独立文献创新审计。

## 2 研究设计的优点
先从实际决策推导价值，再完全信息对不完全信息；先无样本再有样本；在评价成功前提下比较两机制，再对比分离与混同，最后分别改变信息关系、平台、下游利益关系。只用两个类型就形成多组有明确目的的对照。评价是否准确、交易是否改善、卖方是否愿意评价分别研究，不假定三者一致。

## 3 §3 模型与时序（pp9–13）
卖方s为现有零售商，买方b为新进入零售商，产品逆需求Eq1：
\[
p_i=a+\theta-q_i-\gamma q_j.
\]
θ~N(0,σ)，σ为需求方差而非标准差；σ_L<σ_H，β=P(L)。卖方知道σ，买方只知道候选类型及先验；两方不知道真实θ。高低类型是需求不确定程度，不是数据质量。σ在产品市场开始时对买方公开。主分析0<γ<2/3；风险中性、经营成本归零。数据可复制、可分割，卖方保留全量1。
无样本：卖方提出真实付费出售量x及总价p_d，买方接受/拒绝。有样本：先免费x1，再付费x2≤1−x1，拒绝购买仍可使用样本。后续预测 S_s=θ+ε_s, S_b=θ+ε_b，Var(ε_s)=1，Var(ε_b)=1/x（有样本用x1+x2），无数据为无信息极限。误差彼此及与θ不相关，条件均值采用联合正态结构。双方同时确定产品销量。模型将x作为可观察、可执行的交易行为，未设声称量、真实交付量、总量核验及事后补购机制。样本和付费数据预测能力同质，双方分析能力对称，无替代数据。

## 4 §4 推导及命题1–6（pp14–25）
逆向归纳：先解产品销量，再算经营利润，最后解数据交易。Eq2–4给最优反应
\[
q_i=\tfrac12(a+E[\theta|S_i]-\gamma E[q_j|S_i]).
\]
令A=σ/(1+σ), B=xσ/(1+xσ)，Eq5线性策略q_s=M0+M1 S_s, q_b=N0+N1 S_b；M0=N0=a/(2+γ)，2M1=A(1−γN1), 2N1=B(1−γM1)。令D=4+4(1+x)σ+x(4−γ²)σ²，Eq6给M1=σ[2+x(2−γ)σ]/D，N1=xσ[2+(2−γ)σ]/D。利用最优反应，Eq7经营利润可紧凑写为Π_s=[a/(2+γ)]²+(σ+1)M1²，Π_b=[a/(2+γ)]²+(σ+1/x)N1²。正态无界及线性策略未显式施加非负销量，是近似边界。
\[
T(\sigma,x)=\Pi_b(\sigma,x)-\Pi_b(\sigma,0)=
\frac{x\sigma^2(1+x\sigma)[2+(2-\gamma)\sigma]^2}{D^2}.
\]
Lemma1: T_x>0, T_σ>0, T_γ<0, T_xx<0, T_xσ>0, T_xγ<0（模型适用域内）。决策价值不是需求方差、数量或预测精度本身。

### 4.1 无样本
Prop1完全信息：p=T，卖方最大化Π_s+T。数据收入增加超过竞争优势损失，x*=1；Eq8买方净利润Π_b(σ,0)，经营增量被支付抵消。
Prop2不完全信息分离：全量高价诱使L冒充H。候选A=(1,T_L(1))，B=(x_H,T_H(x_H))；真实类型决定经营利润、买方信念决定价格。令d=T_L(1)−T_H(x_H)，Δ_i=Π_s(σ_i,x_H)−Π_s(σ_i,1)，双向在轨IC为Δ_L≤d≤Δ_H。H少卖不是设定，L可模仿却不获利，H因保留竞争优势得到更多补偿。LMSE选择H最有利分离均衡，L的IC绑定。少卖的经营优势随x下降，模仿总利润随x增加，不能混淆。还需离轨信念及完整均衡证明。
数值重核：a=1,γ=.5,σL=.5,σH=1（自选γ，非论文实测），按公式二分求根x_H=.19088202227。
|x|Π_s(L,x)|T_L(x)|T_H(x)|L冒充H总利润|H真实类型总利润|
|---:|---:|---:|---:|---:|---:|
|.1|.200761|.005012|.017500|.218261|.297564|
|.190882|.200016|.009185|.030989|.231006|.307335|
|.5|.197920|.021183|.065152|.263072|.332410|
|1|.195503|.035503|.098765|.294268|.357531|
L如实全量总利润.231006，H假装L全量总利润.294268。H分离总利润低于完全信息.357531。H同量价值高不意味着分离总价高（.030989<.035503）。旧教学例半量L估值约209修正为212（统一放大10000倍）。不把数值核验当一般证明。
### 4.2 有样本
Prop3：给定免费量x1且价值已知，卖全部剩余x2=1−x1，p=T_i(1)−T_i(x1)，因拒绝后可用样本。Prop4完全信息x1*=0。Prop5不完全信息下H提供正样本，L不提供，均卖出剩余；L的IC为T_H(1)−T_H(x1H)≤T_L(1)，最终全量使经营利润相抵。主模型样本数量识别类型，内容直接传递信息的功能性样本在附录B V扩展。免费样本本身有使用价值。
### 4.3 两种分离机制比较
Prop6有样本时H付费量、支付额、最终产品消费者剩余更高，H总利润更低；L利润不变。利用绑定IC，p_F=T_L(1), p_N=T_L(1)−Δ_L；支付额增量Δ_L不足以补偿H经营损失Δ_H。不是仅从量大推得价格高。CS由§3脚注11二次消费效用减商品支付及Eq1代入得(q_s²+q_b²+2γq_sq_b)/2，对预测信号及类型取期望；预期CS随买方数据量增加，不意味着每个状态价格必降、社会总福利必增。CS是最终产品消费者的净效用，不是数据买方利润，不直接进入卖方目标。
待核：脚注19说买方对样本选项无差异，但依Prop3购买条件，有样本时H买方净利润为Π_b(H,x1H)，无样本为Π_b(H,0)，Lemma1表明正样本前者更高。需核对正式版/附录及样本权利；不沿用脚注为确定结果。Eq10卖方项符号与Eq7/Eq9代入的一致性亦待核。

## 5 §5 评价是否有利（pp25–27）
Prop7混同定义为两类型选择相同可观察(x,p)，后验等于先验；不是所有市场都被假定同量，亦非任意x都满足均衡。买方预期值p_pool=βT_L(x)+(1−β)T_H(x)，风险中性购买门槛。固定同量下H折价β(T_H−T_L)，L溢价(1−β)(T_H−T_L)。40/100元和β=.4得76元只是教学设定。
Prop8固定无样本，按LMSE比较可持续均衡中H最大利润。令x_p为混同、x_h为分离量，H的混同减分离利润=[T_H(x_p)−T_H(x_h)]−β[T_H(x_p)−T_L(x_p)]+[Π_s(H,x_p)−Π_s(H,x_h)]，分别对应更多销售、估值折损、经营优势变化。β≤βbar时选混同，两类弱偏好混同，x_h<x_p≤1；β>βbar时选分离，H严格偏好分离，L在混同可维持时弱偏好混同。阈值不固定为.5。混同被选区域内，评价使H情形CS下降，L情形增加或不变。脚注15明确另一均衡精炼（直观准则）排除混同；Prop8具有均衡精炼依赖性。均衡为单轮先后行动的理论结果，不需市场反复交易形成。

## 6 §6 扩展（pp28–30）
6.1 预测误差协方差ρ≥0（非相关系数），总数据量z>0时ρ≤1/√z。双方原本共享θ；引入ρ后E[S_b|S_s]=(σ+ρ)/(σ+1)S_s，改变对竞争对手预测的推断，不改变自身误差方差。弱竞争解析，较强竞争参数网格数值支持。ρ上升使T与边际T下降，H付费量下降（有样本则免费量增），L全量不变，两类分离利润下降，分离更可能被选。不是一般多源报告相关性定理。
6.2 平台抽佣αp，卖方Π_s+(1−α)p，限制α<[2+(2−3γ)σ_H]/[2+(2−γ)σ_H]。主结果定性保持。评价成功时平台偏好样本、H卖方不愿；低类型先验相对低时平台也可能偏好不评价。平台被动、费率外生，不是平台最优政策。
6.3 互补品−1<γ<0，无样本分离不维持；有样本分离存在但LMSE选择混同。说明下游竞争是关键。独立供应商不等于互补品。R18 γ=0边界：T=σ²x/[4(1+xσ)]；σL=.5,σH=1时T_L(1)=1/24,T_H(1)=1/8，候选x_H=.2或x1H=.5均获得1/24，两类IC仅弱成立，严格利润差消失。此为自己的边界推论，不宣称所有非竞争市场无分离。

## 7 用户质疑及裁决
|质疑|原文依赖|实际影响|
|---|---|---|
|声称10%，实际卖100%|真实x可观察、可执行|固定价格多交付无额外收入且损害竞争优势；若实际交付重新定价或总量未知，需重新定义信念和交易；可虚报不等于获利，不能直接反驳命题|
|低类型为何不能报高价|买方观察完整交易方案，报价是策略|信念决定是否接受，p=T(推断类型,x)是分离成交结果而非先识别再报价|
|买方如何知道真实类型|候选价值函数、博弈结构公共知识|仅解决已知价值函数下类型识别，不是价值函数本身未知的评价|
|高价值为何反而少卖|两类经营优势差异|下游竞争是核心，互补扩展已显示结论改变|
|正态分布理想化|需求冲击正态而非价值正态|应审计价值函数性质，不能简单把多指标都设正态|
|比例能代表信息吗|同质、连续可分，噪声1/x|分层统计、比率、重叠和可推导关系使数量不等于任务信息|
|先少卖再补购|单轮，未考虑补购和再议价|需要承诺/动态模型|
|混同是否必然成立|LMSE选择及离轨信念|不是普遍市场规律|
以上主要是适用性和机制前提审计，不证明原命题数学错误。

## 8 作者明确局限与跨文献对照
§7 p31：多卖方、多买方、主动平台、买方替代来源、异质分析能力未解决。SR005安全计算保障约定计算与承诺输入，不自动证明统计代表性、真实σ或私人输入真实性。理想外生、零成本、无额外任务信息的可信σ证书可回到Prop1，但自愿采用另论。SR002研究免费信息、信念与样本价值；SR013研究多卖方样本质量与采购拍卖。SR001特色是数据交易同时影响卖方自身下游经营利润。独立统计供应商不应照搬竞争优势和数量信号。

## 9 对统一模型的吸收
沿用R15四层路线和R07–R14已有结果，使用R=Q(D_s)、买方已有信息I和具体决策收益推导W；分别比较价值已知/未知、目录/质量/真实内容/任务评价、固定价格/卖方选择披露/披露后报价。先明确信息对最优行动的影响，再求交易收益；不把先验或收益函数可得性当作当然。评价认知与实际使用要分开，退出也可能得到任务收益；不以提高成交率等同福利。V0.7新增有限行动共同最优判据及基准对照设计，标准信息价值分解和收入上界已有记录，非新发现。下一步冻结行业基准报告及任务，复用历史实验，不重复建立多源高斯模型。未确认创新缺口。

## 10 历史来源
原分轮笔记可在整理前的固定提交中查看，整合以本报告核对结果为准。
- [R16_SR001_SOURCE_RECOVERY_AND_READING_PLAN_CN.md](https://github.com/lupipibeauty/shapley-research-hub/blob/4e81a00e512aa63742481dfceeca2f8b5665c160/research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/reviews/R16_SR001_SOURCE_RECOVERY_AND_READING_PLAN_CN.md)
- [R17_SR001_MAIN_CONTRIBUTIONS_AND_RESEARCH_LOGIC_CN.md](https://github.com/lupipibeauty/shapley-research-hub/blob/4e81a00e512aa63742481dfceeca2f8b5665c160/research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/reviews/R17_SR001_MAIN_CONTRIBUTIONS_AND_RESEARCH_LOGIC_CN.md)
- [R18_SR001_SR005_COMPETITION_AND_VERIFICATION_CN.md](https://github.com/lupipibeauty/shapley-research-hub/blob/4e81a00e512aa63742481dfceeca2f8b5665c160/research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/reviews/R18_SR001_SR005_COMPETITION_AND_VERIFICATION_CN.md)
- [R19_SR001_EXACT_RESEARCH_GAP_AND_EVALUATION_DISTRIBUTION_CN.md](https://github.com/lupipibeauty/shapley-research-hub/blob/4e81a00e512aa63742481dfceeca2f8b5665c160/research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/reviews/R19_SR001_EXACT_RESEARCH_GAP_AND_EVALUATION_DISTRIBUTION_CN.md)
- [R20_SR001_PROP1_PROP2_INCENTIVE_WALKTHROUGH_CN.md](https://github.com/lupipibeauty/shapley-research-hub/blob/4e81a00e512aa63742481dfceeca2f8b5665c160/research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/reviews/R20_SR001_PROP1_PROP2_INCENTIVE_WALKTHROUGH_CN.md)
- [R21_SR001_OBSERVABLE_QUANTITY_AND_SIGNAL_INCENTIVES_CN.md](https://github.com/lupipibeauty/shapley-research-hub/blob/4e81a00e512aa63742481dfceeca2f8b5665c160/research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/reviews/R21_SR001_OBSERVABLE_QUANTITY_AND_SIGNAL_INCENTIVES_CN.md)
- [R22_SR001_PROP2_ASSUMPTION_AND_EXTERNAL_VALIDITY_AUDIT_CN.md](https://github.com/lupipibeauty/shapley-research-hub/blob/4e81a00e512aa63742481dfceeca2f8b5665c160/research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/reviews/R22_SR001_PROP2_ASSUMPTION_AND_EXTERNAL_VALIDITY_AUDIT_CN.md)
- [R23_SR001_SECTIONS4_5_ANALYSIS_LOGIC_AND_TRANSFER_CN.md](https://github.com/lupipibeauty/shapley-research-hub/blob/4e81a00e512aa63742481dfceeca2f8b5665c160/research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/reviews/R23_SR001_SECTIONS4_5_ANALYSIS_LOGIC_AND_TRANSFER_CN.md)
- [R24_SR001_SECTIONS5_6_EQUILIBRIUM_AND_EXTENSIONS_CN.md](https://github.com/lupipibeauty/shapley-research-hub/blob/4e81a00e512aa63742481dfceeca2f8b5665c160/research/IDEA_STAT_REPORT_VALUE_DISCOVERY_20261206/reviews/R24_SR001_SECTIONS5_6_EQUILIBRIUM_AND_EXTENSIONS_CN.md)
