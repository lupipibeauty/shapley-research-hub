"""R58. Read the 64 K=0 inventories exported by R54-7B. No new rows."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
from functools import lru_cache
from collections import defaultdict
import csv,json,sys

here=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'R54_7B'/'input.json'
hist=json.loads(src.read_text())
books=[frozenset(h) for h in combinations('a0 a1 a2 a3 a4 e1 e2 e3 o1 o2 o3'.split(),3)]
A=frozenset('a0 a1 a2 a3 a4'.split())
def val(n):return Q(70,4)-Q(70,4+n)
def avg(vals):
    vals=list(vals)
    return sum(vals,Q(0))/len(vals)

assert len(hist)==64 and len(books)==165
raw=[]
for f,zero,r,report in hist:
    assert zero==0
    # D absent in all comparisons. Existing copies remain available.
    S=[frozenset(report[k]) for k in ('','A','C','AC')]
    k,l=len(S[2])-4,len(S[3])-5
    assert k==(f&r).bit_count() and l==r.bit_count()
    for s,expected in zip(S,[Q(20,7)]*2+[Q(20,3)]*2):
        assert 20-Q(120,6+len(s-A))==expected
    for h in books:
        assert all(val(len(s-h))<=Q(15,2) for s in S[:2])
        assert S[2]<=S[3]
    raw.append((k,l,S[2],S[3]))

@lru_cache(None)
def local(q,s):
    ans=tuple(max(Q(0),val(len(s-h))-q)/6 for h in books)
    assert min(ans)>=0 and max(ans)<=1
    return ans

out=[]
for q in (Q(17,3),Q(37,6),Q(20,3)):
    b=(Q(20,3)-q)/4
    cells=defaultdict(list)
    for k,l,c,ac in raw:
        cells[k,l].append((local(q,c),local(q,ac)))
    assert len(cells)==10
    def solve(batch):
        # Integrate out the ledger only after computing each ledger's buying option.
        u=avg(avg(i) for i,j in batch)
        v=avg(avg(j) for i,j in batch)
        y=u/(1-b*(v-u))
        x=b*y
        assert y==avg((1-x)*avg(i)+x*avg(j) for i,j in batch)
        return (u,v,x,y,x*y)
    for fixed in (0,1):
        for n in range(4):
            bins=[(k,l) for k,l in cells if (k,l)[fixed]==n]
            if len(bins)<2:continue
            pooled=[item for key in bins for item in cells[key]]
            u,v,x,y,joint=solve(pooled)
            def utility(group,xa):
                # Conditional on a ledger the contribution cutoff is 6 times this mean.
                return 3*avg(avg((1-xa)*u0[h]+xa*v0[h] for u0,v0 in group)**2
                             for h in range(len(books)))
            base=utility(pooled,x)
            privateU=publicU=Q(0)
            fine=[]
            priv=[]
            for key in bins:
                batch=cells[key]
                a,c,s,t,z=solve(batch)
                assert (u==a if fixed==0 else v==c)
                # Only C sees the finer count. A uses the coarse best response.
                yp=(1-x)*a+x*c
                privateU+=len(batch)*utility(batch,x)/len(pooled)
                publicU+=len(batch)*utility(batch,s)/len(pooled)
                fine.extend([(s,t,z)]*len(batch))
                priv.extend([(x,yp,x*yp)]*len(batch))
            assert tuple(avg(col) for col in zip(*priv))==(x,y,joint)
            fx,fy,fz=(avg(col) for col in zip(*fine))
            assert privateU>=base
            if b:
                assert (fx>x and fy>y) if fixed==0 else (fx<x and fy<y)
                assert fz>joint
            else:assert (fx,fy,fz)==(x,y,joint)
            out.append(dict(q=str(q),coarse='k' if fixed==0 else 'l',known=n,
                            states=len(pooled),A_before=float(x),C_before=float(y),
                            joint_before=float(joint),public_dA=float(fx-x),
                            public_dC=float(fy-y),public_dJoint=float(fz-joint),
                            public_dU_C=float(publicU-base),private_dU_C=float(privateU-base),
                            private_dA=0,private_dC=0,private_dJoint=0))
with (here/'comparison.csv').open('w',encoding='utf8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=out[0],lineterminator='\n')
    w.writeheader()
    w.writerows(out)
print('checked',len(hist),'inventories,',len(books),'ledgers,',len(out),'conditional comparisons')
