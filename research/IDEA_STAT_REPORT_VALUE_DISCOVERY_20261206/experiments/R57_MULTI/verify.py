"""Check the conditional K=2 comparison from R56 and R57. Python + numpy + scipy."""
import csv
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
import numpy as np
from scipy.optimize import minimize,brentq

def outcome(j, q, delta, r, t, g, h):
    T=lambda x:x if j==1 else x*(2-x)
    rate=lambda y:min(1.,t+delta*y)
    y=brentq(lambda yy: yy-min(1.,(r+T(rate(yy))*g)/2),0.,1.,xtol=1e-15)
    x=rate(y)
    z=y*T(x)
    profit=z*h+y*(j*(.5-delta*x)-r)-j*t*x
    if x<1 and y<1:
        assert abs(profit-(z*(g+h)+j*y/2-2*y*y-j*x*x))<1e-11
    return np.array([profit,z,y,x,y*y,x*x/2])

def test(j,q,delta,rho):
    states=np.array([[0.,(1-rho)/2],[.5-q,q+.5],[2/3-q,q+rho/2]])
    def full(v):
        return np.array([outcome(j,q,delta,*v,g,h) for g,h in states])
    starts=[[j/4,.04],[.5,.25],[.15,0.]]
    opt=[minimize(lambda v:-full(v)[:,0].mean(),s,method='L-BFGS-B',
                  bounds=[(0.,4/3),(0.,.5)],options={'ftol':1e-14,'gtol':1e-10}) for s in starts]
    best=min(opt,key=lambda sol:sol.fun)
    r,t=best.x
    before=full(best.x)
    pair=outcome(j,q,delta,r,t,*states[1:].mean(axis=0))
    after=(before[0]+2*pair)/3
    old=before.mean(axis=0)
    diff=after-old
    assert old[0]>0 and diff[0]>0 and diff[4]<0
    assert r>=(5/36 if j==1 else .35)-1e-8
    if delta==0:
        assert np.max(abs(diff[1:4]))<1e-12
        assert abs(diff[0]-(t if j==1 else t*(2-t))**2*(1-rho)/144)<1e-12
    else:
        assert all(d<0 for d in diff[1:])
    return dict(j=j,rho=rho,q=q,delta=delta,r=r,t=t,pi_full=old[0],pi_pool=after[0],
        gain=diff[0],joint_full=old[1],joint_pool=after[1],joint_change=diff[1],
        change_C=diff[2],change_A=diff[3],change_C_surplus=diff[4],
        change_A_surplus=diff[5],start_spread=max(v.fun for v in opt)-best.fun)

# Fractions check the analytical inequalities, not an optimality certificate.
assert 1-2*Q(7,20)-Q(21,80)-Q(2,3)*(Q(21,160))**2>0
assert 2*Q(9,4)-(Q(13,7)+Q(3,2)+Q(9,8))==Q(1,56)
assert 2*Q(9,4)-(Q(13,5)+Q(1,2)*(Q(3,2)+Q(9,8)))>0
rows=[test(*args) for args in product((1,2),(.5,7/24,0.),(0.,.25,.5),(0.,.25))]
with Path(__file__).with_name('checks.csv').open('w',encoding='utf8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
print('K=2 conditional checks',len(rows),'maximum spread',max(row['start_spread'] for row in rows))

# Exact side check from delivered values and actual resource costs.
def welfare_test(j,rho,q):
    p=Q(1,2)
    t=Q(1,5)
    T=t if j==1 else 2*t-t*t
    r=Q(11,36)
    def realize(a,b,gm):
        y=(r+T*gm)/2
        z=T*y
        fee=q*(a>0)+p*(rho*(a>0)+(1-rho)*(b>0))
        pi=z*fee+y*(j*p-r)-j*t*t
        # Real values of C, external buyer, and A, less real costs
        welfare=z*(Q(a,a+1)*(1+rho)+Q(b,b+1)*(1-rho))+j*p*y-y*y-j*t*t/2
        return (pi,welfare)
    a1=p-q
    a2=Q(2,3)-q
    avg=(a1+a2)/2
    differences=[]
    for ix in (0,1):
        d=sum(realize(a,b,avg)[ix]-realize(a,b,g)[ix]
              for a,b,g in [(1,1,a1),(2,0,a2)])/2
        differences.append(d)
    assert differences[0]==T*T*(1-rho)/96
    assert differences[1]==T*T*(5-8*rho)/576
    return dict(j=j,rho=rho,q=q,T=T,pair_profit=differences[0],pair_welfare=differences[1])

wrows=[welfare_test(*args) for args in product((1,2),(Q(0),Q(1,2),Q(5,8),Q(3,4),Q(1)),(Q(1,2),Q(7,24)))]
with Path(__file__).with_name('welfare.csv').open('w',encoding='utf8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=wrows[0],lineterminator='\n')
    w.writeheader()
    w.writerows(wrows)
print('Exact conditional pair welfare checks',len(wrows))
