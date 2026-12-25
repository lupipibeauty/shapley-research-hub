"""Alternative information sets on the same 64 inventories. Exact one-dimensional cash maximization."""
from base import *
import numpy as np
from collections import defaultdict
import csv
def pool(rows,fn):
    d=defaultdict(list)
    for row in rows:d[fn(row)].append(row)
    return list(d.values())
def mean(v):
    return sum(v)/len(v)
def profit(k,pub,pri):
    subset=[(f.bit_count(),r.bit_count(),m) for f,_,r,m in data if (f&r).bit_count()==k]
    total=0
    for g in pool(subset,pub):
        wt=[(1-a)*(1-x),a*(1-x),(1-a)*x,a*x]
        def one(i,part):
            return mat[part[0][0],part[0][1],i] if len(part)==1 else sum((mat[f,r,i] for f,r,_ in part))/len(part)
        cov=sp.zeros(4,4)
        for part in pool(g,pri):
            cov+=sp.Matrix(one(0,part).T@one(2,part))*sp.Rational(len(part),len(g)*len(books))
        probs=sp.Matrix(wt)
        y0=probs.dot(sp.Matrix(one(0,g).mean(axis=0))).expand()
        xeq=sp.cancel(b*y0.subs(x,0)/(1-b*y0.diff(x)))
        pi=p-4*a*a+q*x*x/b+probs.dot(sp.Matrix(one(1,g).mean(axis=0)))+probs.dot(cov*probs)
        total+=sp.Rational(len(g),len(subset))*sp.cancel(pi.subs(x,xeq))
    return sp.cancel(total)
def best(f):
    d=sp.cancel(f.diff(a))
    n,den=d.as_numer_denom()
    assert sp.Poly(den,a).count_roots(0,1)==0
    vals=[0,1]+[(l+r)/2 for (l,r),m in sp.intervals(n,eps=sp.Rational(1,10**25)) if 0<l<=r<1]
    return max((float(f.subs(a,i)),float(4*i)) for i in vals)
none=lambda w:0
fine=lambda w:w[:2]
ell=lambda w:w[1]
fee=lambda w:w[0]
hi=lambda w:w[1]==3
results=[]
for k in range(4):
    mat={}
    mgroup=defaultdict(list)
    for f,_,r,m in data:
        if (f&r).bit_count()==k:mgroup[f.bit_count(),r.bit_count()].append(m)
    for (f,r),group in mgroup.items():
        ar=np.array([coefs(group,h) for h in books],dtype=object)
        for j in range(3):mat[f,r,j]=ar[:,j,:]
    for lab,pub,pri in [('none',none,none),('public_binary',hi,none),('private_binary',none,hi),('public_ell',ell,none),('public_fee',fee,none),('public_both_counts',fine,none),('private_both_counts',none,fine),('public_ell_private_both',ell,fine),('public_binary_private_both',hi,fine)]:
        f=profit(k,pub,pri)
        pi,cash=best(f)
        results.append(dict(k=k,rule=lab,profit=pi,cash=cash))
        print(k,lab,round(pi,10),round(cash,7))
with open(dir/'wider.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(results[0]),lineterminator='\n')
    w.writeheader();w.writerows(results)

"""Alternative information sets on the same 64 inventories. Exact one-dimensional cash maximization."""
from base import *
import numpy as np
from collections import defaultdict
import csv
def pool(rows,fn):
    d=defaultdict(list)
    for row in rows:d[fn(row)].append(row)
    return list(d.values())
def mean(v):
    return sum(v)/len(v)
def profit(k,pub,pri):
    subset=[(f.bit_count(),r.bit_count(),m) for f,_,r,m in data if (f&r).bit_count()==k]
    total=0
    for g in pool(subset,pub):
        wt=[(1-a)*(1-x),a*(1-x),(1-a)*x,a*x]
        def one(i,part):
            return mat[part[0][0],part[0][1],i] if len(part)==1 else sum((mat[f,r,i] for f,r,_ in part))/len(part)
        cov=sp.zeros(4,4)
        for part in pool(g,pri):
            cov+=sp.Matrix(one(0,part).T@one(2,part))*sp.Rational(len(part),len(g)*len(books))
        probs=sp.Matrix(wt)
        y0=probs.dot(sp.Matrix(one(0,g).mean(axis=0))).expand()
        xeq=sp.cancel(b*y0.subs(x,0)/(1-b*y0.diff(x)))
        pi=p-4*a*a+q*x*x/b+probs.dot(sp.Matrix(one(1,g).mean(axis=0)))+probs.dot(cov*probs)
        total+=sp.Rational(len(g),len(subset))*sp.cancel(pi.subs(x,xeq))
    return sp.cancel(total)
def best(f):
    d=sp.cancel(f.diff(a))
    n,den=d.as_numer_denom()
    assert sp.Poly(den,a).count_roots(0,1)==0
    vals=[0,1]+[(l+r)/2 for (l,r),m in sp.intervals(n,eps=sp.Rational(1,10**25)) if 0<l<=r<1]
    return max((float(f.subs(a,i)),float(4*i)) for i in vals)
none=lambda w:0
fine=lambda w:w[:2]
ell=lambda w:w[1]
fee=lambda w:w[0]
hi=lambda w:w[1]==3
results=[]
for k in range(4):
    mat={}
    mgroup=defaultdict(list)
    for f,_,r,m in data:
        if (f&r).bit_count()==k:mgroup[f.bit_count(),r.bit_count()].append(m)
    for (f,r),group in mgroup.items():
        ar=np.array([coefs(group,h) for h in books],dtype=object)
        for j in range(3):mat[f,r,j]=ar[:,j,:]
    for lab,pub,pri in [('none',none,none),('public_binary',hi,none),('private_binary',none,hi),('public_ell',ell,none),('public_fee',fee,none),('public_both_counts',fine,none),('private_selective',none,lambda w:2 if k==0 and w[:2] in [(0,3),(1,0)] else int(w[0]>k)),('private_D_useful',none,lambda w:w[0]>k),('private_both_counts',none,fine),('public_ell_private_both',ell,fine),('public_binary_private_both',hi,fine)]:
        f=profit(k,pub,pri)
        pi,cash=best(f)
        results.append(dict(k=k,rule=lab,profit=pi,cash=cash))
        print(k,lab,round(pi,10),round(cash,7))
with open(dir/'wider.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(results[0]),lineterminator='\n')
    w.writeheader();w.writerows(results)
