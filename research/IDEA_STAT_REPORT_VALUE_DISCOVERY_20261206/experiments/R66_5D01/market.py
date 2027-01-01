from collections import Counter,defaultdict
import csv,itertools,random,json,sys
from pathlib import Path
root=Path(__file__).parent
db=defaultdict(Counter)
for _,s,z,n in csv.reader((root/'data.csv').open()):db[int(s)][int(z)]=int(n)
abc=[638,858,891]
base=set(db)-set(abc)
zones=sorted(set().union(*db.values()))
def coverage(z):
 if z not in zones:raise ValueError()
 return [sum(db[s][z] for s in base)]+[db[s][z] for s in abc]
def scenario(mask,total):
 if len(mask)!=3 or set(mask)-set('01'):raise ValueError()
 released=[];den=0
 for z in zones:
  counts=[db[s][z] for s in base]+[db[s][z] for s,a in zip(abc,mask) if a=='1']
  n=sum(counts)-int(mask[1])*db[858][z]
  v=1/(1+db[858][z]);var=n+n*n*v
  if sum(counts)>=5 and sum(x>0 for x in counts)>=2:released.append(z)
  else:den+=var
  if z==35:target=var;cov=n*v
 return [released,cov**2/target if 35 in released else cov**2/den if total and den else 0]
def draw(seed=665):
 r=random.Random(seed)
 return int(r.random()<.8),int(r.random()<.2)
if __name__=='__main__':
 for m in itertools.product('01',repeat=3):
  k=''.join(m);print(k,scenario(k,True),scenario(k,False))
 print(draw())
