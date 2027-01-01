from collections import Counter,defaultdict
import csv,itertools,hashlib,sys
from pathlib import Path
p=Path(sys.argv[1] if len(sys.argv)>1 else '../R664/summer/matrix.csv')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='be8600845cc523426479b043886e397cf5e3230c881232c4530d58fa7912942a'
cells=defaultdict(lambda:defaultdict(Counter))
for c,s,z,n in list(csv.reader(p.open()))[1:]:cells[c][int(s)][int(z)]=int(n)
import random
mode=sys.argv[2] if len(sys.argv)>2 else 'largest'
assert mode in ('largest','random')
tot=Counter();examples={}
basecount=tot;results=defaultdict(Counter)
with open(mode+'.csv','w') as f:
 out=csv.writer(f);out.writerow('rule cell A B C focal zone weight cost d00 d01 d10 d11 action identity nonlocal'.split())
 for c,ss in sorted(cells.items()):
  ids=sorted(ss,key=lambda s:(-sum(ss[s].values()),s))[:3]
  if len(ss)<5:continue
  if mode=='random':ids=random.Random('665C'+c).sample(sorted(ss),3)
  base=sum((v for s,v in ss.items() if s not in ids),Counter())
  if sum(base.values())<5:continue
  tot=basecount
  tot['cells']+=1
  src=sum((Counter(v.keys()) for s,v in ss.items() if s not in ids),Counter())
  zones=sorted(set().union(*ss.values()))
  for i in ids:
   tot=basecount
   own=ss[i];tot['firms']+=1;tot['multi']+=int(len(own)>1)
   others=[s for s in ids if s!=i]
   both={r:{z:[] for z in zones} for r in ('full','detail')}
   for bits in itertools.product((0,1),repeat=2):
    dat=[ss[s] for s,a in zip(others,bits) if a]
    n=sum(dat,base);k=sum([Counter(d.keys()) for d in dat],src)
    var={z:n[z]+n[z]**2/(1+own[z]) for z in zones}
    vals=[];detail=[]
    for a in (0,1):
     hidden={z for z in zones if n[z]+a*own[z]<5 or k[z]+a*(z in own)<2}
     D=sum(var[z] for z in sorted(hidden))
     vals.append({z:(n[z]/(1+own[z]))**2/((D if z in hidden else var[z]) or 1) for z in zones})
     detail.append({z:0 if z in hidden else vals[-1][z] for z in zones})
    for z in zones:
     both['detail'][z].append((detail[0][z],detail[1][z]))
     diff=both['full']
     assert vals[1][z]>=vals[0][z]-1e-10
     diff[z].append((vals[0][z],vals[1][z]))
   for rule,diff in both.items():
    diff['all']=[tuple(sum(diff[z][j][a] for z in zones)/len(zones) for a in (0,1)) for j in range(4)]
    for z,w,cost in itertools.product(diff,(4,6),(.25,.55)):
     g=[round(max(0,w*b-1)-max(0,w*a-1)+.1-cost,10) for a,b in diff[z]]
     label='switch' if min(g)<0<max(g) else 'tie' if 0 in g else 'yes' if min(g)>0 else 'no'
     identity=g[1]*g[2]<0
     nonlocal_gain=z!='all' and z not in own and max(g)>0
     tot=results[(rule,'all' if z=='all' else 'one')]
     tot[label]+=1;tot['identity']+=identity;tot['nonlocal']+=nonlocal_gain
     out.writerow([rule,c,*ids,i,z,w,cost,*g,label,int(identity),int(nonlocal_gain)])
     if identity and nonlocal_gain and 'example' not in examples:
      examples['example']=[c,ids,i,z,w,cost,g,base,src,[ss[s] for s in ids],diff[z]]
print(mode,basecount)
for key,cnt in results.items():
 print(key,dict(cnt))
 if key[0]=='detail':assert cnt['nonlocal']==0
print(examples)
