"""Python 3.11+. Standard library only. Exact finite sums except optimizer and non-linear stress tests."""
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product
from math import comb,sqrt
import csv,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def write(name, rows):
 with open(name+'.csv','w',newline='') as file:
  w=csv.DictWriter(file,fieldnames=rows[0],lineterminator='\n'); w.writeheader(); w.writerows(rows)
def V(a):return Q(a,a+1)
def pos(x):return max(Q(0),x)
def states(G):
 m=G-1
 for a in range(3):
  for j in range(m+1):
   for k in range(j+1):
    yield (a+j+k,a,j),Q(comb(m,j)*comb(j,k),3**G)
def test(G):
 # D=V(a)+H/2, H effective share of covered buyers. C and external regions disjoint.
 # pooling by (K, e), full cash r_K optimized common within K. q=1/2.
 agg=defaultdict(lambda:[Q(0)]*4);full=defaultdict(lambda:[Q(0)]*4)
 ub=Q(0)
 for (K,a,j),P in states(G):
  g=V(a)-Q(a>0,2);h=Q(a>0,2)+Q(j,2*(G-1))
  ub+=P*(g+h)**2/8
  for z in [agg[K,a>0],full[K]]:
   z[0]+=P;z[1]+=P*g;z[2]+=P*h;z[3]+=P*g*h
 assert sum(z[0] for z in full.values())==1
 pi=sum((gh+(h-g)**2/(4*p))/2 for p,g,h,gh in full.values())
 gain=sum((g*h/p-gh)/2 for p,g,h,gh in agg.values())
 assert 0<gain<=ub-pi
 if G==2: assert gain==Q(1,432)
 return dict(groups=G,states=3**G,compressed=3*G*(G+1)//2,full=float(pi),pool=float(pi+gain),diff=float(gain),exact=str(gain),ceiling=float(ub),fixed_q_bound=sqrt(2/(9*(G-1)))/48)
scale=[test(G) for G in [2,3,5,10,20,50,100]]
write('scale',scale)
# Exact test on all 3^G states, positive mass, same total. Mix pairs only within mandatory public fields.
out=[]
for G in [2,3,4,5,6]:
 for skew in [False,True]:
  weights=list(range(1,G)) if skew else [1]*(G-1)
  for backup in sorted({0,1,G-1}):
   for field in ['K','K+covered','K+paid','K+own','K+paid+own']:
    tab=defaultdict(set)
    for s in product(range(3),repeat=G):
     a=s[0]; K=sum(s); n=sum(x>0 for x in s[1:])
     H=Q(sum(w for i,w in enumerate(weights,1) if s[i] and i>backup),sum(weights))
     # Backup means that existing rows in first backup other regions are usable without C.
     z={'K':(), 'K+covered':(n+(a>0),),'K+paid':(H,), 'K+own':(a,), 'K+paid+own':(H,a)}[field]
     g=V(a)-Q(a>0,2);h=Q(a>0,2)+H/2
     tab[(K,)+z].add((g,h))
    bad=0;pay=0
    for values in tab.values():
     pay+=len({h-g for g,h in values})>1
     bad+=any((g-G0)*(h-H0)<0 for g,h in values for G0,H0 in values)
    if field in ['K+paid','K+own'] or backup==G-1:assert not bad
    if field=='K+paid+own':assert not bad and not pay
    if field=='K' and backup<G-1:assert bad
    if field=='K+covered' and not skew and not backup: assert not bad
    out.append(dict(G=G,weights='rank' if skew else 'equal',backup=backup,public=field,cells=len(tab),profitable_cells=bad,distinct_cash_needed_cells=pay))
write('fields',out)
# Pair (2,0),(1,1). r = R56 K=2 optimal at q=1/2 and rho=0
out=[]
for rho in [0,.5,.9,1]:
 for beta in [.5,1,2]:
  r=((.5+.5*rho-1/6)+1+.5*(1-rho))/6
  F=lambda t:(t/2)**beta
  hi,lo=F(r+1/6),F(r);mid=F(r+1/12)
  H,L=.5+.5*rho,1.
  gain=(2*mid*((H+L)/2-r)-hi*(H-r)-lo*(L-r))/9
  assert abs(gain-(2/9)*((hi-lo)*(L-H)/4+(mid-(hi+lo)/2)*((H+L)/2-r)))<1e-15
  if beta==1:assert abs(gain-(1-rho)/432)<1e-15
  out.append(dict(rho=rho,beta=beta,r=r,gain=gain))
write('cost',out)
# R56 auxiliary A statistic retained. Full verified state, optimize A/C payments, no discounts.
out=[]
for rho in [0,.5,1]:
 for gate,j in [('single',1),('both',2),('either',2)]:
  for a,b in product(range(3),repeat=2):
   g=a/(1+a)-.5*(a>0)
   D=a/(1+a)+.5*(rho*(a>0)+(1-rho)*(b>0))
   T={'single':lambda x:x,'both':lambda x:x*x,'either':lambda x:2*x-x*x}[gate]
   X={'single':lambda y:y*D/2,'both':lambda y:0.,'either':lambda y:y*D/(2+y*D)}[gate]
   l,u=0.,1.
   for _ in range(60):
    y=(l+u)/2
    if j/2+D*T(X(y))-4*y>0:l=y
    else:u=y
   y=(l+u)/2;x=X(y);r=2*y-T(x)*g
   pi=y*(T(x)*D+j/2)-2*y*y-j*x*x
   assert r>=0 and abs(4*y-j/2-D*T(x))<1e-10
   assert abs(pi-(y*(T(x)*(D-g)+j/2-r)-j*x*x))<1e-10
   assert pi>=j*j/32-1e-12
   out.append(dict(rho=rho,gate=gate,a=a,b=b,D=D,x=x,y=y,t=x,r=r,profit=pi,increment=pi-j*j/32,joint=y*T(x)))
write('joint',out)
print('scale:',[(r['groups'],round(r['diff'],9),round(r['full'],6),round(r['ceiling'],6)) for r in scale])
for gate in ['single','both','either']:
 z=[r for r in out if r['gate']==gate and r['rho']==0]
 print(gate,*[(k,round(sum(r[k] for r in z)/9,8)) for k in ['profit','increment','joint']])
# Optimized full vs pooled. Aggregate by count, activation of C's region and number of active outside regions.
# For either weighted prior on tasks, permutation symmetry gives E[H|a,j,k]=W*j/m.
def optimize(G,W):
 m=G-1; d=defaultdict(lambda:[0.,0.,0.,0.])
 for (K,a,j),mass in states(G):
  p=float(mass);v=a/(1+a);B=W*j/(2*m);z=d[K]
  z[0]+=p;z[1]+=p*(a>0);z[2]+=p*(B-v);z[3]+=p*(v*B)
 # Eg*h polynomial coefficients
 c=sum(z[3] for z in d.values());b=7/18-2*W/9;A=-2/3
 knots=sorted({0,.5}|{-z[2]/(2*z[1]) for z in d.values() if z[1] and 0< -z[2]/(2*z[1])<.5})
 def pi(q):
  return (1-W)/3+(c+b*q+A*q*q+sum(max(0,2*q*e+x)**2/(4*p) for p,e,x,_ in d.values()))/2
 best=[(pi(q),q) for q in knots]
 for l,u in zip(knots,knots[1:]):
  aa=A;bb=b
  for p,e,x,_ in d.values():
   if (l+u)*e+x>0:aa+=e*e/p;bb+=e*x/p
  if aa<0 and l< -bb/(2*aa)<u:
   q=-bb/(2*aa);best.append((pi(q),q))
 return max(best)
out=[]
for rec in scale:
 G=rec['groups']; m=G-1
 for name,W,M,C in [('diffuse',1,1/m,1/m),('concentrated',1,1 if m==1 else .5,1 if m==1 else .25+.25/(m-1)),('backup',0 if m==1 else .5,0 if m==1 else .5/(m-1),0 if m==1 else .25/(m-1))]:
  full,q=optimize(G,W)
  pool=full+rec['diff']*W
  pair=full+M/432
  bound=sqrt(2*C/9)/12
  if W==1:assert full>=rec["full"]-1e-12
  assert max(pair,pool)<=full+bound+1e-12
  if G==2 and W==1: assert abs(full-.0787864)<1e-6
  out.append(dict(G=G,case=name,exposed=W,largest=M,sum_sq=C,q=q,full=full,KE=pool,pair=pair,gap_lower=max(pool,pair)-full,gap_upper=bound))
write('optimized',out)
print('optimized cases',len(out))
# Two equal blocks have common counts within each block. C wants one region in block 1.
out=[]
for m in [1,2,5,10,50,500]:
 delta=Q(0)
 for a,b in [(2,0),(1,1)]:
  assert (a+b)*m==2*m
  H=Q((m-1)*(a>0)+m*(b>0),2*m-1)
  if b==0: h0=H/2
  else: delta=(V(2)-V(1))*(H/2-h0)/36
 assert delta==Q(m,432*(2*m-1))
 out.append(dict(G=2*m,each=1/(2*m-1),gain=float(delta)))
write('block',out)
