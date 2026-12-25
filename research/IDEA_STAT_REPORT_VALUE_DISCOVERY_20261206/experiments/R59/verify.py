"""R59, Python 3.10+ standard library. Run python verify.py [R54_7B/input.json]."""
import sys,json,csv
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict
from decimal import Decimal as D, getcontext
from functools import lru_cache
here=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'R54_7B'/'input.json'
raw=json.loads(src.read_text())
books=list(map(set,combinations('a0 a1 a2 a3 a4 e1 e2 e3 o1 o2 o3'.split(),3)))
own=set('a0 a1 a2 a3 a4'.split())
assert len(raw)==64 and len(books)==165
p=F(15,2)
q=F(17,3)
def avg(a):
    a=list(a)
    return sum(a)/len(a)
def vc(s,h):return F(70,4)-F(70,4+len(s-h))
@lru_cache(None)
def reaction(s,price):
    y=[max(F(0),vc(s,h)-price)/6 for h in books]
    assert 0<=min(y)<=max(y)<=1
    return F(sum(y),len(books))
def write(name,rows):
    with (here/name).open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
cells=defaultdict(list)
for fm,z,rm,report in raw:
    assert z==0
    none,a,c,ac=(frozenset(report[s]) for s in ('','A','C','AC'))
    for s in (none,a):
        assert max(vc(s,h) for h in books)<=p
        assert 20-F(120,6+len(s-own))==F(20,7)
    for s in (c,ac):assert 20-F(120,6+len(s-own))==F(20,3)
    assert c<ac
    k,l=len(c)-4,len(ac)-5
    assert k==(fm&rm).bit_count() and l==rm.bit_count()
    cells[k,l].append((c,ac))
def uv(batch,price):
    return tuple(avg(reaction(s,price) for s in side) for side in zip(*batch))
roles=[]
for price in (p,q):
    u,v=uv([z for batch in cells.values() for z in batch],price)
    b=max(F(0),F(20,3)-price)/4
    assert 0<u<v<1
    for dualA,dualC in [(0,0),(1,0),(0,1),(1,1)]:
        y=dualC*u/(1-dualA*dualC*b*(v-u))
        x=dualA*b*y
        assert y==dualC*(u+x*(v-u))
        roles.append(dict(q=str(price),dualA=dualA,dualC=dualC,u=float(u),v=float(v),
                          A=float(x),C=float(y),both=float(x*y)))
write('roles.csv',roles)
# n potential A sources. No cash, so only m dual-role fee sources can contribute.
def dec(x):return D(x.numerator)/D(x.denominator)
def solve(u,v,m,gate):
    if m==0:return u
    lo,hi=u,v
    def feedback(y):
        T=1-(1-y/4)**m if gate=='OR' else (y/4)**m
        return u+(v-u)*T
    for _ in range(155):
        y=(lo+hi)/2
        if feedback(y)>y:lo=y
        else:hi=y
    y=(lo+hi)/2
    assert abs(feedback(y)-y)<D('1e-40')
    return y
def results(prec):
    getcontext().prec=prec
    rows=[]
    for k in (0,1,2):
        groups=[(len(batch),*uv(batch,q)) for (i,l),batch in cells.items() if i==k]
        count=sum(n for n,u,v in groups)
        U={u for n,u,v in groups}
        assert len(U)==1
        u=dec(U.pop())
        V=dec(sum(n*v for n,_,v in groups)/count)
        vmin=min(dec(v) for n,_,v in groups)
        for m in (0,1,2,4,8,16,32,64,128):
            coarse=solve(u,V,m,'OR')
            fine=sum(n*solve(u,dec(v),m,'OR') for n,_,v in groups)/count
            joint=coarse*(1-(1-coarse/4)**m)
            neg_cert=(vmin-u)*(m-1)/4*(1-(1-u/4)**m)>2*(1-u/4)
            if m==0:assert abs(fine-coarse)<D('1e-40')
            if m==1:assert fine>coarse
            if neg_cert:assert fine<coarse
            if m>0:
                ya=solve(u,V,m,'AND')
                fa=sum(n*solve(u,dec(v),m,'AND') for n,_,v in groups)/count
                assert fa>=ya-D('1e-40')
            else:ya=fa=None
            rows.append(dict(k=k,states=count,m=m,u=u,v_prior=V,v_min=vmin,
                            C_OR_coarse=coarse,C_OR_public=fine,delta_OR=fine-coarse,
                            OR_C_and_any_A=joint,negative_sufficient=neg_cert,
                            C_AND_all_dual=ya,delta_AND_all_dual=fa-ya if m else None))
    return rows
r=results(60)
s=results(90)
for a,b in zip(r,s):
    for key,v in a.items():
        if isinstance(v,D):assert abs(v-b[key])<D('1e-40')
for row in s:
    for key,z in row.items():
        if isinstance(z,D):row[key]=format(z,'.16g') if abs(z)>D('1e-38') else '0'
write('disclosure.csv',s)
print('verified',len(roles),'role comparisons and',len(s),'disclosure cases')
# Three autonomous suppliers. Allow D to internalize the pre-existing demand B.
# New assumption: D's independent cost has the same distribution as A's.
from itertools import product
B=lambda s:F(65,3)-F(30,2+len(s))
L,H=F(20,7),F(20,3)
for f,z,r,M in raw:
    assert all(B(s)>p for s in M.values())
    for key in ('','A'): assert M[key]==M[key+'D']
    for key in ('','A','D','AD'):
        assert all(vc(set(M[key]),h)<=p for h in books)
    for key,s in M.items():
        assert 20-F(120,6+len(set(s)-own))==(H if 'C' in key else L)
k0,k1=[avg(B(M[key+'D'])-B(M[key]) for _,_,_,M in raw) for key in ('C','AC')]
@lru_cache(None)
def demand_counts(key,buyprice):
    without=key.replace('C','')
    return [(sum(vc(set(M[without]),hh)>=p for _,_,_,M in raw),
             sum(vc(set(M[key]),hh)>=buyprice for _,_,_,M in raw)) for hh in books]
three=[]
for price in (p,q):
    U,V=[avg(reaction(frozenset(M[key]),price) for _,_,_,M in raw)
         for key in ('C','AC')]
    R,W=[avg(reaction(frozenset(M[key]),price) for _,_,_,M in raw)
         for key in ('CD','ACD')]
    assert 0<U<R<V<W<1 and 0<k0<k1
    beta=max(F(0),H-price)/4
    # sup-norm row sums for the simultaneous map
    bound=max(beta,(k1-k0+k1)/4,max(V-U,W-R)+max(R-U,W-V))
    assert bound<F(1,2) and (p-price+k1)<4
    # Ledger-specific C participation probabilities for the four configurations.
    tables={key:[avg(max(F(0),vc(frozenset(M[key]),h)-price)/6
              for _,_,_,M in raw) for h in books] for key in ('C','AC','CD','ACD')}
    for a,c,d in product((0,1),repeat=3):
        def mapping(x,y,z):
            ua=dec(U)*(1-z)+dec(R)*z
            va=dec(V)*(1-z)+dec(W)*z
            return (a*dec(beta)*y,c*((1-x)*ua+x*va),
                    d*(dec(p-price)+y*((1-x)*dec(k0)+x*dec(k1)))/4)
        low=(D(0),)*3
        high=(D(1),)*3
        for i in range(160):
            low,high=mapping(*low),mapping(*high)
        assert max(abs(i-j) for i,j in zip(low,high))<D('1e-40')
        x,y,z=low
        assert max(abs(i-j) for i,j in zip(low,mapping(*low)))<D('1e-40')
        # Expected sales receipts with constant demand. Independent buyers pay p.
        # Conditional on its ledger, C's contribution is independent of A,D and stock.
        weights={'C':(1-x)*(1-z),'AC':x*(1-z),'CD':(1-x)*z,'ACD':x*z}
        yh=[c*sum(w*dec(tables[key][j]) for key,w in weights.items()) for j in range(len(books))]
        assert abs(avg(yh)-y)<D('1e-40')
        revD=dec(p)-z*dec(p-price)
        revA=x*y*dec(price) if price<=H else D(0)
        # If C is a pure provider it never supplies; its stand-in buys at p if indifferent.
        revC=D(0)
        for key,prob in weights.items():
            buyprice=price if c else p
            counts=demand_counts(key,buyprice)
            revC+=prob*sum((1-yy)*dec(p)*n0+yy*dec(buyprice)*n1
                           for yy,(n0,n1) in zip(yh,counts))/(len(books)*len(raw))
        nrows=sum(prob*dec(avg([F(len(M[key.replace('C','')])) for _,_,_,M in raw]))*(1-y)
                  +prob*dec(avg([F(len(M[key])) for _,_,_,M in raw]))*y for key,prob in weights.items())
        three.append(dict(q=str(price),dual=''.join(k for k,i in zip('ACD',(a,c,d)) if i) or 'none',
                          A=float(x),C=float(y),D=float(z),AC=float(x*y),ACD=float(x*y*z),
                          expected_records=float(nrows),sales_A=float(revA),sales_C=float(revC),
                          sales_B_or_D=float(revD),sales_total=float(revA+revC+revD),map_bound=float(bound)))
write('three.csv',three)
print('Checked 16 three-provider configurations; k0,k1:',k0,k1)
