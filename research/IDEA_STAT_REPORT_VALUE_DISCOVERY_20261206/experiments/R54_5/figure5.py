"""SR086. Rebuild Eq1 and check it by independent one-dimensional optimization."""
import csv
from scipy.optimize import minimize_scalar
from math import isclose
b,g,Q,P,w=.8,.22,.38,.26,.22
Y=b*g/(1-b)
cap=1/(1+Y)
def calc(a):
    l=a/(1-b*a)
    u=1+b*g*l
    h=Y*(1-(1-b)*l)
    q=(g+u-1)/u
    assert abs(u+h-1-Y)<1e-12
    def revenue(n):
        m=2-h*n
        x=P+(q-Q)*((1+u*n) if q<Q else (2-(u+h)*n))
        y=P+(1-Q)*m if q<Q else x+(1-q)*m
        return n*(u*x+h*y-(u+h)*w)
    # quadratic over feasible Eq1 mass. Compare vertex, endpoints and bounded search.
    z=revenue(cap);k=2*z-4*revenue(cap/2)
    assert z-k>0 and k<0
    opt=minimize_scalar(lambda n:-revenue(n),bounds=(0,cap),method='bounded',options={'xatol':1e-13})
    assert abs(-opt.fun-z)<1e-7
    H=h*cap; U=1-H
    x=P+(q-Q)*((2-H) if q<Q else 1)
    y=x+(1-q)*(2-H)
    # Extend (64),(65) to each alpha as a choice among equal-revenue transfers
    fu=max(0,x-w);fh=(z-U*fu)/H
    assert x-fu>=0 and y-fh>=w-1e-10
    assert abs((y-fh-w)*H+(x-fu-w)*U)<1e-10
    assert abs(H-b*(H+(1-a)*((u-1)*cap+g*cap)))<1e-10
    assert abs(z-(U*x+H*y-w))<1e-10
    return [a,q,cap,U,H,x,y,fu,fh,z]
if __name__=='__main__':
    star=(Q-g)/(b*Q*(1-g))
    res=minimize_scalar(lambda a:-calc(a)[-1],bounds=(0,.8),method='bounded',options={'xatol':1e-13})
    assert abs(res.x-star)<1e-7
    base=calc(0)[-1]
    with open('figure5.csv','w') as f:
        out=csv.writer(f);out.writerow('alpha qU entrants U H priceU priceH feeU feeH net ratio'.split())
        for a in sorted([i/1000 for i in range(801)]+[star]):
            row=calc(a);out.writerow(row+[row[-1]/base])
    print('alpha optimizer',res.x,'analytic',star,'baseline',calc(0),'opt',calc(star),'ratio',-res.fun/base)
