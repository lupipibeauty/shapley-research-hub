"""R65-3D. python verify.py (Python 3.10+, SciPy >=1.11). Independent
continuous price LP and two-source offer matching. Ties favor the designated
choice. Closed price regions give an upper bound at purchase ties.
"""
from itertools import product
from functools import lru_cache
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog, milp, Bounds, LinearConstraint
from model import solve, curve

def states(k):
    return [(v,c,prior,m*pr) for v,m in [(12,.4),(8,.6)] for c in [1,2]
            for prior,pr in ([(0,.25),(1,.25)] if k=='F' else [(.5,.5)])]

@lru_cache(None)
def contracts(k):
    # variables p (full price), r (cash), b0 and b1 (basic prices)
    types=states(k)
    mass=np.array([x[3] for x in types])
    result={}
    for p0,b0,b1 in product([(0,8),(8,12),(12,None)],[(0,1),(1,None)],[(0,1),(1,2),(2,None)]):
        bounds=[p0,(0,None),b0,b1]
        matrix=[]; const=[]; ok=[]; fail=[]
        for v,c,q,_ in types:
            buy=p0[0]<v
            x=(1-q)*(b0[0]<1)
            y=q*(b1[0]<(1+(v==12)))
            matrix.append([-int(buy),1,x,y])
            const.append(v*buy-c-x-y*(1+(v==12)))
            ok.append([int(buy),-1,0,0])
            fail.append([0,0,x,y])
        for mask in product((0,1),repeat=len(types)):
            a=np.array(mask)
            objective=mass@np.where(a[:,None],ok,fail)
            sign=1-2*a
            res=linprog(-objective,A_ub=sign[:,None]*np.array(matrix),
                        b_ub=-sign*np.array(const),bounds=bounds,method='highs')
            if res.success:
                result[mask]=max(result.get(mask,-1e6),-res.fun)
            else:
                assert res.status==2
    # Compare EVERY feasible accepted subset with the sorted revenue bound.
    for mask,val in result.items():
        x=np.dot(mask,mass)
        bound=1+sum(float(g)*max(0,min(x,float(b))-float(a))
                    for a,b,g,_ in curve(Q(1,2),k))
        assert val<=bound+1e-7,(k,mask,val,bound)
        scores=([9.5,7.5,8/3,8/3] if k=='N' else [10,8.5,8.5,6,3,3,8/3,8/3])
        actual=1+np.dot(mask,mass*scores)
        assert val<=actual+1e-7,(k,mask,val,actual)
    return result

def optimize(k,T):
    w=[[x[3] for x in states(t)] for t in k]
    n,m=map(len,w)
    matrix=[]; gain=[]; rates=[]
    for i,t in enumerate(k):
        for j,prob in enumerate(w[1-i]):
            for mask,val in contracts(t).items():
                a=np.zeros((n,m))
                if i==0: a[:,j]=mask
                else: a[j,:]=-np.array(mask)
                e=np.zeros(n+m); e[j+(m if i else 0)]=1
                matrix.append(np.r_[a.ravel(),e])
                gain.append(prob*val)
                rates.append(0 if i else prob*np.dot(w[i],mask))
    target=np.r_[np.zeros(n*m),np.ones(m+n)]
    res=milp(-np.array(gain)+float(T)*np.array(rates),integrality=1,
             bounds=Bounds(0,1),constraints=LinearConstraint(np.array(matrix).T,target,target),
             options={'mip_rel_gap':0})
    assert res.success
    return -res.fun

if __name__=='__main__':
    count=0
    for k in ['NN','NF','FF']:
        for T in [Q(11,2),7,Q(29,3),Q(49,5),10,Q(101,10),Q(21,2),Q(39,2)]:
            expect=solve([Q(1,2)]*2,k,T)[0]
            val=optimize(k,T)
            assert abs(val-float(expect))<1e-7,(k,T,val,expect)
            count+=1
    print('Feasible offer masks N/F:',len(contracts('N')),len(contracts('F')))
    print('Two-firm MILP checks passed:',count)

