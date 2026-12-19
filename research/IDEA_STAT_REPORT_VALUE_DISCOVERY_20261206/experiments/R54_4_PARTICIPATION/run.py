from seed import con,P,itertools as it,csv,json,own
from collections import Counter
from fractions import Fraction as F
from math import sqrt
from functools import lru_cache
import sys,hashlib
check='--audit' in sys.argv
sql=(P/'report.sql').read_text()
multi=(P/'multi.sql').read_text()
con.execute("create table regional_input as select case when shipment_id in ('a2','a3','a4') then 'D' else 'D0' end source,* from shipment")
S=['','A','C','AC']
J=['a2','a3','a4']
ledgers=list(map(set,it.combinations(['a0','a1',*J,'e1','e2','e3','o1','o2','o3'],3)))
def query(s,cmd):
 con.execute('delete from active_sources')
 con.executemany('insert into active_sources values (?)',[(i,) for i in ['D0','K0','copy',*s]])
 rows=list(map(list,con.execute(cmd)))
 ids={i[0] for i in con.execute(cmd.split('group_stats AS')[0].rstrip(', \n')+' SELECT shipment_id FROM linked JOIN shipment USING(shipment_id) WHERE region=0')}
 assert len(ids)==rows[0][1]
 return ids,rows
def dx(v):return v[3]-v[2]-v[1]+v[0]
def sign(x):return int(x>1e-10)-int(x< -1e-10)
def pos(x):return max(0,x)
def gain(w,p,q,k):
 return tuple(pos(w[s+k]-q)-pos(w[s]-p) for s in (0,3-k))
def eq(ga,gc):
 return [s or '-' for n,s in enumerate(S) if (ga[n//2]-2)*(1 if n&1 else -1)>=-1e-10 and (gc[n%2]-3)*(1 if n&2 else -1)>=-1e-10]
@lru_cache(None)
def values(task,n):
 u=F(1,4)-F(1,4+n)
 return dict(national=30*(u+F(2,9)),local1=70*u,local2=F(35,3),choose=17.5*sqrt((u+F(2,9))/F(7,12)))[task]
L,H=F(20,7),F(20,3)
A=(L,L,H,H)
@lru_cache(None)
def profile(task,N):
 w=tuple(values(task,n) for n in N)
 a,b,c,d=w
 g,h=c-a,d-b
 lo=max(2,3-g);hi=3-h
 q0=L-2;q1=min(H-2,c-3)
 cycle=sign(hi-lo)>0 and sign(q1-q0)>0
 if cycle:
  q=(q0+q1)/2;p=q+(lo+hi)/2
  ga,gc=gain(A,p,q,1),gain(w,p,q,2)
  assert ga[0]<2<ga[1] and gc[0]>3>gc[1] and not eq(ga,gc)
  assert pos(H-q)-2>pos(L-p) and pos(d-q)-3>pos(a-p)
  assert pos(H-p)>pos(L-q)-2
  assert 3*p < F(85,6)+2*q
  assert eq(gain(A,F(85,6),q,1),gain(w,F(85,6),q,2))==["AC"]
  assert eq(tuple(v+p-q for v in gain(A,p,p,1)),tuple(v+p-q for v in gain(w,p,p,2)))
 cash=gain(w,15,15,2);coupon=gain(w,15,5,2)
 return w, (sign(h-g),int(cycle),sign(cash[1]-cash[0]),sign(coupon[1]-coupon[0]),'/'.join(eq(gain(A,15,5,1),coupon))), [*w,h-g,b+c-d,lo,hi,q0,q1]
def copies(masks):
 for tab,mask,src,col in zip(['cost_obs','crosswalk','regional_input'],masks,'ACD',['shipment_token,cost','shipment_token,shipment_id','shipment_id,region,units']):
  con.execute("delete from "+tab+" where source='copy'")
  for j,a in enumerate(J):
   if mask>>j&1:con.execute("insert into "+tab+" select 'copy',"+col+' from '+tab+' where source=? and '+col.split(',')[0]+'=?',(src,a if src=='D' else 'invoice_'+a))
def writer(name,header):
 f=open(P/(name+'.csv'),'w',newline='');files.append(f);w=csv.writer(f);w.writerow(header.split());return w
files=[]
r=writer('R42','keys pair third active dN first_dW second_dW first_K_cash second_K_cash first_K_mix second_K_mix')
for key in ('','K1'):
 W={};nums={}
 for m in range(8):
  s=''.join(i for j,i in enumerate('ABC') if m>>j&1)
  ids,R=query(list(s)+([key] if key else []),sql)
  nums[s]=R[2][1]
  W[s]=[20-F(120,6+len(ids-own[0])),15-F(30,2+len(ids-own[1]))+10-F(30,3+R[1][1]-2*('B'in s)),0]
 for i,j,k in ('ABC','ACB','BCA'):
  for active in [0,1]:
   names=[''.join(sorted(x+k*active)) for x in ('',i,j,i+j)]
   v=[]
   for l in (i,j):
    w=[W[s]['ABC'.index(l)] for s in names]
    assert dx(w)==0
    v.append([dx(w)]+[dx([pos(z-15+disc*(l in s and l!='C')) for z,s in zip(w,names)]) for disc in (0,10)])
   r.writerow([key or 'missing',i+j,k,active,dx([nums[s] for s in names]),*it.chain(*zip(*v))])
if check:
 rawA=iter(json.load(open('../A/sql.json')));rawB=map(json.loads,open('../B/reports.jsonl'));prev=csv.DictReader(open('../A/results.csv'))
out=writer('patterns','case task dN n0 nA nC nAC count W0 WA WC WAC dW switch delta_min delta_max q_min q_max sign cycle cash15 coupon15_5 NE15_5')
allrows=writer('raw','case F K R ledger task dN n0 nA nC nAC sign cycle cash15 coupon15_5 NE15_5')
counts=Counter();totals=Counter()
for mode in ['2A','2B']:
 for masks in it.product(range(8),repeat=2 if mode=='2A' else 3):
  copies(masks)
  if check:
   *ms,ids,rows=next(rawA if mode=='2A' else rawB);assert tuple(ms)==masks
  for ds in ([''] if mode=='2A' else ['','D']):
   tag='2A' if mode=='2A' else '2B'+('1' if ds else '0')
   Q=[]
   for idx,s in enumerate(S):
    q,R=query(s+ds,sql if mode=='2A' else multi)
    if check:
     key=idx if mode=='2A' else s+ds
     assert sorted(q)==ids[key] and R==rows[key]
    assert 20-F(120,6+len(q-own[0]))==A[idx]
    Q.append(q)
   dn=dx(list(map(len,Q)))
   assert Q[1]&Q[2]==Q[0] and dn>=0
   for I in ledgers:
    N=tuple(len(q-I) for q in Q)
    t=4+N[0];x=N[1]-N[0];y=N[2]-N[0];z=dx(N)
    for task in (['national','local1','local2','choose'] if mode=='2A' else ['national']):
     w,flags,more=profile(task,N)
     if check and mode=='2A':
      prevrow=next(prev)
      assert prevrow['task']==task and prevrow['ledger']=='+'.join(sorted(I)) and all(abs(float(prevrow[k])-v)<1e-9 for k,v in zip(['C0','CA','CC','CAC'],w))
     if task in ['national','local1']:assert sign(z*(t*t-x*y)-x*y*(2*t+x+y))==flags[0]
     counts[tag,task,dn,N]+=1
     allrows.writerow([tag,*masks,*(['-'] if mode=='2A' else []),'+'.join(sorted(I)),task,dn,*N,*flags])
     u=totals.setdefault((tag,task),Counter())
     u['n']+=1;u['W'+str(flags[0])]+=1;u['cashNeg']+=flags[2]<0;u['discNeg']+=flags[3]<0
     u['N+']+=dn>0;u['N+W-']+=dn>0 and flags[0]<0;u['z+W-']+=z>0 and flags[0]<0
     if flags[1]:
      u['cycle']+=1;u['N+cycle']+=dn>0;u['z+cycle']+=z>0
     assert flags[4]
for (tag,task,dn,N),n in sorted(counts.items()):
 w,flags,more=profile(task,N)
 out.writerow([tag,task,dn,*N,n,*more,*flags])
for f in files:f.close()
for k,v in totals.items():print(*k,dict(v))
print('raw sha256',hashlib.sha256((P/'raw.csv').read_bytes()).hexdigest())
# Exact comparison of open contract regions, without selecting a price.
paired=Counter();old={}
for row in csv.DictReader(open(P/'raw.csv')):
 if not row['case'].startswith('2B'):continue
 k=tuple(row[i] for i in ['F','K','R','ledger'])
 n=tuple(int(row[i]) for i in ('n0','nA','nC','nAC'))
 dn=int(row['dN'])
 def rect(n):
  _,flags,v=profile('national',n)
  return v[-4:] if flags[1] else None
 if row['case']=='2B0':old[k]=n,dn;continue
 m,d0=old[k];a,b=rect(m),rect(n)
 def adds(b,a):
  return bool(b and (not a or b[0]<a[0] or b[1]>a[1] or b[3]>a[3]))
 new,lost=adds(b,a),adds(a,b)
 pure=m[:3]==n[:3] and n[3]>m[3]
 if pure:assert not new
 for group in ['all']+(['N_increases'] if dn>d0 else [])+(['only_joint_unknown'] if pure else []):
  paired[group,bool(a),bool(b),new,lost]+=1
with open(P/'paired.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('group possible0 possible1 added lost count'.split())
 for k,v in sorted(paired.items()):w.writerow([*k,v])
