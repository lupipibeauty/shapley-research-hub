"""Run python verify.py in R60, or supply path to R54_7B/input.json."""
from base import *
import csv
R=sp.Rational
def root(f,var=a):
    num,den=sp.cancel(f).as_numer_denom()
    assert sp.Poly(den,var).count_roots(0,1)==0
    assert sp.Poly(num,var).count_roots(0,1)==1
    intervals=sp.intervals(num,eps=R(1,10**32))
    return next((l+r)/2 for (l,r),n in intervals if 0<l<=r<1)
def sign1(f,var=t):
    n,d=sp.cancel(f).as_numer_denom()
    assert sp.Poly(d,var).count_roots(0,1)==0
    assert sp.Poly(n,var).count_roots(0,1)==0 and f.subs(var,0)>0
def positive_on(poly,left,right,depth=0):
    # Transform [left,right] x [0,1] to nonnegative orthant. All coefficients positive.
    f=sp.Poly(poly,a,t)
    i,j=f.degree_list()
    terms=[[(left+right*a)**k*(1+a)**(i-k) for k in range(i+1)],
           [t**k*(1+t)**(j-k) for k in range(j+1)]]
    g=sp.Poly(sum(c*terms[0][h]*terms[1][k] for (h,k),c in f.terms()),a,t)
    if min(g.coeffs())>0 and all(g.coeff_monomial(a**h*t**k)>0 for h in (0,i) for k in (0,j)):return
    assert depth<12,(left,right)
    mid=(left+right)/2
    positive_on(poly,left,mid,depth+1)
    positive_on(poly,mid,right,depth+1)
def cert(f,l=0,r=1):
    n,d=sp.cancel(f).as_numer_denom()
    if d.subs({a:l,t:0})<0:n,d=-n,-d
    positive_on(d,R(l),R(r))
    positive_on(n,R(l),R(r))
def emit(name,rows):
    with open(dir/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def solve(f):
    z=root(f.diff(a))
    assert f.diff(a).subs(a,0)>0 and f.diff(a).subs(a,1)<0
    return z,float(f.subs(a,z))
assert len(data)==64 and len(books)==165
for f,_,r,w in data:
    for key,rec in w.items():
        own=set('a0 a1 a2 a3 a4'.split())
        assert len(set(rec)-own)==(3 if 'C' in key else 1)
        assert F(65,3)-F(30,2+len(rec))>p
    assert [len(w[k]) for k in ('C','CD','AC','ACD')]==[4+(f&r).bit_count(),4+f.bit_count(),5+r.bit_count(),8]
out=[];opts=[]
for k in (2,1,0):
    nums,U,L,P,C=expr(k,3)
    m=R(nums[1],sum(nums))
    y=U/L
    W=sp.cancel(P+t*(1-t)*C)
    Fpub=sp.cancel(P.subs(t,0)*(1-m)+P.subs(t,1)*m)
    N=P.subs(t,m);V=W.subs(t,m)
    det=sp.expand(U.diff(t)*L-U*L.diff(t))
    assert det.diff(t)==0 and sp.degree(det,a)==1 and det.subs(a,0)>0
    ac=sp.solve(det,a)[0]
    assert 0<ac<1
    cert(L);cert(-L.diff(t))
    print('k',k,'counts',nums,'a*',ac,float(ac),'r*',float(ac*4))
    for opt,f in [('full',Fpub),('none',N),('private',V)]:
        z,val=solve(f)
        opts.append(dict(k=k,policy=opt,d_prob=float(z),cash=float(4*z),profit=val))
        print(opts[-1])
    if k in (1,2):
        assert C==0
        cert(sp.cancel(P.diff(t,2)/det))
        assert Fpub.subs(a,solve(Fpub)[0])>N.subs(a,solve(N)[0])+R(1,10000)
    if k==0:
        # Global bound: near the optimizer P is concave and dominates W.
        # Elsewhere both payoffs lie below a common affine majorant.
        lo,hi=R(12,100),R(16,100)
        cert(-P.diff(t,2),lo,hi);cert(-C,lo,hi)
        z,_=solve(N)
        assert lo<z<hi
        for j,l,r in [(lo,0,lo),(hi,hi,1)]:
            upper=N.subs(a,R(14,100))-R(1,1000)+P.diff(t).subs(t,m)*(t-m)
            assert upper.subs(t,m)<N.subs(a,z)-R(1,2000)
            for f in (P,W):cert(upper-f,l,r)
        # Three fixed rewards; allow any public signal then a private refinement to C.
        s=R(1,10)
        sign1(P.diff(t,2).subs(a,s));sign1(-C.subs(a,s))
        s=R(1,2)
        sign1(-W.diff(t,2).subs(a,s));sign1(C.subs(a,s))
        s=R(10743,100000)
        f=sp.cancel(P.subs(a,s));sign1(-C.subs(a,s))
        w=root(sp.cancel((f.diff(t)*(1-t)+f-f.subs(t,1))/(1-t)**2),t)
        assert 0<w<m
        cur=f.diff(t,2)
        assert cur.subs(t,0)<0 and cur.subs(t,1)>0 and w<root(cur,t)
        wt=(m-w)/(1-w)
        best=(1-wt)*f.subs(t,w)+wt*f.subs(t,1)
        assert best>max(g.subs(a,s) for g in (Fpub,V,N))
        print('partial',float(w),float(wt),float(wt/m),float(best),'gains over none/full',float(best-N.subs(a,s)),float(best-Fpub.subs(a,s)))
    for z in [R(1,10),R(10743,100000),R(11,100),R(1,4),R(1,2)]:
        y0=y.subs({t:m,a:z})
        yf=(y.subs(t,0)*(1-m)+y.subs(t,1)*m).subs(a,z)
        out.append(dict(k=k,d_prob=float(z),cash=float(4*z),y_none=float(y0),y_public=float(yf),
                        change_pp=float(100*(yf-y0)),profit_none=float(N.subs(a,z)),profit_public=float(Fpub.subs(a,z)),
                        profit_private=float(V.subs(a,z)),profit_partial_opt_at_0_10743=float(best) if k==0 and z==R(10743,100000) else ''))
emit('policies.csv',out)
emit('cash.csv',opts)
print('all certificates passed')
