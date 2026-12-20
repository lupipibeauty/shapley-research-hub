import os,csv,math
from itertools import product
from collections import defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f))
# Enumerate without symmetry, optimize each K, independently verify reported feasible profit.
def brute(G,w,q,mode):
 bins=defaultdict(list)
 j=w.index(max(w))+1
 for s in product(range(3),repeat=G):
  a=s[0];K=sum(s)
  key=s
  if mode=='KE': key=(K,bool(a))
  if mode=='pair' and (a,s[j]) in [(2,0),(1,1)]:
   key=(-1,)+s[1:j]+s[j+1:]
  g=a/(a+1)-q*(a>0)
  h=q*(a>0)+.5*sum(v*(n>0) for n,v in zip(s[1:],w))
  bins[K,key].append((g,h))
 kt=defaultdict(list)
 for (K,key),z in bins.items():kt[K]+=z
 r={K:max(0,sum(h-g for g,h in z)/(2*len(z))) for K,z in kt.items()}
 t=0
 for (K,key),z in bins.items():
  y=(r[K]+sum(g for g,h in z)/len(z))/2
  t+=y*sum(h-r[K] for g,h in z)
 return (1-sum(w))/3+t/3**G
cnt=0
for row in read('optimized'):
 G=int(row['G']);m=G-1;q=float(row['q'])
 if G>5:continue
 w=[1/m]*m
 if row['case']!='diffuse':
  if m>1:w=[.5]+[.5/(m-1)]*(m-1)
  if row['case']=='backup':w[0]=0.
 for mode in ['full','KE','pair']:
  p=brute(G,w,q,mode)
  assert abs(p-float(row[mode]))<1e-12
  for e in [-.0001,.0001]:
   if 0<=q+e<=.5:assert brute(G,w,q+e,mode)<=p+1e-12
  cnt+=1
print('direct policy checks',cnt)
for z in read('joint'):
 gate=z['gate'];D=float(z['D']); pi=float(z['profit']); j=1 if gate=='single' else 2
 for k in range(101):
  x=k/100;T={'single':x,'both':x*x,'either':2*x-x*x}[gate]
  assert (D*T+j/2)**2/8-j*x*x<=pi+1e-12
print('joint relaxed objective checks',len(read('joint'))*101)
assert len(read('fields'))==140 and len(read('cost'))==12
print('passed')
