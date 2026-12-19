from study import *
from fractions import Fraction
from hashlib import sha256
def data(f):return csv.DictReader(open(f+'.csv'))
def check():
    cnt=Counter()
    stats={}
    pr=list(data('profiles'))
    # independent price identity, all named target subsets, not just optima
    for t,task in enumerate(T):
        stats[task]=cnt=Counter()
        for row in pr:
            n,tau=(tuple(map(int,row[f].split())) for f in ('n','unknown'))
            w=int(row['count'])
            y,z=solve(n,tau,t)
            v=[C(t,a) for a in tau]
            assert z[0]<=max(j[0] for j in y['cashind'][:4])+EPS
            for m in range(8):
                a,b,c=(20/3 if m&2 else 20/7),65/3-30/(2+n[m]),v[m]
                # B is willing to pay more than A and C. For a given target, p=B leaves no exit surplus.
                assert b>max(a,c)
                if m&2:
                    assert b>2*a
                    assert abs(y['mixind'][m][0]-(b+c-3+(a-2 if m&1 else 0)))<EPS
                for family in ('cash','mix'):
                    ind,gate,allv=(y[family+k][m] for k in ('ind','gate','all'))
                    assert ind[0]<=gate[0]+EPS and gate[0]<=allv[0]+EPS
                    assert ind[3]<=y['social'][m][0]+EPS and allv[3]<=y['social'][m][0]+EPS
                    if family=='mix':assert abs(ind[0]-allv[0])<EPS
                    if not m&2: continue
                    for p in (ind[1],allv[1],a,b,c,v[0],v[m-2],max(0,c-3)):
                        def net(x):
                            q=min(p,c) if family=='mix' else p
                            return q*(c>=q)-max(0,3+max(0,x-p)-max(0,c-q))
                        gain=net(v[0])-net(v[m-2])
                        assert abs(gain-max(0,v[m-2]-max(p,v[0],c-3)))<EPS
                    if family=='cash' and allv[0]-gate[0]>EPS:cnt['coarse_fixed_target']+=w
            for family in ('cash','mix'):
                for h in (0,1):
                    best=opt(y[family+'all'],h)[0]
                    if h and abs(best-opt(y[family+'all'],0)[0])<EPS:continue
                    # Can a minimal full-profit target be supported by sequential unanimity or by keeping all partial offers?
                    ok=False
                    for m in range(h*4,h*4+4):
                        if abs(y[family+'all'][m][0]-best)>EPS:continue
                        irr=all(n[m-i]<n[m] for i in (1,2,4) if i&m)
                        if irr:ok=True
                    assert ok
        print(task,dict(cnt))
    for f in ['profiles','optima','autonomous','summary','examples']:
        print(f,sha256(open(f+'.csv','rb').read()).hexdigest())
if __name__=='__main__':check()
