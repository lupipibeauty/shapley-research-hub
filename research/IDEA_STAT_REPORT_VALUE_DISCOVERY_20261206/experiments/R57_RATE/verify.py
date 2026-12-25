"""Recheck the R57 rate bound. Run python3 verify.py [path/to/optimized.csv]."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import csv
import sys

here = Path(__file__).resolve().parent
src = Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'R57'/'optimized.csv'

def shares(J, name):
    if name == 'diffuse':
        return [Q(1,J)]*J
    assert name in ('concentrated','backup')
    anchor = (Q(1,2) if J>1 else Q(1)) if name=='concentrated' else Q(0)
    return sorted([anchor]+[Q(1,2*(J-1)) for _ in range(J-1)], reverse=True)

def signed_gain(w):
    dist = {Q(0):1}
    for i in range(1,len(w)-1,2):
        new = defaultdict(int)
        for v,n in dist.items():
            for step,count in [(-1,1),(0,7),(1,1)]:
                new[v+step*w[i]] += count*n
        dist = new
    N = sum(dist.values())
    assert N == 9**((len(w)-1)//2)
    assert all(dist[-v] == n for v,n in dist.items())
    return sum(max(Q(0),w[0]+v)*n for v,n in dist.items())/(432*N)

def flip(z):
    u=list(z)
    for i in range(0,len(z)-1,2):
        if z[i:i+2]==(0,2):
            u[i:i+2]=1,1
        elif z[i:i+2]==(1,1):
            u[i:i+2]=0,2
    return tuple(u)

def external(w,x):
    return sum((v for v,s in zip(w,x[1:]) if s>0), Q(0))

def label(w,x):
    # One pooled message plus at most three local-count labels per K.
    a,j,*tail=x
    if (a,j) in ((2,0),(1,1)):
        other=(3-a,1-j)+flip(tuple(tail))
        assert sum(other)==sum(x) and flip(other[2:])==x[2:]
        l,r=(x,other) if a==2 else (other,x)
        if external(w,r)>external(w,l):
            return 3
    return a

def direct(w,q):
    # All inventories, no use of the signed sum or pair-gain formula.
    # Compute the full-disclosure optimum r_K given q from the inventories.
    groups=defaultdict(lambda:[0,Q(0),Q(0),Q(0)])
    totals=defaultdict(lambda:[0,Q(0)])
    for x in product(range(3),repeat=len(w)+1):
        k=sum(x)
        a=x[0]
        g=Q(a,1+a)-q*(a>0)
        h=q*(a>0)+external(w,x)/2
        bucket=groups[k,label(w,x)]
        bucket[0]+=1
        bucket[1]+=g
        bucket[2]+=h
        bucket[3]+=g*h
        totals[k][0]+=1
        totals[k][1]+=h-g
    diff=Q(0)
    for (k,msg),(n,G,H,GH) in groups.items():
        count,balance=totals[k]
        r=max(Q(0),balance/(2*count))
        assert 0<=r<=1 and 0<=r+G/n<2
        full=(GH+r*(H-G)-n*r*r)/2
        pooled=n*(r+G/n)*(H/n-r)/2
        if msg!=3:
            assert pooled==full
        diff+=pooled-full
    return diff/3**(len(w)+1)

def check_local(J,W):
    # Count all states by total s via the coefficients of (1+x+x^2)^J.
    c=[1]
    for _ in range(J):
        prev=c
        c=[0]*(len(prev)+2)
        for t,n in enumerate(prev):
            for i in (0,1,2):
                c[t+i]+=n
    # d[s] is the conditional mean number of nonempty groups.
    d=[J*(1-Q(prev[s] if s<len(prev) else 0,n)) for s,n in enumerate(c)]
    assert all(0<=y-x<=1 for x,y in zip(d,d[1:]))
    # If e=1 and total is s+1, a=1 and a=2 have counts c[s] and c[s-1].
    gain=sum(Q(c[s]*c[s-1],c[s]+c[s-1])*(d[s]-d[s-1])
             for s in range(1,len(c))) * W / (24*J*3**(J+1))
    assert 0<=gain<=W/(144*J)
    return gain

out=[]
with src.open(encoding='utf-8-sig') as f:
    for row in csv.DictReader(f):
        G=int(row['G'])
        w=shares(G-1,row['case'])
        S=sum(v*v for v in w)
        for k,x in [('sum_sq',S),('largest',w[0]),('exposed',sum(w))]:
            assert abs(float(row[k])-float(x))<1e-12
        gain=signed_gain(w)
        old=w[0]/432
        assert abs(float(row['pair'])-float(row['full'])-float(old))<1e-12
        assert gain>=old and (gain>old)==(sum(w[1:-1:2])>w[0])
        assert S<=2*(3888*gain)**2 and 648*gain*gain<=S
        assert abs(float(row['gap_upper'])**2-float(S/648))<1e-12
        ke=check_local(G-1,sum(w))
        assert abs(float(ke)-(float(row['KE'])-float(row['full'])))<1e-12
        check='DP'
        if G<=10:
            assert direct(w,Q(row['q']))==gain
            check='DP+all_states'
        out.append(dict(G=G,J=G-1,case=row['case'],single=float(old),
                        joint=float(gain),joint_exact=str(gain),
                        KE_gain=float(ke),
                        upper=row['gap_upper'],check=check))
assert len(out)==21
with (here/'results.csv').open('w',newline='',encoding='utf-8') as f:
    writer=csv.DictWriter(f,fieldnames=out[0],lineterminator='\n')
    writer.writeheader()
    writer.writerows(out)
print('Verified',len(out),'cases, full state enumeration in',
      sum(r['check']=='DP+all_states' for r in out))
