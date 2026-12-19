import csv,itertools as it
from collections import Counter
w=csv.writer(open('pricing.csv','w'))
w.writerow('task fixed f r rev0 revCount revId p0 pCount pId'.split())
cnt=Counter()
for key,g in it.groupby(csv.DictReader(open('intervals.csv')),lambda r:tuple(r[x] for x in ['task','fixed','f','r'])):
 a=list(g)
 def optim(j):
  return max((float(r['hi'])*sum(float(r[k+'_buyers']) for k in ['base','countMinusBase','idMinusCount'][:j]),float(r['hi'])) for r in a)
 h=[optim(j) for j in [1,2,3]]
 w.writerow([*key,*[x for x,y in h],*[y for x,y in h]])
 for j in [1,2]:
  d=h[j][0]-h[j-1][0]
  cnt[key[0],j,'+' if d>1e-8 else '-' if d< -1e-8 else '=']+=1
print(cnt)
