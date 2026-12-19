"""Sequential conditional signing. All prices committed before message, no cash."""
from collections import Counter
from math import inf
import csv,heapq,itertools
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'R54_5'))
from solve import state
A=14/3
B=lambda r:65/3-30/(7+r.bit_count())
B0=85/6
def solve(r,s,mode):
    T=Counter((x[1],y[1]) for x,y in zip(state(1,0,r),state(1,0,s)))
    prices=sorted({B0,B(r),B(s)})
    @lru_cache(None)
    def value(q,ceiling):
        # willingness at q; payment conditional on buying relaxed to ceiling
        X={0.,.5,1.}
        for a,b in T:
            u=max(0,a-q)-3;v=max(0,b-q)-3
            if u*v<0:X.add(-u/(v-u))
        best=(-inf,)
        for p in prices:
            base=p*(p<=B0)
            def at(t):
                z=base;prob=0
                for (a,b),n in T.items():
                    if (1-t)*max(0,a-q)+t*max(0,b-q)>=3-1e-12:
                        prob+=n/165
                        z+=n/165*(A-base+(1-t)*(p*(p<=B(r))+ceiling*(a>=q))+t*(p*(p<=B(s))+ceiling*(b>=q)))
                return z,prob
            points={t:at(t) for t in X}
            if mode!='full':best=max(best,(*points[.5],q,p,.5,.5,1))
            if mode=='none':continue
            for l in X:
                if l>=.5 or (mode=='full' and l!=0):continue
                for h in X:
                    if h<=.5 or (mode=='full' and h!=1):continue
                    m=(h-.5)/(h-l)
                    z,f=[m*i+(1-m)*j for i,j in zip(points[l],points[h])]
                    best=max(best,(z,f,q,p,l,h,m))
        return best
    knots={0}
    for a,b in T:
        knots.update([a,b,a-3,b-3,max((a+b)/2-3,a-6,b-6)])
    knots=sorted(v for v in knots if 0<=v<=max(max(t) for t in T)-3)
    ans=max(value(v,v) for v in knots)
    if mode!='any':return (*ans,0)
    queue=[]
    def put(a,b):heapq.heappush(queue,(-value(a,b)[0],a,b))
    for a,b in zip(knots,knots[1:]):put(a,b)
    while -queue[0][0]>ans[0]+1e-7:
        _,a,b=heapq.heappop(queue);c=(a+b)/2
        ans=max(ans,value(c,c));put(a,c);put(c,b)
    return (*ans,max(0,-queue[0][0]-ans[0]))
def main():
    cache={}
    with open('classes.csv','w') as fp:
        out=csv.writer(fp);out.writerow('R1 R2 common mode profit success qC p postLow postHigh massLow gap'.split())
        for r,s in itertools.combinations_with_replacement(range(8),2):
            key=(r.bit_count(),s.bit_count(),(r&s).bit_count())
            if key[0]>key[1] or key in cache:continue
            cache[key]=[]
            for mode in ['none','full','any']:
                a=solve(r,s,mode);out.writerow([r,s,key[2],mode,*a]);cache[key].append(a)
            print(key,*[(round(z[0],6),round(z[1],5),round(z[2],4),round(z[4],3),round(z[5],3)) for z in cache[key]])
    with open('states.csv','w') as fp:
        out=csv.writer(fp);out.writerow('c1 R1 c2 R2 none full any'.split())
        masks=[(f,r) for f,r in itertools.product(range(8),repeat=2) if f&r==f]
        count=Counter()
        for (f,r),(g,s) in itertools.combinations(masks,2):
            key=(*sorted([r.bit_count(),s.bit_count()]),(r&s).bit_count())
            x,y,z=[a[0] for a in cache[key]]
            assert z>=max(x,y)-1e-7
            out.writerow([f,r,g,s,x,y,z])
            count[(round(y-x,6)>0,round(y-x,6)<0,z-max(x,y)>1e-6)]+=1
        print(count)
if __name__=='__main__':main()
