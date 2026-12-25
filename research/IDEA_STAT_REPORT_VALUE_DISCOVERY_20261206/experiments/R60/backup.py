"""R59 OR production with one additional pure substitute, not the D of the three-table model."""
from base import *
from decimal import Decimal,getcontext
def dec(z):return Decimal(z.numerator)/Decimal(z.denominator)
u=[];vs=[]
for f,_,r,w in data:
    if f&r: continue
    def response(key):return sum(max(0,vc(w[key],h)-q) for h in books)/(6*len(books))
    u.append(response('C'));vs.append(response('AC'))
assert len(set(u))==1 and len(u)==27
def check(m,alpha,prec):
    getcontext().prec=prec
    def solve(v):
        l,h=dec(u[0]),dec(v)
        for _ in range(180):
            y=(l+h)/2
            if dec(u[0])+dec(v-u[0])*(1-(1-dec(alpha))*(1-y/4)**m)>y:l=y
            else:h=y
        return (l+h)/2
    return 100*(sum(map(solve,vs))/len(vs)-solve(sum(vs)/len(vs)))
for alpha in [F(1,4), F(1,2), F(1)]:
    for m in [1,8,32,64]:
        a0=check(m,alpha,60);a1=check(m,alpha,90)
        assert abs(a0-a1)<Decimal('1e-45')
        print(alpha,m,format(a1,'.10g') if abs(a1)>Decimal('1e-40') else '0')
