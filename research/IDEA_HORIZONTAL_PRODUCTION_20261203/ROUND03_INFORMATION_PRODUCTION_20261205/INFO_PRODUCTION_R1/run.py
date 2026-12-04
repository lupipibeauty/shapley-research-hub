"""Ai et al. arXiv:2412.18140 Example 4; exact Gaussian posterior and owner-level Shapley.
All observations have independent unit noise conditional on beta. A's compression is mean of its two responses, noise variance 1/2.
The target is x=(1,1), not the complete parameter beta. Values in nats.
"""
import csv, itertools, math
from pathlib import Path
import sympy as sp
P=Path(__file__).parent
Q=sp.Rational
x=sp.Matrix([1,1]); ys=sp.Matrix(sp.symbols('y1:5'))
raw=[[(sp.Matrix([1,3]),Q(1),ys[0]),(sp.Matrix([3,1]),Q(1),ys[1])],[(sp.Matrix([3,1]),Q(1),ys[2])],[(sp.Matrix([-1,3]),Q(1),ys[3])]]
summary=[[(sp.Matrix([2,2]),Q(1,2),(ys[0]+ys[1])/2)],raw[1],raw[2]]
def posterior(data,s):
    K=sp.eye(2); b=sp.zeros(2,1)
    for i in range(3):
        if s>>i&1:
            for a,r,y in data[i]: K+=a*a.T/r; b+=a*y/r
    C=K.inv(); m=sp.simplify((x.T*C*b)[0]); var=sp.factor((x.T*C*x)[0]); return var,m
v={}; rows=[]
for s in range(8):
    r=posterior(raw,s); p=posterior(summary,s)
    assert p[0]>=r[0]
    eq=sp.simplify(r[1]-p[1])==0 and r[0]==p[0]
    if s in (0,1,2,4,6,7): assert eq
    v[s]=[math.log(float(2/r[0]))/2,math.log(float(2/p[0]))/2]
    rows.append(dict(coalition=''.join('ABC'[i] for i in range(3) if s>>i&1) or 'empty',mask=s,raw_var=str(r[0]),summary_var=str(p[0]),raw_mean=str(r[1]),summary_mean=str(p[1]),same_target_posterior=int(eq),raw_value=v[s][0],summary_value=v[s][1],loss=v[s][0]-v[s][1]))
assert posterior(raw,1)[0]==Q(2,17) # original Example 4
assert posterior(summary,1)[0]==Q(2,17)
assert posterior(raw,7)==posterior(summary,7)
# Independently verify conditional covariance from raw observation distribution, including aggregation.
X=sp.Matrix([[1,3],[3,1],[3,1],[-1,3]]); V=X*X.T+sp.eye(4); cov=x.T*X.T
for s in range(8):
    for m,data in enumerate((raw,summary)):
        R=[]
        if s&1:R.extend([[1,0,0,0],[0,1,0,0]] if m==0 else [[Q(1,2),Q(1,2),0,0]])
        if s&2:R.append([0,0,1,0])
        if s&4:R.append([0,0,0,1])
        if R:
            R=sp.Matrix(R); coef=cov*R.T*(R*V*R.T).inv(); var=sp.factor(2-(coef*R*cov.T)[0]); mean=sp.expand((coef*R*ys)[0]);assert (var,mean)==(posterior(data,s)[0],sp.expand(posterior(data,s)[1]))
        else:assert posterior(data,s)==(2,0)
phi=[]
for k in range(2):
    per=[0.0]*3
    for order in itertools.permutations(range(3)):
        s=0
        for i in order:per[i]+=(v[s|1<<i][k]-v[s][k])/6;s|=1<<i
    sub=[sum((v[s|1<<i][k]-v[s][k])/(3*math.comb(2,s.bit_count())) for s in range(8) if not s>>i&1) for i in range(3)]
    assert max(abs(a-b) for a,b in zip(per,sub))<1e-12
    assert abs(sum(per)-v[7][k])<1e-12
    phi.append(per)
dab=v[3][0]-v[3][1]; dac=v[5][0]-v[5][1]
loss=[(dab+dac)/6,(dab-2*dac)/6,(dac-2*dab)/6]
assert max(abs(a-b-c) for a,b,c in zip(phi[0],phi[1],loss))<1e-12
assert dab>2*dac>0
pay=[dict(owner=i,raw_phi=a,summary_phi=b,raw_pay=1000*a/v[7][0],summary_pay=1000*b/v[7][1],delta=1000*(b-a)/v[7][0]) for i,a,b in zip('ABC',*phi)]
for filename,rs in [('coalitions.csv',rows),('allocations.csv',pay)]:
    with (P/filename).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rs[0]);w.writeheader();w.writerows(rs)
print('Example 4 replicated: target posterior variance 2/17; exact mean and variance agree for every y1,y2.')
print('All 8 coalitions x 2 methods independently verified via likelihood precision and joint Gaussian conditioning; 6 permutations vs subset Shapley PASS.')
print('Grand target posterior:',posterior(raw,7));print('AB loss',dab,'AC loss',dac);print('Grand value',v[7][0]);print('allocations',pay)
