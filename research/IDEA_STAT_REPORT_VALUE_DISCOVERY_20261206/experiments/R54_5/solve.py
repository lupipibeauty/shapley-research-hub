import csv,json,itertools as it
from functools import lru_cache
from math import sqrt
from collections import Counter
from pathlib import Path
import sys
L,H=20/7,20/3
J=['a2','a3','a4']
I=list(map(set,it.combinations(['a0','a1',*J,'e1','e2','e3','o1','o2','o3'],3)))
def group(mask):
    return {x for j,x in enumerate(J) if mask>>j&1}
def values(t,n):
    u=.25-1/(4+n)
    return [30*(u+2/9),70*u,35/3,17.5*sqrt((u+2/9)/(7/12))][t]
def audit(path):
    seen=set()
    for line in open(path):
        f,k,r,ids,_=json.loads(line);seen.add((f,k,r))
        for s,z in ids.items():
            extra=group((7 if 'A'in s else f)&(7 if 'C'in s else k)&(7 if 'D'in s else r))
            assert set(z)=={'a0','e1'}|extra|({'a1'} if 'A'in s else set())|({'e2','e3'} if 'C'in s else set())
    assert len(seen)==512
@lru_cache(None)
def state(t,f,r):
    c={'a0','e1','e2','e3'}|group(f&r)
    d=c|{'a1'}|group(r)
    return [(values(t,len(c-i)),values(t,len(d-i))) for i in I]
def limit(x):
    c,d=zip(*x)
    common=min(H-2,min(d)-3)
    # at least k starters C. max q at which A strictly joins in the limit
    ranked=sorted(c,reverse=True)
    q=L-2
    for k,v in enumerate(ranked,1):
        u=k/len(c)
        qa=H-2/u if u*(H-L)>=2 else L+u*(H-L)-2
        q=max(q,min(v-3,qa))
    strict=min(q,common)
    def test(price):
        u=sum(z>price+3 for z in c)/len(c)
        return min(d)>price+3 and u*max(H-price,0)+(1-u)*max(L-price,0)>2
    assert test(strict-1e-7) and not test(strict+1e-7)
    return common,strict
@lru_cache(None)
def pair(t,f,r,g,s):
    z=state(t,f,r);y=state(t,g,s)
    assert all(abs(c-v)<=6 and abs(d-h)<=6 for (c,d),(v,h) in zip(z,y))
    pool=limit([((a+c)/2,(b+d)/2) for (a,b),(c,d) in zip(z,y)])
    full=tuple(map(min,zip(limit(z),limit(y))))
    return (*pool,*full)
if __name__=='__main__':
    if len(sys.argv)>1:audit(sys.argv[1])
    with open('tasks.csv','w') as fp:
        w=csv.writer(fp);w.writerow('task F K R pool_AC pool_unique full_AC full_unique'.split())
        for t,name in enumerate(['national','local1','local2','choose']):
            rows=[]
            for f,k,r in it.product(range(8),repeat=3):
                a=pair(t,f,r,f,7);w.writerow([name,f,k,r,*a]);rows.append(a)
            print(name,len(rows),'min/max',[(min(z),max(z)) for z in zip(*rows)],'early loss',sum(a-c>1e-8 for a,b,c,d in rows),sum(b-d>1e-8 for a,b,c,d in rows))
    masks=[(f,r) for f,r in it.product(range(8),repeat=2) if f&r==f]
    with open('pairs.csv','w') as fp:
        w=csv.writer(fp);w.writerow('C1 AC1 C2 AC2 pool_AC pool_unique full_AC full_unique'.split())
        diff=Counter()
        for x,y in it.combinations(masks,2):
            a,b,c,d=pair(1,*x,*y);w.writerow([*x,*y,a,b,c,d])
            diff[round(d-b,8)]+=1
        print(diff)
