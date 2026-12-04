# compare precomputed structural tables on identical role-mask inputs, exact record-value only.
from pathlib import Path
from fractions import Fraction
from itertools import product,combinations
from time import perf_counter
import numpy as np,pandas as pd,zipfile,json,io,hashlib
P=Path(__file__).parent; Z=P.parent/'R4C2_estimator_policy_20261203.zip'
n=12;k=3; masks=np.arange(1<<n); M=(masks[:,None]&(1<<np.arange(n)))!=0; size=M.sum(1); L=np.zeros((n,len(masks)))
from math import comb
for i in range(n):
 lo=masks[~M[:,i]];w=np.array([1/(n*comb(n-1,int(s))) for s in size[lo]]);L[i,lo]=-w;L[i,lo|(1<<i)]=w
T=np.zeros((5,5,5,3))
for r in product(range(1,5),repeat=3):
 for j in range(3):
  o=[r[t] for t in range(3) if t!=j]; T[r+(j,)]=float(sum(((-1)**len(sub)*Fraction(1,r[j]+sum(sub)) for a in range(len(o)+1) for sub in combinations(o,a)),Fraction(0)))
def vs(roles):
 c=size[roles]; w=T[tuple(c.T)]; return np.einsum('tki,tk->i',M[roles],w)
def vd(roles):
 c=size[roles]; crit=c==1; cnt=crit.sum(1);return np.einsum('tki,tk->i',M[roles],crit/np.maximum(cnt[:,None],1)),float((cnt==0).sum())
def ds(roles):
 a=np.all((np.r_[4095,[4095^(1<<i) for i in range(n)]][:,None,None]&roles[None,:,:])!=0,axis=2);q=~a[1:];c=q.sum(0);return (q/np.maximum(c,1)).sum(1),float((c==0).sum())
def sha(roles):return L@np.all((masks[:,None,None]&roles[None,:,:])!=0,axis=2).sum(1)
def ms(f,reps=21):
 f(); out=[]
 for _ in range(reps):
  t=perf_counter();f();out.append((perf_counter()-t)*1e6)
 return np.median(out)
with zipfile.ZipFile(Z) as z:
 pre='R4C2_estimator_policy/';b=z.read(pre+'reconstructed_R4A_markets.json');assert hashlib.sha256(b).hexdigest()=='942e5f0d580367fa0f9262357297cc8b45e62ba56610223ebab278c1cf07acb3';markets=json.loads(b);D=pd.read_csv(io.BytesIO(z.read(pre+'projection_rid_group_price.csv'))).set_index('rid')
rows=[]
for mk in markets:
 seed=mk['seed'];pool=np.array(mk['pool_ids']);cov=np.array([np.isin(pool,s) for s in mk['source_ids']],int);active=np.logical_and.reduce([cov[r*4:r*4+4].sum(0)>0 for r in range(3)])&(D.loc[pool,'price'].to_numpy()>=1)&(D.loc[pool,'price'].to_numpy()<=3000000);cov=cov[:,active];rng=np.random.default_rng(20261203+seed);order=rng.permutation(3);single=cov.copy()
 for r in range(3):
  for j in range(cov.shape[1]):
   selected=rng.choice(np.flatnonzero(cov[r*4:r*4+4,j]));single[r*4:r*4+4,j]=0;single[r*4+selected,j]=1
 for pruned in range(4):
  c=cov.copy()
  for r in order[:pruned]:c[4*r:4*r+4]=single[4*r:4*r+4]
  roles=np.stack([np.sum(c[r*4:r*4+4]*((1<<np.arange(r*4,r*4+4))[:,None]),axis=0) for r in range(3)],axis=1)
  a=vs(roles);p=sha(roles);d,u=vd(roles);dd,uu=ds(roles);assert np.max(abs(a-p))<1e-8 and np.allclose(d,dd) and u==uu
  for name,f,reps in [('shared_SHA',sha,7),('DSC_delete',ds,21),('DSC_structural',vd,21),('role_exact_vector',vs,21)]:rows.append(dict(seed=seed,pruned=pruned,method=name,microseconds=ms(lambda:f(roles),reps)))
r=pd.DataFrame(rows);r.to_csv(P/'timing_vector.csv',index=False);print(r.groupby('method').microseconds.agg(['median','min','max']).to_string());p=r.pivot(index=['seed','pruned'],columns='method',values='microseconds');print('paired exact/DSC deletion ratio', (p.role_exact_vector/p.DSC_delete).describe().to_string());print('paired exact/DSC structural ratio',(p.role_exact_vector/p.DSC_structural).describe().to_string());print('PASS')
