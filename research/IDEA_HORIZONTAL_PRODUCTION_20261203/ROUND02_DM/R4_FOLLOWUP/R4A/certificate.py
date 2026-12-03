from pathlib import Path
import json,itertools
import pandas as pd,numpy as np
P=Path(__file__).resolve().parent; df=pd.read_csv(P/'input/dm_r2a_r3_r4/estate_projection.csv').set_index('rid');df['group']=(df.state=='NSW').astype(int)*2+(df.type!='house').astype(int)
rows=[]
for mkt in json.loads((P/'markets.json').read_text()):
    seed=mkt['seed'];pool=df.loc[mkt['pool_ids']];cal=df.loc[mkt['calibration_ids']];a=cal.groupby('group').size().to_numpy();s=cal.groupby('group').price.var().to_numpy()/1e12;g=pool.group.to_numpy();ids=pool.index.to_numpy();c=[set(x) for x in mkt['source_ids']];
    def records(owners):
        r=[set().union(*(c[i] for i in owners if i//4==k)) for k in range(3)];return r[0]&r[1]&r[2]&set(pool.index[pool.price.between(1,3000000)])
    def count(rec):return np.bincount(df.loc[list(rec),'group'],minlength=4) if rec else np.zeros(4,int)
    def v(rec):return float(np.sum(s*(1/a-1/(a+count(rec))))/4)
    allv=v(records(list(range(12)))); views=[(set(t),records(t)) for t in itertools.product(range(4),range(4,8),range(8,12))]; candidates=[]
    for (aa,A),(bb,B) in itertools.combinations(views,2):
        if len(aa&bb)!=2 or not A or not B or A&B:continue
        U=records(aa|bb);assert U==A|B
        gap=(v(A)+v(B)-v(U))/allv
        if gap>1e-12:candidates.append((gap,aa,bb,A,B,U))
    if candidates:
        gap,aa,bb,A,B,U=max(candidates,key=lambda z:z[0]);rows.append(dict(seed=seed,owners_A=sorted(aa),owners_B=sorted(bb),owners_union=sorted(aa|bb),records_A=sorted(A),records_B=sorted(B),counts_A=count(A).tolist(),counts_B=count(B).tolist(),normalized_v_A=v(A)/allv,normalized_v_B=v(B)/allv,normalized_v_union=v(U)/allv,gap=gap,uniform_error_lower_bound=gap/3))
pd.DataFrame(rows).to_csv(P/'additivity_certificates.csv',index=False)
print('certificates',len(rows));print(pd.DataFrame(rows)[['seed','owners_A','owners_B','counts_A','counts_B','gap','uniform_error_lower_bound']].to_string(index=False))
