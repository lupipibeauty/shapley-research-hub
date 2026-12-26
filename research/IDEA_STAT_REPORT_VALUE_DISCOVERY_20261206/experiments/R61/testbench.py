from itertools import product, combinations
from collections import Counter
import json
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
from fractions import Fraction as Q
from functools import lru_cache

R=json.loads(Path(__file__).resolve().parent.joinpath('../R54_7B/input.json').read_text())
books=[set(h) for h in combinations('a0 a1 a2 a3 a4 e1 e2 e3 o1 o2 o3'.split(),3)]
bits=np.array(list(product([0,1],repeat=3)),float)
keys=[''.join(c for c,x in zip('ACD',row) if x) for row in bits]
lim=np.array([4.,6.,4.])
@lru_cache(None)
def values(s,k):
    va=20-Q(120,6+len(set(s)-set('a0 a1 a2 a3 a4'.split())))
    vb=Q(65,3)-Q(30,2+len(s))
    vc=Q(70,4)-Q(70,4+k)
    return va+vb+vc,vc
hist=Counter()
for *_,m in R:
    for h in books:
        v,c=zip(*(values(tuple(sorted(m[z])),len(set(m[z])-h)) for z in keys))
        hist[v,c[2]-c[0]]+=1
print(keys,len(hist),sum(hist.values()),flush=True)
assert len(R)==64 and len(books)==165
# Costs normalized on [0,1]^3. Each row of the half-space matrix is A x <= b.
@lru_cache(None)
def vertices(M):
    I=np.array(list(combinations(range(len(M)),3)))
    A=np.array(M)[I]
    ok=np.abs(np.linalg.det(A))>1e-8
    return I[ok],np.linalg.inv(A[ok])
def integrate(A,b):
    I,inv=vertices(tuple(map(tuple,A)))
    V=np.einsum('ijk,ik->ij',inv,b[I])
    V=np.unique(np.round(V[(V@A.T<=b+1e-9).all(1)],12),axis=0)
    if len(V)<4 or np.linalg.matrix_rank(V[1:]-V[0],tol=1e-9)<3:return 0,np.zeros(3)
    h=ConvexHull(V)
    ref=V.mean(axis=0)
    pts=V[h.simplices]
    vols=np.abs(np.linalg.det(pts-ref))/6
    assert abs(vols.sum()-h.volume)<1e-8
    return vols.sum(),vols@((pts.sum(axis=1)+ref)/4)
def calc(v,mult,absent=-1):
    idx=np.arange(len(bits))
    if absent!=-1:
        v=v-lim[absent]*bits[:,absent]
        idx=np.array([max((k,k+2**(2-absent)),key=lambda j:v[j]) for k in np.where(bits[:,absent]==0)[0]])
    scale=lim.copy()
    if absent!=-1:scale[absent]=0
    probs=np.zeros(8)
    cost=np.zeros(8)
    mean=np.zeros(3)
    for i in idx:
        j=idx[idx!=i]
        A=np.vstack((np.eye(3),-np.eye(3),(bits[i]-bits[j])*scale))
        b=np.r_[np.ones(3),np.zeros(3),(v[i]-v[j])/mult]
        probs[i],x=integrate(A,b)
        mean+=x
        cost[i]=x@(bits[i]*scale)
    assert abs(probs.sum()-1)<1e-8 and np.max(abs(mean-.5))<1e-8
    return np.r_[probs@v-cost.sum(),cost.sum(),probs@bits,probs[-1],probs[0]]
def comp():
    out=[]
    for (val,cd),n in hist.items():
        v=np.array(val,float)
        x,y=calc(v,1),calc(v,2)
        rent=sum(x[0]-calc(v,1,i)[0] for i in range(3))
        assert abs(rent-x[1])<1e-7
        cp=min(1,max(0,float(cd)/6))
        wfree=v[0]+cp*(v[2]-v[0])-cp*cp*3
        out.append(np.r_[n,v[0],wfree,cp,x,y,x[0]-rent-v[0], y[0]-y[1]-v[0],x[0]-y[0]])
    r=np.array(out)
    np.set_printoptions(precision=9)
    print("freq,base,free_W,free_prob_C, W*,cost,A,C,D,ACD,none, Wp,cost,A,C,D,ACD,none,extraProfE,extraProfP,gap")
    print(np.average(r,axis=0,weights=r[:,0]))
    print('state min',r.min(0),'max',r.max(0))
    print('positive',r[r[:,-3]>1e-7,0].sum(),'negative',r[r[:,-3]<-1e-7,0].sum())
    print('min of eff profit total',min(r[:,1]+r[:,-3]))
if __name__=='__main__':comp()
