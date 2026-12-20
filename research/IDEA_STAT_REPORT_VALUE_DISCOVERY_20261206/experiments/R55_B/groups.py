"""Exact enumeration of source states and public signals. No random simulation."""
from itertools import product,combinations
from fractions import Fraction as F
from collections import Counter,defaultdict
import csv
def signal_cov(states,x,y,key):
 cells=defaultdict(list)
 for s in states: cells[key(s)].append(s)
 def mean(xs,f):return F(sum(f(s) for s in xs),len(xs))
 return sum(F(len(c),len(states))*mean(c,x)*mean(c,y) for c in cells.values())-mean(states,x)*mean(states,y)
def group():
 f=csv.writer(open('source.csv','w',newline=''),lineterminator='\n')
 f.writerow('rule G masks none count full pair_sum full_minus_count'.split())
 t=csv.writer(open('tasks.csv','w',newline=''),lineterminator='\n')
 t.writerow('rule G C B count full full_minus_count'.split())
 for G in [2,4,6]:
  tasks=[a for l in range(1,G+1) for a in combinations(range(G),l)]
  for rule in ['individual','AND','OR','common_key','nested']:
   n=G+(G if rule in ('AND','OR') else int(rule=='common_key'))
   def row(s):
    return tuple({'individual':s[i],'AND':s[i]*s[-i-1],'OR':max(s[i],s[-i-1]),'common_key':s[i]*s[-1],'nested':min(s[:i+1])}[rule] for i in range(G))
   states=[row(s) for s in product((0,1),repeat=n)]
   x=lambda r:r[0]; y=lambda r:r[1]
   # Single regional task, prior precision 1, one new observation gives value 1/2.
   # Cost U[0,1], p=q=r=0. Effects below divide binary covariances by four.
   d=[signal_cov(states,x,y,key)/4 for key in (lambda s:0,sum,lambda s:s,lambda s:s[0]+s[1])]
   f.writerow([rule,G,len(states),*d,d[2]-d[1]])
   assert d[2]>=0
   if rule=='nested':
    assert d[1]==d[2]
    continue
   v=signal_cov(states,x,x,lambda s:s)/4
   assert d[3]==(v+d[2])/2 and d[1]==(v+(G-1)*d[2])/G
   if G!=4:continue
   # State representation as bit mask, enumerate all nonempty equal-weight tasks
   cnt=Counter(states)
   def amounts(a):
    return {s:F(sum(s[i] for i in a),2*len(a)**2) for s in cnt}
   vals={a:amounts(a) for a in tasks}
   def expect(u):return sum(u[s]*w for s,w in cnt.items())/len(states)
   for a,b in product(tasks,repeat=2):
    va,vb=vals[a],vals[b]
    full=expect({s:va[s]*vb[s] for s in cnt})-expect(va)*expect(vb)
    w=Counter();sa=Counter();sb=Counter()
    for s,m in cnt.items():
     k=sum(s);w[k]+=m;sa[k]+=m*va[s];sb[k]+=m*vb[s]
    count=sum(sa[k]*sb[k]/w[k] for k in w)/len(states)-expect(va)*expect(vb)
    l,h,z=len(a),len(b),len(set(a)&set(b))
    assert full-count==(v-d[2])*(z-F(l*h,G))/(l*h)**2
    t.writerow([rule,G,''.join(map(str,a)),''.join(map(str,b)),count,full,full-count])
if __name__=='__main__':group()
def nonlinear():
 f=csv.writer(open('nonlinear.csv','w',newline=''),lineterminator='\n')
 f.writerow('G units t full count histogram pair_value_sum contrast common_residual market_full_minus_count'.split())
 for G,h,t in product([2,4],[1,2,3],[1,4]):
  ss=list(product(range(h+1),repeat=G)) # independent uniform prefix lengths
  def val(n):return F(1,t)-F(1,t+n)
  x=lambda r:val(r[0]);y=lambda r:val(r[1])
  def cov(k):return signal_cov(ss,x,y,k)
  full=cov(lambda s:s);count=cov(sum);hist=cov(lambda s:tuple(sorted(s)))
  pair=cov(lambda s:x(s)+y(s))
  v=signal_cov(ss,x,x,lambda s:s)
  assert full==0 and pair==v/2 and hist==v/G and (hist==count)==(h==1)
  market=lambda s:sum(map(val,s))/G
  effect=signal_cov(ss,x,market,lambda s:s)-signal_cov(ss,x,market,sum)
  assert effect==hist-count and signal_cov(ss,x,market,lambda s:tuple(sorted(s)))==hist
  f.writerow([G,h,t,full,count,hist,pair,-v/G,hist-count,effect])
if __name__=='__main__':nonlinear()
