from pathlib import Path
import zipfile,io,hashlib,json
import numpy as np,pandas as pd
P=Path(__file__).parent; Z=P.parent/'R4C2_estimator_policy_20261203.zip'
assert Z.exists(); z=zipfile.ZipFile(Z); assert z.testzip() is None
prefix='R4C2_estimator_policy/'
def get(name):return z.read(prefix+name)
b=get('reconstructed_R4A_markets.json');assert hashlib.sha256(b).hexdigest()=='942e5f0d580367fa0f9262357297cc8b45e62ba56610223ebab278c1cf07acb3'
markets=json.loads(b); D=pd.read_csv(io.BytesIO(get('projection_rid_group_price.csv'))).query('price>0').set_index('rid');D['x']=D.price/1e6
masks=np.arange(4096);bits=(masks[:,None]>>np.arange(12))&1;tol=1e-12
risk=pd.concat([pd.read_csv(io.BytesIO(get(f'equal_information_coalitions_{a}_{a+3}.csv.gz')),compression='gzip').query("mode=='exact'") for a in range(0,12,3)],ignore_index=True)
methods=['all_labels_weighted','all_labels_shrink','all_labels_oracle_shrink']; rows=[]; matches=[]; examples=[]; R4Bcount=0; oldneg=0
for mk in markets:
 seed=mk['seed'];pool=np.array(mk['pool_ids']);g=D.loc[pool,'group'].to_numpy();cover=np.array([np.isin(pool,z) for z in mk['source_ids']],int);prod=np.ones((4096,len(pool)),bool)
 for k in range(3):prod&=(bits[:,4*k:4*k+4]@cover[4*k:4*k+4]>0)
 C=prod@np.eye(4,dtype=int)[g];assert C[-1].sum()==[167,149,162,159,173,161,158,159,152,155,151,166][seed]
 cal=D.loc[mk['calibration_ids']].groupby('group');a=cal.size().to_numpy();K=cal.x.var().to_numpy()/4
 vB=(K*(1/a-1/(C+a))).sum(1)
 rr={}; lookup={tuple(c):i for i,c in enumerate(C)}
 for m in methods:
  tab=risk[(risk.seed==seed)&(risk.method==m)].sort_values('mask');assert np.array_equal(tab['mask'],masks)
  rr[m]=[tab.risk_noh.to_numpy(),tab.risk_h.to_numpy()]
  for r in rr[m]:assert max(abs(r-r[np.array([lookup[tuple(c)] for c in C])]))<1e-12
 data=[]
 for i in range(12):
  for j in range(i+1,12):
   if i//4==j//4:continue
   s=masks[(bits[:,i]==0)&(bits[:,j]==0)];si=s+(1<<i);sj=s+(1<<j);sij=si+(1<<j)
   n=C[s];x=C[si]-n;y=C[sj]-n;d=C[sij]-n-x-y;assert (d>=0).all()
   dx=x.sum(1);dy=y.sum(1);dd=d.sum(1);active=(dx>0)&(dy>0);base=vB[sij]-vB[si]-vB[sj]+vB[s];R4Bcount+=int((dd>0).sum());oldneg+=int(((dd>0)&(base< -tol)).sum())
   virtual=np.array([lookup.get(tuple(c),-1) for c in n+x+y]);ok=virtual>=0
   for h in [0,1]:
    ints=[];counter=[]
    for m in methods:
     r=rr[m][h];ints.append(-r[sij]+r[si]+r[sj]-r[s]);counter.append(np.where(ok,-r[np.maximum(virtual,0)]+r[si]+r[sj]-r[s],np.nan))
    w,sh,orc=ints;wc,sc,oc=counter
    df=pd.DataFrame(dict(seed=seed,i=i,j=j,mask=s,H=h,x=dx,y=dy,d=dd,active=active,R4B=base,weighted=w,shrink=sh,oracle=orc,virtual_available=ok,virtual_weighted=wc,virtual_shrink=sc,virtual_oracle=oc))
    data.append(df)
 df=pd.concat(data,ignore_index=True)
 # primary: pair contexts with both solo gains, negative under weighted baseline; positive vs zero production. Also all R4B negative context diagnostics.
 for h in [0,1]:
  f=df[df.H==h]
  for group,cond in [('d_positive',f.d>0),('d_zero',f.d==0),('d_0_5pct',(f.d>0)&(f.d/(f.x+f.y+f.d)<=.05)),('d_5_15pct',(f.d/(f.x+f.y+f.d)>.05)&(f.d/(f.x+f.y+f.d)<=.15)),('d_15_30pct',(f.d/(f.x+f.y+f.d)>.15)&(f.d/(f.x+f.y+f.d)<=.30)),('d_over30pct',f.d/(f.x+f.y+f.d)>.30),('R4B_negative',(f.d>0)&(f.R4B< -tol))]:
   a=f[cond];a=a[a.active];neg=a[a.weighted< -tol]
   rows.append(dict(seed=seed,H=h,group=group,contexts=len(a),weighted_negative=len(neg),reversal=int((neg.shrink>tol).sum()),oracle_reversal=int((neg.oracle>tol).sum()),shrink_positive=int((a.shrink>tol).sum())))
  # exact local additive comparison: same n,x,y and calibration; virtual count is observed elsewhere in same market
  a=f[(f.d>0)&f.active&f.virtual_available];b=a[(a.weighted< -tol)&(a.virtual_weighted< -tol)];s=b.shrink>tol;c=b.virtual_shrink>tol;os=b.oracle>tol;oc=b.virtual_oracle>tol
  matches.append(dict(seed=seed,H=h,positive_active=int(((f.d>0)&f.active).sum()),virtual_available=len(a),both_negative=len(b),both_reverse=int((s&c).sum()),join_only=int((s&~c).sum()),virtual_only=int((~s&c).sum()),neither=int((~s&~c).sum()),oracle_both=int((os&oc).sum()),oracle_join_only=int((os&~oc).sum()),oracle_virtual_only=int((~os&oc).sum()),oracle_neither=int((~os&~oc).sum())))
  if h==1:
   a=f[(f.d>0)&f.active&(f.R4B< -tol)&(f.weighted< -tol)&(f.shrink>tol)]
   if len(a):examples.append(a.sort_values(['i','j','mask']).iloc[0].to_dict())
 print('seed',seed,'PASS',flush=True)
assert R4Bcount==515427 and oldneg==125578,(R4Bcount,oldneg)
r=pd.DataFrame(rows);r.to_csv(P/'moderator_by_market.csv',index=False);agg=r.groupby(['H','group']).sum(numeric_only=True).drop(columns='seed');agg['reversal_rate']=agg.reversal/agg.weighted_negative;agg['oracle_rate']=agg.oracle_reversal/agg.weighted_negative;agg.to_csv(P/'moderator_summary.csv');print('R4B replication',R4Bcount,oldneg);print(agg.to_string());q=pd.DataFrame(matches);q.to_csv(P/'moderator_matched.csv',index=False);print(q.groupby('H').sum(numeric_only=True).drop(columns='seed').to_string());pd.DataFrame(examples).to_csv(P/'moderator_examples.csv',index=False);print('PASS')
