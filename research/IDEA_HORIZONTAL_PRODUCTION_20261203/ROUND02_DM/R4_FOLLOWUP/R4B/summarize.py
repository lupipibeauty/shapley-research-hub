from pathlib import Path
import pandas as pd
p=Path(__file__).parent;d=pd.read_csv(p/'pair_context.csv');g=pd.read_csv(p/'stratum_context.csv');a=[]
for scale,b in d[d.cross_role].groupby('prior_scale'):
 z=g[(g.cross_role)&(g.prior_scale==scale)];a.append(dict(prior_scale=scale,positive_contexts=b.count_positive.sum(),reversals=b.strict_flip.sum(),reversal_rate=b.strict_flip.sum()/b.count_positive.sum(),shapley_context_weighted_rate=b.flip_weight.sum()/b.positive_weight.sum(),positive_pair_SII=(b.stat_SII>1e-12).sum(),negative_pair_SII=(b.stat_SII< -1e-12).sum(),stratum_positive=z.stratum_positive.sum(),stratum_reversals=z.stratum_flip.sum(),pure_complement=z.pure_complement.sum()))
pd.DataFrame(a).to_csv(p/'scale_summary.csv',index=False)
