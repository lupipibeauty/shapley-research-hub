from itertools import product,combinations,permutations
from fractions import Fraction as F
from math import factorial
from collections import defaultdict
from pathlib import Path
import sqlite3, numpy as np,pandas as pd
from scipy.optimize import linprog
P=Path(__file__).parent
n=4; N=15; masks=range(16); A=3; B=12
T=[(a,b) for a in (1,2,3) for b in (4,8,12)]
Q=np.array([[int(bool(s&a) and bool(s&b)) for a,b in T] for s in masks]);
L=np.zeros((4,16)); LF=[[F(0) for s in masks] for i in range(4)]
for i in range(4):
 for s in masks:
  if not s&(1<<i):
   k=s.bit_count(); w=F(factorial(k)*factorial(3-k),24); LF[i][s]-=w; LF[i][s|1<<i]+=w
L=np.array(LF,float)
def phi(v):return tuple(sum(LF[i][s]*int(v[s]) for s in masks) for i in range(4))
def comp(total,k):
 if k==1:yield (total,);return
 for i in range(total+1):
  for c in comp(total-i,k-1):yield (i,)+c
obs=[15,13,14,7,11] # full, A1, A2, B1, B2 marginal counts, with opposite role full
pairs=[5,9,6,10]; zero=[s for s in masks if not s&A or not s&B]
# all monotonic inequalities plus optional within-role diminishing, across-role increasing differences
M=[]; D=[]
for i in range(4):
 for s in masks:
  if not s&(1<<i):
   z=np.zeros(16);z[s]=1;z[s|1<<i]=-1;M.append(z)
for i,j in combinations(range(4),2):
 for s in masks:
  if s&((1<<i)|(1<<j)):continue
  z=np.zeros(16);z[s]=z[s|(1<<i)|(1<<j)]=1;z[s|1<<i]=z[s|1<<j]=-1
  D.append(z if i//2==j//2 else -z)
M=np.array(M); D=np.array(D)
U=np.array([[int(s&t==t) for t in range(1,16)] for s in masks])
# actual possible worlds (integer record counts by type), with SQL and independent permutations
worlds=[]; con=sqlite3.connect(':memory:');con.executescript('CREATE TABLE a(id INT,owner INT); CREATE TABLE b(id INT,owner INT);')
for c in comp(4,9):
 v=Q@c; sh=phi(v); pa=[F(0)]*4
 for p in permutations(range(4)):
  s=0
  for i in p:
   pa[i]+=F(int(v[s|1<<i]-v[s]),24);s|=1<<i
 assert tuple(pa)==sh
 con.execute('DELETE FROM a');con.execute('DELETE FROM b'); k=0
 for (a,b),cnt in zip(T,c):
  for _ in range(cnt):
   for i in (0,1):
    if a&(1<<i):con.execute('INSERT INTO a VALUES (?,?)',(k,i))
   for i in (2,3):
    if b&(1<<i):con.execute('INSERT INTO b VALUES (?,?)',(k,i))
   k+=1
 for s in masks:
  sql=con.execute('SELECT COUNT(DISTINCT a.id) FROM a JOIN b ON a.id=b.id WHERE (? & (1<<a.owner))!=0 AND (? & (1<<b.owner))!=0',(s,s)).fetchone()[0];assert sql==v[s]
 worlds.append((c,v,sh))
con.close()
rows=[];wrows=[];certs=[]
def bounds(method,o,y,target):
 C=L[target]; E=np.eye(16)[o];
 if method=='monotone' or method=='role_sign':
  res=[]; Z=np.vstack([M,D]) if method=='role_sign' else M; bounds=[(0,0) if s in zero else (0,None) for s in masks]
  for sign in (1,-1):
   r=linprog(sign*C,A_ub=Z,b_ub=np.zeros(len(Z)),A_eq=E,b_eq=y,bounds=bounds,method='highs');
   if not r.success:return None
   res.append(sign*r.fun)
  return res
 X=Q if method=='role_types' else U if method=='positive' else U[:,[t-1 for t in pairs]]
 res=[]
 if method=='positive':
  E=np.vstack([E,np.eye(16)[zero]]); y=np.r_[y,np.zeros(len(zero))]
 for sign in (1,-1):
  r=linprog(sign*C@X,A_eq=E@X,b_eq=y,bounds=(0,None),method='highs')
  if not r.success:return None
  res.append(sign*r.fun)
 return res
# two matched margins: unique vs substitution. Each four records is anonymous, not labeled worlds.
for case,marg in [('unique',(4,2,2,2,2)),('substitute',(4,3,2,3,2))]:
 ws=[(c,v,p) for c,v,p in worlds if tuple(v[obs])==marg]
 for c,v,p in ws:wrows.append(dict(case=case,types=';'.join(map(str,c)),values=';'.join(map(str,v)),phi=';'.join(map(str,p))))
 # one observed pair or none; use all possible outcomes, not select the successful outcome
 for extra in [[],[5],[5,9],[5,9,6],pairs]:
  o=obs+extra; groups=defaultdict(list)
  for c,v,p in ws:groups[tuple(v[o])].append((c,v,p))
  for y,g in groups.items():
   for i in range(4):
    lo=min(w[2][i] for w in g); hi=max(w[2][i] for w in g)
    rec=dict(case=case,observed=';'.join(map(str,o)),answers=';'.join(map(str,y)),worlds=len(g),owner=i,exact_lo=str(lo),exact_hi=str(hi),exact_width=float(hi-lo))
    for method in ['monotone','role_sign','positive','pair_additive','role_types']:
     r=bounds(method,o,y,i);rec[method+'_lo']=None if r is None else r[0];rec[method+'_hi']=None if r is None else r[1];rec[method+'_width']=None if r is None else r[1]-r[0]
     if r is not None:assert r[0]<=float(lo)+1e-8 and r[1]>=float(hi)-1e-8 if method not in ('positive','pair_additive') or case=='unique' else True
    rows.append(rec)
   # minimal sufficient subset of pair counts for all phi for each true game, among candidate observations only
 for c,v,p in ws:
  mins=[]; fullmins=[]
  for k in range(5):
   for ss in combinations(pairs,k):
    subset=[x for x in ws if all(x[1][s]==v[s] for s in ss)]
    if all(x[2]==p for x in subset):mins.append(k)
    if all(np.array_equal(x[1],v) for x in subset):fullmins.append(k)
  certs.append(dict(case=case,types=';'.join(map(str,c)),min_pairs_for_phi=min(mins),min_pairs_for_game=min(fullmins)))
pd.DataFrame(rows).to_csv(P/'identification_bounds.csv',index=False);pd.DataFrame(wrows).to_csv(P/'worlds.csv',index=False);pd.DataFrame(certs).to_csv(P/'certificates.csv',index=False)
print('SQL and permutations:',len(worlds),len(worlds)*16)
r=pd.DataFrame(rows);print(r[r.observed=='15;13;14;7;11'].to_string(index=False)); print(pd.DataFrame(certs).groupby('case')[['min_pairs_for_phi','min_pairs_for_game']].agg(['min','max','mean']));print('After AB known:');print(r[(r.case=='substitute')&(r.observed=='15;13;14;7;11;5')].to_string(index=False));print('max LP-actual width gap role-types',max(abs(r.role_types_width-r.exact_width)));print('PASS')
