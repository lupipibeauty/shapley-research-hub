import pandas as pd
from pathlib import Path
P=Path(__file__).resolve().parent; R=P.parent
x=pd.read_csv(R/'pack/R64-2C/results/mixed.csv.gz',usecols=['month','cell','seller','route','intersection'])
maps={}
for period,month in [('winter','2018-02'),('summer','2018-08')]:
 y=x[x.month==month].copy()
 y['code'], names=pd.factorize(y.seller,sort=True)
 y['route']=y.route.str.split('_').str[-1].astype(int)
 z=y[y.intersection>0][['cell','code','route','intersection']].rename(columns={'code':'seller'}).sort_values(['cell','seller','route']).reset_index(drop=True)
 u=pd.read_csv(R/f'R664/{period}/matrix.csv').sort_values(['cell','seller','route']).reset_index(drop=True)
 pd.testing.assert_frame_equal(z,u,check_dtype=False)
 maps[period]={name:i for i,name in enumerate(names)}
pd.DataFrame([(i,maps['summer'].get(n,-1)) for n,i in maps['winter'].items()],columns=['winter','summer']).to_csv(P/'period_id_crosswalk.csv',index=False)
print('Verified both period matrices from prior derived table; anonymous IDs mapped.')
