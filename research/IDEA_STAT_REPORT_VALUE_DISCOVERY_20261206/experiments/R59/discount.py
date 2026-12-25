"""R59. Run after verify.py using python discount.py [../R54_7B/input.json]. Requires sympy."""
import verify as v
import sympy as sp
from fractions import Fraction as F
import csv
z=sp.Symbol('z')
p,q=map(sp.Rational,(v.p,v.q))
assert v.price==v.q and v.beta==F(1,4)
U,V,R,W,k0,k1=map(sp.Rational,(v.U,v.V,v.R,v.W,v.k0,v.k1))
u=U+(R-U)*z
t=V+(W-V)*z
y=sp.cancel(u/(1-(t-u)/4))
x=y/4
delta=sp.cancel(4*z-y*(k0+x*(k1-k0)))
keys=['C','AC','CD','ACD']
w=[(1-x)*(1-z),x*(1-z),(1-x)*z,x*z]
# C's expected sales receipt conditional on ledger j, averaged over inventory,
# weighted by its probability of supplying. Compute coefficients exactly.
count=[v.demand_counts(k,v.q) for k in keys]
N=len(v.raw)
J=len(v.books)
revC=0
for h in range(4):
    revC+=w[h]*p*sum(n0 for n0,n1 in count[h])/(N*J)
    for i in range(4):
        coeff=sum(v.tables[keys[i]][j]*(v.q*n1-v.p*n0) for j,(n0,n1) in enumerate(count[h]))/(N*J)
        revC+=w[h]*w[i]*sp.Rational(coeff)
rev=sp.cancel(p-z*delta+x*y*q+revC)
# Exact sign certificates: terms all positive after z=t/(1+t) gives >0 on [0,1].
def positive(expr):
    f,g=sp.fraction(sp.cancel(expr))
    if g.subs(z,0)<0: f,g=-f,-g
    for poly in (f,g):
        a=sp.Poly(poly,z)
        b=sp.Poly(sum(c*z**i*(1+z)**(a.degree()-i) for (i,),c in a.terms()),z)
        assert b.nth(0)>0 and b.nth(a.degree())>0 and min(b.all_coeffs())>=0
def root(expr):
    f,g=sp.fraction(sp.cancel(expr))
    assert sp.Poly(g,z).count_roots(0,1)==0
    assert sp.Poly(f,z).count_roots(0,1)==1
    return next((a+b)/2 for (a,b),n in sp.intervals(f,eps=sp.Rational(1,10**28)) if 0<a<=b<1)
positive(delta.diff(z))
positive(y.diff(z))
assert delta.subs(z,0)<0 and delta.subs(z,1)>p-q
der=rev.diff(z)
assert der.subs(z,0)>0 and der.subs(z,1)<0
z0=root(delta)
zmax=root(delta-(p-q))
zstar=root(der)
zbreak=root(sp.cancel((rev-rev.subs(z,0))/z))
assert 0<z0<zstar<zbreak<zmax<1
rows=[]
for tag,pt in [('AC',0),('ACD_no_D_discount',z0),('ACD_best_D_discount',zstar),('ACD_break_even_vs_AC',zbreak),('ACD_common_discount',zmax)]:
    val=lambda expr:float(expr.subs(z,pt))
    rows.append(dict(case=tag,D_discount=(0.0 if pt==z0 else val(delta)) if pt else None,D=float(pt),A=val(x),C=val(y),
                     sales_total=val(rev),sales_A=val(x*y*q),sales_C=val(revC),sales_B_or_D=val(p-z*delta)))
    print(rows[-1])
for j,tag in [(0,'AC'),(-1,'ACD')]:
    old=next(r for r in v.three if r['dual']==tag and r['q']==str(v.q))
    assert abs(rows[j]['sales_total']-old['sales_total'])<1e-13
v.write('discount.csv',rows)

