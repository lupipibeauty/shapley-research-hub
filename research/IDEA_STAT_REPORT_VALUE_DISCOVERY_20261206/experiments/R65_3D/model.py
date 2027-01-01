"""R65-3D reproducible tables. Run python model.py. Exact rational arithmetic.
Proof and tests cover rho=2/5, delta=1, prior=1/2 (and known 0,1).
T=K-R, S=outside consumer surplus on success. Q is Fraction.
"""
from fractions import Fraction as Q
from itertools import product
from math import prod

def curve(p,kind):
    assert p in [0,Q(1,2),1] and kind in 'NFB'
    # B: private information with basic price fixed at 1.
    # Conditional on peers' messages. Net receipts before production cost.
    u=[(0,1,'base'),(Q(7,10),Q(26,5),'L1'),(1,6,'all')]
    if kind=='N':
        u += [(Q(1,5),3-p/5,'H1'),(Q(2,5),Q(23,5)-2*p/5,'H')]
    else:
        a=(1-p)/5
        b=(2-p)/5
        u += [(a,1+10*a,'H10'),(Q(1,5),3-2*p/5,'H1premium'),
              (b,1+9*b,'H1H20'),(Q(2,5),Q(23,5)-3*p/5,'Hpremium'),(Q(2,5),Q(21,5),'H')]
    if kind=='B': u=[row for row in u if 'premium' not in row[-1]]
    best={}
    for x,y,s in u:
        if x not in best or best[x][0]<y: best[x]=(y,s)
    hull=[]
    def slope(l,h):return (h[1]-l[1])/(h[0]-l[0])
    for x,(y,s) in sorted(best.items()):
        pt=(x,y,s)
        while len(hull)>1 and slope(hull[-2],hull[-1])<=slope(hull[-1],pt): hull.pop()
        hull.append(pt)
    return [(a[0],b[0],slope(a,b),b[2]) for a,b in zip(hull,hull[1:])]


def rows(p,k):
    groups=[((1-p)/5,10), (p/5,9), ((1-p)/5,9), (p/5,8), (Q(3,10),6),(Q(3,10),5)]
    if k=='N':groups=[(Q(1,5),10-p),(Q(1,5),9-p),(Q(3,10),6),(Q(3,10),5)]
    lo=Q(0)
    for mass,g in groups:
        if mass:
            s=next(s for a,b,s,_ in curve(p,k) if a<=lo<b)
            yield mass,g,s
            lo+=mass

def solve(ps,k,T,S=0,tie=True):
    n=len(ps)
    if k=='C':
        results=[(prod(p if z else 1-p for p,z in zip(ps,zs)),solve(list(map(Q,zs)),'N',T,S,tie)) for zs in product((0,1),repeat=n)]
        return tuple(sum(w*v for w,v in zip([w for w,_ in results],vs)) for vs in zip(*(v for _,v in results)))
    ks=k*n if len(k)==1 else k
    assert len(ks)==n
    cut=lambda x:x>=T if tie else x>T
    profits=Q(n)
    W=n+sum(ps)*Q(2,5)
    rate=loss=Q(0)
    for a in product(*(rows(p,h) for p,h in zip(ps,ks))):
        m=prod(i[0] for i in a)
        g=sum(i[1] for i in a)
        score=sum(i[2] for i in a)
        if cut(score):
            rate+=m
            profits+=m*(score-T)
            W+=m*(g-T+S)
        for i,p in enumerate(ps):
            opts=[tag for lo,hi,s,tag in curve(p,ks[i]) if cut(score-a[i][2]+s)]
            if opts and 'premium' in opts[-1]:
                loss+=m*Q(3,5)*p
    return profits,rate,W-loss,loss


def report():
    print('K=11. B means inspection at fixed basic price 1. Loss = restricted basic use.')
    print('T regime profit completion welfare loss consumer_surplus_outside')
    p=Q(1,2)
    for t in (Q(11,2),Q(7),Q(49,5),Q(101,10)):
        for k in ('NN','NF','FF','C','BB'):
            out=solve([p,p],k,t,(11-t)/2)
            print(t,k,*[f'{float(v):.6g}' for v in (*out,out[1]*(11-t)/2)])
    # Check exact formulas on every interior interval, including limits
    for k,a,b in [('NN',Q(1008,100),Q(64,100)),('NF',Q(950,100),Q(58,100)),('FF',Q(890,100),Q(52,100))]:
        scores=[sum(z) for z in product(*([s for _,_,s,_ in curve(p,h)] for h in k))]
        assert not any(Q(19,2)<s<Q(61,6) for s in scores)
        for t in [Q(19,2),Q(49,5),Q(61,6)]:
            assert solve([p,p],k,t)[0]==a-b*t
    assert solve([p],'N',3)[:3]==(Q(16,5),Q(2,5),Q(18,5))
    assert solve([p],'F',3)[0]==Q(31,10)
    assert solve([p],'C',3)[:3]==(Q(13,4),Q(11,20),Q(81,20))
    print('Exact interval and one-source checks passed')
    print('Three complementary firms T=14, S=1')
    for k in ['NNN','NNF','NFF','FFF','C']:
        print(k,*[float(v) for v in solve([p]*3,k,14,1)])
if __name__=='__main__':
    report()

