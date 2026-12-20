import numpy as np, csv,itertools as it,heapq
from scipy.optimize import minimize
from functools import lru_cache
from pathlib import Path
S=np.array(list(it.product(range(3),repeat=2)))
N=len(S);L=2.;eps=2e-7
def V(n):return n/(1.+n)
def groups(labels):
 return np.array([[int(l==k) for l in labels] for k in sorted(set(labels))],float)
I=np.eye(N)
Ms={'late':np.ones((1,N)),'count':groups(list(S.sum(1))),'hist':groups([tuple(sorted(s)) for s in S]),'full':I}
def design(rule,task):
 n=S
 a,b={'ind':(n,n+2),'AND':(n*0,n),'OR':(n,2+n*0),'mix':((n>=1)*1,1+(n==2))}[rule]
 j=int(task=='different')
 return a,b,V(a[:,0]),V(b[:,0]),V(a[:,j]),V(b[:,j])
# Upper certificate for arbitrary signals: dual u, and feasible pairwise allocation from active constraints.
ii,jj=np.triu_indices(N,1)
def info(g,h,keep=False):
 d=-(g[ii]-g[jj])*(h[ii]-h[jj]); m=d>1e-16
 if keep:m &= (S[ii].sum(1)==S[jj].sum(1))
 if not m.any():return I,0.
 i,j=ii[m],jj[m];s=np.sqrt(d[m]);A=I[i]+I[j]
 res=minimize(lambda x:.5*x@x,np.zeros(N),jac=lambda x:x,constraints={'type':'ineq','fun':lambda x:A@x-s,'jac':lambda x:A},method='SLSQP',options={'ftol':1e-12})
 u=np.maximum(0,res.x);u+=max(0,max(s-A@u))/2+2e-13
 ub=u@u/(N*L)
 z=np.maximum(res.multipliers,0)
 # allocate mass z/u on each side; scale down individually if needed
 M=A*z[:,None];M/=np.maximum(M.sum(0),u)
 M=np.vstack([M,np.diag(np.maximum(0,1-M.sum(0)))])
 M=M[M.sum(1)>1e-11]
 return M,ub
def priceobjs(rule,task,model):
 a,b,c0,c1,b0,b1=design(rule,task)
 levels=sorted(set(np.r_[0,c0,c1,b0,b1]))
 @lru_cache(None)
 def evaluate(p,q):
  D0=(c0>=p)*p;B0=(b0>=p)*p;D1=(c1>=q)*q;B1=(b1>=p)*p
  g=np.maximum(c1-q,0)-np.maximum(c0-p,0) if model>1 else np.zeros(N)
  h=D1+B1-D0-B0
  r=max(0,(h-g).mean()/2)
  out={}
  for k,M in Ms.items():
   out[k]=(np.mean(D0+B0)+(M@(g+r)@( (M@(h-r))/M.sum(1)))/(N*L),r)
  M,add=info(g,h)
  upper=out['full'][0]+add
  out['free']=(np.mean(D0+B0)+(M@(g+r)@((M@(h-r))/M.sum(1)))/(N*L),r)
  assert -1e-10<upper-out['free'][0]<1e-7
  K,bonus=info(g,h,True)
  out['within']=(np.mean(D0+B0)+(K@(g+r)@((K@(h-r))/K.sum(1)))/(N*L),r)
  cap=out['full'][0]+bonus
  assert -1e-10<cap-out['within'][0]<1e-7
  return out,{'free':upper,'within':cap},{'free':M,'within':K}
 return levels,evaluate
# On a price cell buyers fixed. Error of vertex interpolation <= range^2 / (16L)
# for each signal at the same r. Higher prices exactly on breakpoints preserve surplus
# and can only increase receipts versus one-sided fixed buyer lists.
def solve(rule,task,model):
 levels,ev=priceobjs(rule,task,model)
 best={k:(-1,) for k in [*Ms,'free','within']};Q=[];counter=it.count()
 def add(T):
  vals=[]
  for p,q in T:
   o,up,M=ev(p,q);vals.append({k:up.get(k,o[k][0]) for k in o})
   for k,(v,r) in o.items():
    if v>best[k][0]+1e-12:best[k]=(v,p,q,r)
  dp=np.ptp([v[0] for v in T]);dq=np.ptp([v[1] for v in T])
  err=(2*dp+2*dq)**2/(16*L)
  gap=max(max(v[k] for v in vals)+err-best[k][0] for k in best)
  if gap>eps:heapq.heappush(Q,(-gap,next(counter),T))
 if model!=3:
  for p,q in zip(levels,levels[1:]):add(((p,p),(q,q)))
 else:
  for i,(p,P) in enumerate(zip(levels,levels[1:])):
   for j,(q,Q1) in enumerate(zip(levels,levels[1:])):
    if j>i:break
    add(((p,q),(P,q),(P,Q1)))
    if j<i:add(((p,q),(p,Q1),(P,Q1)))
 while Q:
  _,_,T=heapq.heappop(Q)
  i,j=max(it.combinations(range(len(T)),2),key=lambda z:sum((a-b)**2 for a,b in zip(T[z[0]],T[z[1]])))
  mid=tuple((x+y)/2 for x,y in zip(T[i],T[j]))
  for l in (i,j):add(tuple(mid if h==l else t for h,t in enumerate(T)))
 return best,ev
if __name__=='__main__':
 for rule in ['AND','mix','ind','OR']:
  for model in [1,2,3]:
   b,e=solve(rule,'different',model);print(rule,model,e.cache_info(),{k:tuple(round(float(i),6) for i in v) for k,v in b.items()},flush=True)
