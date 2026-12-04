from pathlib import Path
from itertools import product, combinations
from math import comb
from fractions import Fraction
from functools import lru_cache
from time import perf_counter
import numpy as np,pandas as pd,sqlite3,zipfile,io,json,hashlib
P=Path(__file__).parent
Z=P.parent/'R4C2_estimator_policy_20261203.zip'
@lru_cache(None)
def setup(n):
 m=np.arange(1<<n); L=np.zeros((n,len(m))); sizes=np.array([int(x).bit_count() for x in m]);
 for i in range(n):
  lo=m[(m&(1<<i))==0]; w=np.array([1/(n*comb(n-1,int(k))) for k in sizes[lo]]); L[i,lo]=-w; L[i,lo|(1<<i)]=w
 return m,L
@lru_cache(None)
def pivot(r,others):
 # exact integration of u^(r-1) prod(1-u^s), inclusion-exclusion over other roles
 return sum(((-1)**len(sub)*Fraction(1,r+sum(sub)) for k in range(len(others)+1) for sub in combinations(others,k)),Fraction(0))
def role_exact(n,roles,w):
 out=np.zeros(n)
 for rs,weight in zip(roles,w):
  r=[int(x).bit_count() for x in rs]
  for j,x in enumerate(rs):
   a=float(pivot(r[j],tuple(sorted(r[:j]+r[j+1:]))))*weight
   for i in range(n):
    if int(x)&(1<<i):out[i]+=a
 return out

def matrix(roles,m):
 return np.all((m[:,None,None]&roles[None,:,:])!=0,axis=2)
def dsc(A,w):
 K=~A[1:]; k=K.sum(0); s=(K*(w/np.maximum(k,1))).sum(1); return s,float(w[k==0].sum())
def record_dsc(n,roles,w):
 return dsc(matrix(roles,np.array([(1<<n)-1]+[((1<<n)-1)^(1<<i) for i in range(n)])),w)
def normalized(s):return s/s.sum() if s.sum()>1e-14 else None
def metrics(p,s,unassigned):
 e=normalized(s); return dict(unassigned=unassigned,defined=int(e is not None),zero_paid=int(((s<1e-12)&(p>1e-12)).sum()),transfer=None if e is None else float(np.abs(e-p).sum()/2),max_compensation_ratio=None if e is None or np.any((e<1e-12)&(p>1e-12)) else float(np.max(p[e>1e-12]/e[e>1e-12])))
def shared(n,roles,w):
 m,L=setup(n);return L@(matrix(roles,m)@w)
def timed(f,reps=7):
 t=[];ans=None
 for _ in range(reps):
  s=perf_counter();ans=f();t.append(perf_counter()-s)
 return ans,float(np.median(t))*1e6
rows=[]; owners=[]; timing=[];checks=[]; nonlin=[]
def calc(family,id,n,roles,w,groups=None,prior=None,K=None,do_time=False,meta=None):
 roles=np.asarray(roles,dtype=np.int64);w=np.asarray(w,dtype=float); m,L=setup(n); A=matrix(roles,m); assert A[-1].all(); V=A@w; p=L@V; st=role_exact(n,roles,w);assert np.max(abs(p-st))<1e-8
 d,u=record_dsc(n,roles,w);assert abs(d.sum()+u-w.sum())<1e-8; p=p/w.sum(); info=metrics(p,d,u/w.sum()); rec=dict(family=family,instance=id,n=n,records=w.sum(),types=len(w),**info,**(meta or {}));rows.append(rec)
 for i in range(n): owners.append(dict(family=family,instance=id,owner=i,sha=p[i],dsc_raw=d[i]/w.sum(),dsc_share=None if d.sum()==0 else d[i]/d.sum()))
 if do_time:
  # identical grouped role masks supplied; timings include numerical evaluation, no storage/I/O. warm caches and count role types as known input.
  funcs=[lambda:record_dsc(n,roles,w),lambda:shared(n,roles,w),lambda:role_exact(n,roles,w)]
  for name,f in zip(['DSC','shared_SHA','role_exact'],funcs):
   f();_,us=timed(f);timing.append(dict(family=family,instance=id,n=n,types=len(w),method=name,microseconds=us))
 if prior is not None:
  C=A@groups; total=C[-1].astype(int)
  for scale in [.5,1,2,4,8]:
   a=prior*scale;v=((1/a-1/(a+C))*K).sum(1); true=L@v; true/=v[-1]
   # Exact threshold decomposition with increment weights; this is an extension of DSC, not original unit-query DSC.
   sd=np.zeros(n);missing=0.; reconstructed=np.zeros_like(v)
   for g in range(len(a)):
    th=np.arange(1,total[g]+1); q=C[:,g,None]>=th;weights=K[g]*(1/(a[g]+th-1)-1/(a[g]+th));reconstructed+=q@weights
    s,u2=dsc(q[np.r_[len(m)-1,[(len(m)-1)^(1<<i) for i in range(n)]]],weights);sd+=s;missing+=u2
   assert np.max(abs(v-reconstructed))<1e-10 and abs(sd.sum()+missing-v[-1])<1e-10
   nonlin.append(dict(family=family,instance=id,scale=scale,**(meta or {}),**metrics(true,sd,missing/v[-1])))
 return A
# The exact families and equal counts in R4-B2, no new sampled graph structures.
for mask in range(1,512):
 edges=[(i,3+j) for i in range(3) for j in range(3) if mask>>(3*i+j)&1]
 if len(set(i for e in edges for i in e))<6:continue
 calc('graph',mask,6,[(1<<i,1<<j) for i,j in edges],np.full(len(edges),2520//len(edges)),do_time=mask in [511,273,79,117])
for k,opts in enumerate(product([1,2,3],repeat=3)):
 calc('alternative',k,5,[(o,1<<l) for l,o in enumerate(opts,2)],np.full(3,20.),meta={'alt_blocks':opts.count(3)},do_time=opts in [(1,1,1),(1,2,3),(3,3,3),(1,3,3)])
for k in range(1,9):calc('star',k,k+1,[(1,1<<i) for i in range(1,k+1)],np.full(k,30.))
for h in range(1,5):
 for k in range(1,7):calc('hubs',f'{h}-{k}',h+k,[((1<<h)-1,1<<(h+j)) for j in range(k)],np.full(k,30.),meta={'hubs':h,'leaves':k})
# Same eight R4B2 SQL instances, check actual record-level results for all coalition masks.
for family,id,n,roles,w in [('graph',m,6,[(1<<i,1<<(3+j)) for i in range(3) for j in range(3) if m>>(3*i+j)&1],None) for m in [511,273,79,117]]+[('alternative',k,5,[(o,1<<l) for l,o in enumerate(opts,2)],20) for k,opts in enumerate([(1,1,1),(1,2,3),(3,3,3),(1,3,3)])]:
 w=w or 2520//len(roles);roles=np.array(roles);A=matrix(roles,setup(n)[0]); con=sqlite3.connect(':memory:');con.execute('create table facts(owner int,rid int,role int)')
 for t,rs in enumerate(roles):
  for j,r in enumerate(rs):
   for i in range(n):
    if r&(1<<i):con.executemany('insert into facts values(?,?,?)',[(i,t*w+x,j) for x in range(w)])
 for m in range(1<<n):
  count=con.execute('select count(*) from (select rid from facts where ((? >> owner)&1)=1 group by rid having count(distinct role)=2)',(m,)).fetchone()[0];assert count==A[m].sum()*w;checks.append(dict(family=family,instance=id,mask=m,count=count))
 con.close()
print('controlled',len(rows),'SQL',len(checks),flush=True)
# Archived R4A reconstruction as used in ADS-R1. Same R4B2 pruning seed, no new markets.
with zipfile.ZipFile(Z) as z:
 assert z.testzip() is None
 pre='R4C2_estimator_policy/'; b=z.read(pre+'reconstructed_R4A_markets.json');assert hashlib.sha256(b).hexdigest()=='942e5f0d580367fa0f9262357297cc8b45e62ba56610223ebab278c1cf07acb3'; markets=json.loads(b);D=pd.read_csv(io.BytesIO(z.read(pre+'projection_rid_group_price.csv'))).set_index('rid')
for mk in markets:
 seed=mk['seed'];pool=np.array(mk['pool_ids']);cov=np.array([np.isin(pool,s) for s in mk['source_ids']],int);active=np.logical_and.reduce([cov[r*4:r*4+4].sum(0)>0 for r in range(3)])&(D.loc[pool,'price'].to_numpy()>=1)&(D.loc[pool,'price'].to_numpy()<=3000000);cov=cov[:,active];g=D.loc[pool[active],'group'].to_numpy();cal=D.loc[mk['calibration_ids']].groupby('group');prior=cal.size().to_numpy();K=cal.price.var().to_numpy()/1e12/4;G=np.eye(4)[g];rng=np.random.default_rng(20261203+seed)
 assert len(g)==[167,149,162,159,173,161,158,159,152,155,151,166][seed]
 for draw in range(4):
  order=rng.permutation(3);single=cov.copy()
  for r in range(3):
   for j in range(len(g)):
    choices=np.flatnonzero(cov[4*r:4*r+4,j]);selected=rng.choice(choices);single[4*r:4*r+4,j]=0;single[4*r+selected,j]=1
  for pruned in range(4):
   if draw and pruned==0:continue
   c=cov.copy()
   for r in order[:pruned]:c[4*r:4*r+4]=single[4*r:4*r+4]
   roles=np.stack([np.sum(c[r*4:r*4+4]*((1<<np.arange(r*4,r*4+4))[:,None]),axis=0) for r in range(3)],axis=1)
   calc('frozen',f'{seed}-{draw}-{pruned}',12,roles,np.ones(len(g)),G,prior,K,do_time=draw==0,meta=dict(seed=seed,draw=draw,pruned=pruned))
 print('seed',seed,'PASS',flush=True)
for name,data in [('record_results',rows),('owner_results',owners),('timing',timing),('sql_checks',checks),('threshold_extension',nonlin)]:pd.DataFrame(data).to_csv(P/(name+'.csv'),index=False)
r=pd.DataFrame(rows);print('additive summary\n',r.groupby('family').agg(n=('defined','size'),defined=('defined','sum'),mean_unassigned=('unassigned','mean'),zero=('zero_paid',lambda x:sum(x>0)),mean_transfer=('transfer','mean'),max_transfer=('transfer','max')).to_string());print('frozen\n',r.query("family=='frozen'").groupby('pruned').agg(n=('defined','size'),defined=('defined','sum'),mean_unassigned=('unassigned','mean'),zero=('zero_paid',lambda x:sum(x>0)),mean_transfer=('transfer','mean'),max_transfer=('transfer','max'),median_ratio=('max_compensation_ratio','median')).to_string());print('nonlinear\n',pd.DataFrame(nonlin).groupby(['pruned','scale']).agg(n=('defined','size'),defined=('defined','sum'),mean_unassigned=('unassigned','mean'),mean_transfer=('transfer','mean'),max_transfer=('transfer','max')).to_string());print('timings\n',pd.DataFrame(timing).groupby(['family','method']).microseconds.median().to_string());print('PASS')
