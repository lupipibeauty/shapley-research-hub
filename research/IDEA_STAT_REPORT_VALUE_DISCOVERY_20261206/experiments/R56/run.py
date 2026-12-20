"""R56. Run with scipy 1.17 and ../R55_B5/study.py"""
import sys, csv, numpy as np
from pathlib import Path
from functools import lru_cache
from scipy.optimize import brentq
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'R55_B5'))
from study import Ms,info,S,V,I
def write(name,rows):
 with open(root/(name+'.csv'),'w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
a,b=S.T; e=(a>0)*1.; f=(b>0)*1.; w=V(a); unit=np.ones(9)/9
def calc(M,D,g,h,B,P):
 mass=M@P
 r=D.T@np.maximum(0,D@(P*(h-g))/(2*(D@P)))
 y=M.T@((M@(P*(r+g)))/(2*mass))
 assert max(r+g)<2 and np.allclose(M.sum(0),1)
 return dict(profit=P@(y*(h-r)),join=P@y,rows=P@(y*(a+b)),B_buys=P@(y*B),sales=P@(y*h),cash=P@(y*r),r=' '.join('%.9g'%x for x in (D@r/D.sum(1))))
def experiment(rho,P,variable):
 B=rho*e+(1-rho)*f
 @lru_cache(None)
 def ev(q):
  g=w-q*e; h=q*e+.5*B
  rules=dict(Ms); extra={}
  if variable:
   for k in ['free','within']:
    rules[k],extra[k]=info(g,h,k=='within')
  out={}
  for k,M in rules.items():
   for d in ['late']+(['count'] if k in ['count','hist','full','within'] else [])+(['full'] if k=='full' else []):
    u=calc(M,Ms[d],g,h,B,P)
    err=0.
    if k in extra:
     err=calc(I,Ms[d],g,h,B,P)['profit']+extra[k]-u['profit']
     assert -1e-10<err<1e-8
    out[k,d]=dict(q=q,**u,gap=max(err,0.))
  return out
 best={k:v for k,v in ev(0.).items()}
 def search(l,u):
  for q in [l,u]:
   for k,v in ev(q).items():
    if v['profit']>best[k]['profit']+1e-14:best[k]=v
  if any(max(ev(q)[k]['profit']+ev(q)[k]['gap'] for q in [l,u])+(u-l)**2/8>res['profit']+2e-7 for k,res in best.items()):
   m=(l+u)/2;search(l,m);search(m,u)
 search(0.,.5)
 for (k,d),res in best.items():
  yield dict(prior='uniform' if variable else 'skew',rho=rho,signal=k,tier=d,**res)
 if variable:
  assert abs(best['full','late']['profit']-(169/2592+(7+6*rho)**2/5184))<2e-7
  assert abs(best['hist','late']['profit']-845/10368)<2e-7
  assert abs(best['full','full']['profit']-np.mean((w+.5*B)**2)/8)<2e-7
  if rho<1:assert best['within','count']['profit']>=best['full','count']['profit']+(1-rho)/432-2e-7
rows=[]
for P,var in [(unit,True),(np.outer([1,2,3],[3,2,1]).flatten()/36,False)]:
 for rho in np.linspace(0,1,5):rows+=list(experiment(rho,P,var))
write('policy',rows)
rows=[]
for rho in [0,1]:
 for gate,n,T in [('single',1,lambda x:x),('both',2,lambda x:x*x),('either',2,lambda x:2*x-x*x)]:
  for q,r in [(.5,11/36),(7/24,1/6)]:
   for t in [.2,.5]:
    g=w-q*e; h=q*e+.5*(rho*e+(1-rho)*f)
    def response(G):
     return brentq(lambda x:x-t-.25*(r+T(x)*G)/2,0,1)
    fixed=response(g.mean())
    for mode in ['freeze','respond']:
     for k,M in Ms.items():
      x=M.T@np.array([fixed if mode=='freeze' else response(m@g/m.sum()) for m in M])
      y=(r+T(x)*(M.T@(M@g/M.sum(1))))/2
      if mode=='respond':assert np.max(abs(x-t-.25*y))<1e-11
      # extra coordinate for A whenever C joins, even when the gate fails
      profit=y*(T(x)*h-r)+n*(y*(.5-.25*x)-t*x)
      rows.append(dict(rho=rho,gate=gate,q=q,r=r,t=t,mode=mode,signal=k,x=x.mean(),y=y.mean(),joint=(y*T(x)).mean(),rows=np.mean(y*T(x)*(a+b)),profit=profit.mean()))
write('feedback',rows)
# New buyers. Reoptimize common cash for each price pair.
rows=[]
for p in [.5,2/3]:
 for q in [p,.5] if p>.5 else [p,7/24]:
  for k,M in Ms.items():
   G=np.maximum(0,w-q); H=q*(w>=q)+p*(V(b)>=p)
   gain=G-np.maximum(0,w-p); loss=p*(w>=p)-q*(w>=q)
   assert np.allclose(gain-loss,w*((w>=q)&(w<p)))
   rows.append(dict(p=p,q=q,signal=k,mean_gain=gain.mean(),mean_loss=loss.mean(),**calc(M,Ms['late'],G,H,(V(b)>=p)*1.,unit)))
write('conversion',rows)
print('checks passed')
from fractions import Fraction as F
tiers=[]
for rho in [F(0),F(1,2),F(2,3),F(1)]:
 q=(F(2,3)-rho/2)/2
 for i,j in S.tolist():
  pay=(rho*(i>0)+(1-rho)*(j>0))/2
  val=F(i,i+1)
  r=(2*q*(i>0)+pay-val)/2
  assert r>=0 and r+val-q*(i>0)==(val+pay)/2
  tiers.append(dict(rho=rho,n1=i,n2=j,q=q,r=r))
 assert len({z['r'] for z in tiers if z['rho']==rho})==(2 if rho==1 else 3 if rho==F(2,3) else 4)
write('tiers',tiers)
print('tier identities passed')
