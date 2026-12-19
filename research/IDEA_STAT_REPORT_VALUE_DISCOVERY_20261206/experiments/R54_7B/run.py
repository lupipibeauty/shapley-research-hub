import json,csv,itertools as it,math
from collections import defaultdict,Counter
from statistics import mean
eps=1e-9
tasks=['national','local1','local2','choose']
books=list(map(set,it.combinations('a0 a1 a2 a3 a4 e1 e2 e3 o1 o2 o3'.split(),3)))
def W(t,n):
 u=.25-1/(4+n)
 return (30*(u+2/9),70*u,35/3,17.5*math.sqrt((u+2/9)/(7/12)))[t]
def B(n): return 65/3-30/(2+n)
def threshold(v,b):
 if mean(v)-b<3-eps:return -1
 for j,x in enumerate(sorted(v,reverse=True),1):
  z=(sum(sorted(v,reverse=True)[:j])-3*len(v))/j
  if j==len(v) or z>=sorted(v,reverse=True)[j]-eps:return z
def sales(w,p):return int(w+eps>=p)
def evaluate(data,p):
 out=[0.]*7
 for b,v,n,m,lim in data:
  join=p<=lim+eps
  w,l=(v,m) if join else (b,n)
  a=20/3 if join else 20/7
  buyers=sales(w,p)+sales(B(l),p)+sales(a,p)
  for j,x in enumerate((join,l,max(w-p,0)-3*join,B(l),max(B(l)-p,0),p*buyers,buyers)):
   out[j]+=x
 return [x/len(data) for x in out]
def delta(a,b):return [x-y for x,y in zip(a,b)]
raw=json.load(open('input.json'))
assert len(raw)==64
file=open('intervals.csv','w');wr=csv.writer(file)
fields='join records Cnet Bvalue Bnet revenue buyers'.split()
wr.writerow('task fixed f r lo hi'.split()+[a+'_'+j for a in ['base','countMinusBase','idMinusCount'] for j in fields])
for fixed in ['','A','D','AD']:
 groups=defaultdict(list)
 for f,k,r,s in raw:
  key=''.join(sorted(fixed+'C'))
  groups[f.bit_count(),r.bit_count()].append((set(s[fixed]),set(s[key])))
 for t in range(4):
  cnt=Counter()
  for (f,r),pairs in groups.items():
   assert len(set(tuple(sorted(x)) for x,y in pairs))==1
   data=[[],[],[]];points={0,20/7,20/3}
   for book in books:
    b=W(t,len(pairs[0][0]-book))
    vs=[W(t,len(y-book)) for x,y in pairs]
    base=threshold(vs,b)
    count={m:threshold([v for v,(x,y) in zip(vs,pairs) if len(y)==m],b) for m in set(len(y) for x,y in pairs)}
    for v,(x,y) in zip(vs,pairs):
     n,m=len(x),len(y)
     points.update([b,v,B(n),B(m)])
     for d,z in zip(data,[base,count[m],threshold([v],b)]):
      if z>0:points.add(z)
      d.append((b,v,n,m,z))
   P=sorted(points);seen=set()
   for lo,hi in zip(P,P[1:]):
    if hi-lo<eps:continue
    a,h,i=[evaluate(d,(lo+hi)/2) for d in data]
    e,g=delta(h,a),delta(i,h)
    assert min(e[2],g[2])>-eps
    for mode,k in [('count',e),('id',g)]:
     for j in [0,1,2,3,4,5]:
      if abs(k[j])>eps:seen.add(mode+fields[j]+('+' if k[j]>0 else '-'))
    wr.writerow([tasks[t],fixed or '-',f,r,lo,hi,*a,*e,*g])
   cnt.update(seen)
  print(fixed or '-',tasks[t],dict(sorted(cnt.items())))
file.close()
