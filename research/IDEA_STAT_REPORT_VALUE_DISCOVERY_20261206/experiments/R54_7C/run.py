"""R54-7C. Exact rational calculations, no price grid. Python 3.10+."""
import csv,itertools as it,json,math
from fractions import Fraction as F
from collections import Counter,defaultdict
from functools import cache
M=3
books=list(map(frozenset,it.combinations('a0 a1 a2 a3 a4 e1 e2 e3 o1 o2 o3'.split(),3)))
raw=json.load(open('input.json'))
L,H=F(20,7),F(20,3)
def avg(xs):
 x=list(xs);return F(sum(x),len(x))
def pos(x):return max(x,F(0))
def W(n):return F(70,4)-F(70,4+n)
def B(n):return F(65,3)-F(30,2+n)
def binom(n,h):return math.comb(n,h) if 0<=h<=n else 0
def hg(n,h,k,x):return F(binom(h,x)*binom(n-h,k-x),binom(n,k))
def response(v):
 # q giving mean positive buyer surplus 3
 v=sorted(v, reverse=True)
 for j in range(1,len(v)+1):
  t=F(sum(v[:j])-3*len(v),j)
  if j==len(v) or t>=v[j]:return t
groups=defaultdict(set)
for f,k,r,s in raw:
 assert k==0
 for d in ('','D'):
  x,y=frozenset(s['C'+d]),frozenset(s['AC'+d])
  assert x<y and set(s[d])=={'a0','e1'} and set(s['A'+d])=={'a0','e1','a1'}
  groups[len(x)-4,len(y)-5].add((x,y))
assert len(groups)==10
@cache
def get(k,l,signal,j):
 pairs=sorted(groups[k,l],key=lambda z:(sorted(z[0]),sorted(z[1])))
 assert len(pairs)==binom(M,l)*binom(l,k)
 pool=pairs if signal=='count' else pairs[:1]
 ans=Counter()
 for book in books:
  vals=tuple(sorted(W(len(z[j]-book)) for z in pool))
  if signal=='count':
   u=len(set('a2 a3 a4'.split())&book)
   z0=len(set('a0 e1 e2 e3'.split()+['a1']*j)-book)
   m=(k,l)[j]
   for t in range(m+1):
    assert F(vals.count(W(z0+m-t)),len(vals))==hg(M,u,m,t)
  ans[vals]+=1
 if signal=='id':
  for z in pairs:assert Counter((W(len(z[j]-b)),) for b in books)==ans
 return ans
def A(q,x):return (1-x)*pos(L-q)+x*pos(H-q)-2
@cache
def at(k,l,s,j,q):
 f,buy,u=F(0),F(0),F(0)
 for v,w in get(k,l,s,j).items():
  net=avg(pos(a-q) for a in v)-3
  if net>0:
   f+=w;buy+=w*avg(int(a>=q) for a in v);u+=w*net
 return f/165,buy/165,u/165
def br(k,l,s,q):
 f,g=[at(k,l,s,j,q)[0] for j in [0,1]]
 assert g>=f
 b0,b1=A(q,f)>0,A(q,g)>0
 if b0: assert b1
 return ('in' if b0 else 'both' if b1 else 'out'),f,g
def outcomes(k,l,s,q,j):
 x,buy,u=at(k,l,s,j,q)
 n=2+j;m=(4+k,5+l)[j]
 return [j,x,j*x,u,j*A(q,x),n+x*(m-n),B(n)+x*(B(m)-B(n)),q*(buy+j*(x+(1-x)*(q<=L)))]
def generate():
 with open('cells.csv','w') as out,open('thresholds.csv','w') as tt:
  wr=csv.writer(out);wt=csv.writer(tt)
  fields='A C AC Cnet Anet records Bvalue extraSales'.split()
  wr.writerow('k l start stop midpoint countEq idEq countF0 countF1 idF0 idF1'.split()+[s+'_'+i for s in ['lowCount','lowId','highCount','highId'] for i in fields])
  wt.writerow('k l policy role q_star ledger_count'.split())
  for k,l in sorted(groups):
   P={F(0),L,H-2}
   for s,j in it.product(('count','id'),(0,1)):
    thresholds=Counter()
    for v,w in get(k,l,s,j).items():
     t=response(v);thresholds[t]+=w
     P.update(a for a in (*v,t) if 0<a<H-2)
    for t,w in sorted(thresholds.items()):wt.writerow([k,l,s,j,t,w])
   orig=sorted(P)
   for a,b in zip(orig,orig[1:]):
    for s,j in it.product(('count','id'),(0,1)):
     x=at(k,l,s,j,(a+b)/2)[0]
     t=L+x*(H-L)-2 if b<=L else H-2/x if x else -1
     if a<t<b:P.add(t)
   for a,b in zip(sorted(P),sorted(P)[1:]):
    q=(a+b)/2
    z=[br(k,l,s,q) for s in ('count','id')]
    vals=[]
    for h in (0,1):
     for s,(status,f,g) in zip(('count','id'),z):
      j=int(status=='in' or (h and status=='both'))
      vals+=outcomes(k,l,s,q,j)
    wr.writerow([k,l,a,b,q,z[0][0],z[1][0],*z[0][1:],*z[1][1:],*vals])
if __name__=='__main__': generate()
