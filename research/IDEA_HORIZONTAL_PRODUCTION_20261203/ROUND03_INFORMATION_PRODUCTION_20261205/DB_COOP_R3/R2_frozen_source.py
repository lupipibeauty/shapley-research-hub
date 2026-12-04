from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import csv
from scipy.optimize import linprog
P=Path(__file__).parent
N=15
names=['A1','A2','B1','B2']
def label(m):return '+'.join(n for i,n in enumerate(names) if m>>i&1) or 'empty'
def partitions(m):
 if not m:
  yield ();return
 a=m&-m
 b=m
 while b:
  if b&a:
   for rest in partitions(m^b):yield (b,)+rest
  b=(b-1)&m

def outputs(s,new):
 x=bool(s&3) and bool(s&(12 if new else 4))
 y=(s&9)==9
 return int(x)+2*int(y)
def g(q,c):return 4*bool(q&1)+4*bool(q&2)-c*(q==3)
def phi(v,n):
 p=[F(0)]*n
 for perm in permutations(range(n)):
  s=0
  for i in perm:
   t=s|1<<i;p[i]+=v[t]-v[s];s=t
 from math import factorial
 return [x/factorial(n) for x in p]
def values(blocks,new,c,mode):
 vs=[]
 for s in range(1<<len(blocks)):
  raw=out=0
  for i,b in enumerate(blocks):
   if s>>i&1:raw|=b;out|=outputs(b,new)
  vs.append(g(outputs(raw,new) if mode=='raw' else out,c))
 return vs

def equilibrium_full(v,n):
 # Babaioff et al. theorem 4, choose one Pareto price by maximizing total receipts.
 # Independent exact best-response certificate, verify optimality of full acquisition.
 full=(1<<n)-1
 A=[[int(t>>i&1) for i in range(n)] for t in range(1,full+1)]
 b=[v[full]-v[full^t] for t in range(1,full+1)]
 res=linprog([-1]*n,A_ub=A,b_ub=b,bounds=(0,None),method='highs');assert res.success
 p=[F(float(x)).limit_denominator(1000000) for x in res.x]
 assert all(sum(p[i] for i in range(n) if t>>i&1)<=b[t-1] for t in range(1,full+1))
 ps=[sum(p[i] for i in range(n) if s>>i&1) for s in range(full+1)]
 u=[v[s]-ps[s] for s in range(full+1)]
 assert u[full]==max(u)
 for i in range(n):
  a=max(v[s]-(ps[s]-p[i]) for s in range(full+1) if s>>i&1)
  z=max(u[s] for s in range(full+1) if not s>>i&1)
  assert p[i]==a-z,(v,p,i,a,z)
 return p
parts=list(partitions(N));assert len(parts)==15
rows=[]
for new in (0,1):
 for c in (0,3):
  for blocks in parts:
   n=len(blocks);vr=values(blocks,new,c,'raw');vo=values(blocks,new,c,'output');assert vr[-1]==8-c and all(a>=b for a,b in zip(vr,vo))
   for mode,v in [('raw',vr),('output',vo)]:
    p=equilibrium_full(v,n);sh=phi(v,n);assert sum(sh)==v[-1]
    submod=all(v[s|t]+v[s&t]<=v[s]+v[t] for s in range(1<<n) for t in range(1<<n))
    if submod:assert p==[v[-1]-v[((1<<n)-1)^(1<<i)] for i in range(n)]
    rows.append(dict(new=new,overlap=c,partition=' | '.join(map(label,blocks)),blocks=n,mode=mode,full_value=v[-1],output_loss=vr[-1]-vo[-1],values=';'.join(map(str,v)),shapley=';'.join(map(str,sh)),selected_eq_price=';'.join(map(str,p)),seller_total=str(sum(p)),buyer_surplus=str(v[-1]-sum(p)),submodular=submod))
with open(P/'partition_results.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
for new in (0,1):
 rr=[r for r in rows if r['new']==new and r['overlap']==3 and r['mode']=='output'];print('world',new,'full output retained',sum(r['output_loss']==0 for r in rr),'of',len(rr),'loss histogram', {k:sum(r['output_loss']==k for r in rr) for k in sorted(set(r['output_loss'] for r in rr))})
for r in rows:
 if r['overlap']==3 and r['partition'] in ('A1+B2 | A2+B1','A1+B1 | A2+B2'):
  print(r)
print('PASS',len(rows),'games; exact price best-response certificates and Shapley efficiency')
