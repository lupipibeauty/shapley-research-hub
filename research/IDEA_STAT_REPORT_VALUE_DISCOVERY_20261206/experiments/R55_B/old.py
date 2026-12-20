"""Python 3.10+. Exact compressed enumeration, A absent, D present."""
import itertools as it, json, csv, hashlib
from pathlib import Path
from fractions import Fraction as F
from collections import Counter,defaultdict
from functools import cache
data=Path('../R54_7C/input.json').read_bytes()
assert hashlib.sha256(data).hexdigest()=='6094e619346d65d5b095bde4384b76a57f7c9cad36de3cdd2d25a1040e740819'
pool=defaultdict(set)
for f,k,r,d in json.loads(data):
 s=frozenset(d['CD'])
 assert set(d['D'])=={'a0','e1'} and s==set('a0 e1 e2 e3'.split())|{'a'+str(j+2) for j in range(3) if f>>j&1}
 pool[len(s)-4].add(s)
H=list(map(set,it.combinations('a0 a1 a2 a3 a4 e1 e2 e3 o1 o2 o3'.split(),3)))
def avg(v):return sum(v,F())/len(v)
def dot(x,y):return avg([a*b for a,b in zip(x,y)])
def W(n):return F(70,4)-F(70,4+n)
def pos(x):return max(F(),x)
def sign(x):return (x>0)-(x<0)
def run():
 out=csv.writer(open('old_summary.csv','w',newline=''),lineterminator='\n')
 out.writerow('k q outcome pos zero neg mean_selection mean_abs_selection same_book_selection avg_join_change mean_total'.split())
 details=csv.writer(open('old_pairs.csv','w',newline=''),lineterminator='\n')
 details.writerow('k q C_unknown_counts B_unknown_counts pairs delta_join selection_B_value selection_B_net selection_B_payment'.split())
 for k,ss in sorted(pool.items()):
  states=sorted(ss,key=sorted)
  types=Counter(tuple(len(s-h) for s in states) for h in H)
  assert sum(types.values())==165
  p=F(15,2)
  for q in [F(22,5),F(23,5)]:
   shifts={};stats=defaultdict(Counter);same=Counter();total=Counter()
   for c in types:
    g=[pos(W(n)-q) for n in c]
    assert W(2)<=p
    shifts[c]=[min(1,x/6)-min(1,avg(g)/6) for x in g]

   dy=sum(avg(shifts[c])*w for c,w in types.items())/165
   for i in range(len(states)): assert sum(shifts[c][i]*freq for c,freq in types.items())==165*dy
   basevals={b:avg([W(len({'a0','e1'}-h)) for h in H if tuple(len(s-h) for s in states)==b]) for b in types}
   for c,b in it.product(types,repeat=2):
    raw=shifts[c];z=[x-avg(raw) for x in raw];v=[W(n) for n in b]
    effects={'value':dot(z,v),'net':dot(z,[pos(w-p) for w in v]),'payment':dot(z,[p*(w>=p) for w in v])}
    assert sign(effects['value'])==sign(dot(c,b)-avg(c)*avg(b))
    mult=types[c]*types[b]
    for name,u in zip(effects,[v,[pos(w-p) for w in v],[p*(w>=p) for w in v]]):
     base=0
     if name=='value':
      # D is invariant but can differ within a compressed profile. Average exactly.
      base=basevals[b]
     total[name]+=mult*(dot(raw,u)-avg(raw)*base)
    for name,d in effects.items():
     stats[name][d]+=mult
     if b==c:same[name]+=types[b]*d
    details.writerow([k,q,'/'.join(map(str,c)),'/'.join(map(str,b)),mult,avg(raw),*effects.values()])
   # Original B value in 7C, changes only with count, including outside option.
   for c,raw in shifts.items():
    z=[x-avg(raw) for x in raw]
    assert dot(z,[F(65,3)-F(30,2+len(s)) for s in states])==0
   for name,dist in stats.items():
    n=sum(dist.values())
    assert n==165**2 and sum(d*m for d,m in dist.items())==0
    out.writerow([k,q,name,*[sum(m for d,m in dist.items() if sign(d)==s) for s in (1,0,-1)],0,sum(abs(d)*m for d,m in dist.items())/n,same[name]/165,dy,total[name]/n])
if __name__=='__main__':run()
