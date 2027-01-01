from fractions import Fraction as F
from itertools import product
import math,csv,sys
from pathlib import Path
sys.path.insert(0,'../R66_5AB' if Path('../R66_5AB').exists() else '../R665')
from market import SAMPLE,scenario
from sympy import symbols,solve
x=symbols('x')
def run(s):
 d=s['need']
 h=sum(n+n*n for z,n,k in s['base'] if z!=s['target'] and (n<5 or k<2))
 # target has 4 other records, conditional variance 12
 g=[max(0,F(w,3)-1)-max(0,F(4*w,12+h)-1) for w in (4,6)]
 for j in range(3):
  v=[scenario(s,(a,int(j>=1),int(j==2)),0)['reduction'] for a in (0,1)]
  for w,b in zip((4,6),g):
   assert abs(max(0,w*v[1]-1)-max(0,w*v[0]-1)-(float(b) if j==d-1 else 0))<1e-10
 th=sorted([c/b for b in g if b for c in (F(15,100),F(45,100))])
 def prob(a,b):return [(1-a)*(1-b),a+b-2*a*b,a*b][d-1]
 def br(q):return [F(sum(1 for t in th if t<q),4),F(sum(1 for t in th if t<=q),4)]
 def ok(p,q):
  if hasattr(q,"simplify"):q=q.simplify()
  l,u=br(q);return l<=p<=u
 grid=[F(i,4) for i in range(5)]
 pure=[a for a in product(grid,repeat=3) if all(ok(a[i],prob(a[i-1],a[i-2])) for i in range(3))]
 candidates=set(grid)
 for t in th:candidates.update(solve(prob(x,x)-t,x))
 eq=sorted(p for p in candidates if getattr(p,'is_real',True) and 0<=p<=1 and ok(p,prob(p,p)))
 def pub(p):return sum(math.comb(3,k)*p**k*(1-p)**(3-k) for k in range(d,4))
 def fmt(z):return '/'.join('%.6g'%float(v) for v in z)
 return [s['cell'],d,h,*g,fmt(eq),fmt(map(pub,eq)),len(pure),' '.join(sorted({fmt(sorted(a)) for a in pure}))]
with open('bne.csv','w') as f:
 out=csv.writer(f);out.writerow('cell need residual_noise gain4 gain6 symmetric_rates publication pure_count pure_sorted'.split())
 for s in SAMPLE:out.writerow(run(s))
