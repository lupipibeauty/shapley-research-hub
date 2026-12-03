# Targeted matched local counterfactual; select using count structure only, before accessing risk outcomes.
from pathlib import Path
import zipfile,io,json,hashlib,itertools
import numpy as np,pandas as pd
P=Path(__file__).parent; Z=P.parent/'R4C2_estimator_policy_20261203.zip';z=zipfile.ZipFile(Z);prefix='R4C2_estimator_policy/'
def get(f):return z.read(prefix+f)
b=get('reconstructed_R4A_markets.json');assert hashlib.sha256(b).hexdigest()=='942e5f0d580367fa0f9262357297cc8b45e62ba56610223ebab278c1cf07acb3'
markets=json.loads(b);D=pd.read_csv(io.BytesIO(get('projection_rid_group_price.csv'))).query('price>0').set_index('rid');D['x']=D.price/1e6; G=D.groupby('group');p=G.size().to_numpy()/len(D);mu=G.x.mean().to_numpy();var=G.x.var(ddof=0).to_numpy();xs=[D.loc[D.group==g,'x'].to_numpy() for g in range(4)];theta=p@mu
# use exact original formula source; execute only function definitions (no main experiment)
source=get('run.py').decode();exec(source[source.index('def coeff('):source.index('def close_min(')])
mask=np.arange(4096);bits=(mask[:,None]>>np.arange(12))&1;tol=1e-12;out=[];summary=[]; max_error=0
for mk in markets:
 seed=mk['seed'];pool=mk['pool_ids'];g=D.loc[pool,'group'].to_numpy();cov=np.array([np.isin(pool,x) for x in mk['source_ids']],int);A=np.ones((4096,len(pool)),bool)
 for k in range(3):A&=(bits[:,4*k:4*k+4]@cov[4*k:4*k+4]>0)
 C=A@np.eye(4,dtype=int)[g];cases=[]
 for i,j in itertools.combinations(range(12),2):
  if i//4==j//4:continue
  s=mask[(bits[:,i]==0)&(bits[:,j]==0)];si=s+(1<<i);sj=s+(1<<j);sij=si+(1<<j);x=C[si]-C[s];y=C[sj]-C[s];d=C[sij]-C[s]-x-y;keep=(x.sum(1)>0)&(y.sum(1)>0)&(d.sum(1)>0)
  cases.extend((i,j,int(s0)) for s0 in s[keep])
 rng=np.random.default_rng(1204202600+seed);idx=rng.choice(len(cases),1024,replace=False);case=np.array([cases[i] for i in idx]);i,j,s=case.T;si=s+(1<<i);sj=s+(1<<j);sij=si+(1<<j);virtual=C[si]+C[sj]-C[s];real=C[sij];assert np.all(real>=virtual)
 # only after selecting cases load actual risks
 tab=pd.read_csv(io.BytesIO(get(f'equal_information_coalitions_{seed//3*3}_{seed//3*3+3}.csv.gz')),compression='gzip').query("mode=='exact' and seed==@seed")
 rr={m:tab[tab.method==m].sort_values('mask').risk_h.to_numpy() for m in ['all_labels_weighted','all_labels_shrink','all_labels_oracle_shrink']}
 # exact same original seeds and draws as C2, H present (exact p); generate same nested label draws even though H uses p
 rng=np.random.default_rng(2026120350+seed);nu,ix=np.unique(np.vstack([virtual,real])+16,axis=0,return_inverse=True);q=nu/nu.sum(1,keepdims=True);tau=var/nu
 weighted=risk(coeff(nu,p,mu,var,0),1);cf=coeff(nu,p,mu,var,0);oracle=risk(cf,choose(*cf[1:]));vals=[]
 for b in range(4):
  pp=np.stack([rng.choice(x,size=(128,16)) for x in xs],axis=-1);pm=pp.mean(1);pv=pp.var(1,ddof=1);rng.multinomial(130,p,size=128);rng.multinomial(130,p,size=128)
  a=coeff(nu[None,:,:],p[None,None,:],pm[:,None,:],pv[:,None,:],0);t=choose(*a[1:]);w=(1-t[...,None])*q+t[...,None]*p;vals.append(((w@mu-theta)**2+(w*w*tau).sum(-1)).mean(0))
 shrink=np.mean(vals,axis=0);rec=dict(seed=seed,i=i,j=j,mask=s,d=(real-virtual).sum(1),x=(C[si]-C[s]).sum(1),y=(C[sj]-C[s]).sum(1))
 for name,rv in [('weighted',weighted),('shrink',shrink),('oracle_shrink',oracle)]:
  r=rr['all_labels_'+name];rv=rv[ix];err=max(abs(rv[1024:]-r[sij]));max_error=max(max_error,err);assert err<1e-12
  base=r[si]+r[sj]-r[s];rec[name]=base-r[sij];rec[name+'_virtual']=base-rv[:1024]
 df=pd.DataFrame(rec);df['eta']=(df.shrink-df.shrink_virtual)-(df.weighted-df.weighted_virtual);df['eta_oracle']=(df.oracle_shrink-df.oracle_shrink_virtual)-(df.weighted-df.weighted_virtual);out.append(df)
 a=df[(df.weighted< -tol)&(df.weighted_virtual< -tol)];s1=a.shrink>tol;s0=a.shrink_virtual>tol;so=a.oracle_shrink>tol;sv=a.oracle_shrink_virtual>tol
 summary.append(dict(seed=seed,pool=len(cases),sample=len(df),both_negative=len(a),both_reverse=int((s1&s0).sum()),join_only=int((s1&~s0).sum()),virtual_only=int((~s1&s0).sum()),neither=int((~s1&~s0).sum()),oracle_both=int((so&sv).sum()),oracle_join_only=int((so&~sv).sum()),oracle_virtual_only=int((~so&sv).sum()),oracle_neither=int((~so&~sv).sum()),eta_positive=int((df.eta>tol).sum()),eta_negative=int((df.eta< -tol).sum()),eta_oracle_positive=int((df.eta_oracle>tol).sum()),eta_oracle_negative=int((df.eta_oracle< -tol).sum()),eta_mean=df.eta.mean(),eta_oracle_mean=df.eta_oracle.mean()))
 print('seed',seed,'PASS',len(a),flush=True)
q=pd.concat(out,ignore_index=True);q.to_csv(P/'matched_virtual_contexts.csv.gz',index=False,compression='gzip');r=pd.DataFrame(summary);r.to_csv(P/'matched_virtual_summary.csv',index=False);print(r.drop(columns=['seed','eta_mean','eta_oracle_mean']).sum().to_string());print('eta means',q.eta.mean(),q.eta_oracle.mean(),'max historical risk reconstruction error',max_error);print('PASS')
