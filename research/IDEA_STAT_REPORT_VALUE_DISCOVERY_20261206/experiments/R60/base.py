import itertools as it, json,sys
from fractions import Fraction as F
from pathlib import Path
import sympy as sp
dir=Path(__file__).parent
data=json.loads((Path(sys.argv[1]) if len(sys.argv)>1 else dir.parent/'R54_7B'/'input.json').read_text())
books=list(map(set,it.combinations('a0 a1 a2 a3 a4 e1 e2 e3 o1 o2 o3'.split(),3)))
p,q,b=F(15,2),F(17,3),F(1,4)
def vc(s,h):return F(70,4)-F(70,4+len(set(s)-h))
def coefs(group,h):
    w=[]
    for key in ('','D','A','AD'):
        va=[vc(m[key],h) for m in group]
        assert max(va)<=p
        vb=[vc(m[''.join(sorted(key+'C'))],h) for m in group]
        g=sum(max(F(0),v-q) for v in vb)/(6*len(group))
        assert 0<=g<=1
        base=p*sum(v>=p for v in va)/len(group)
        margin=q*sum(v>=q for v in vb)/len(group)-base
        w.append([g,base,margin])
    return list(zip(*w))
def rows(k,cut):
    groups=[[m for f,_,r,m in data if (f&r).bit_count()==k and (r.bit_count()>=cut)==s] for s in (0,1)]
    return [len(g) for g in groups],[[coefs(g,h) for h in books] for g in groups]
a,t,x=sp.symbols('a t x')
def expr(k,cut):
    nums,rs=rows(k,cut)
    def mat(i,j=None):
        vals=[]
        for s in (0,1):
            blocks=[]
            for n in (0,1):
                if j is None: blocks.append([sum(z[i][l] for z in rs[s])/len(books) for l in range(4)])
                else: blocks.append([[sum(z[i][l]*w[j][d] for z,w in zip(rs[s],rs[n]))/len(books) for d in range(4)] for l in range(4)])
            vals.append(blocks)
        return vals
    wt=sp.Matrix([(1-a)*(1-x),a*(1-x),(1-a)*x,a*x])
    def avg(c):
        return sum((t if s else 1-t)*wt.dot(sp.Matrix(c[s][0])) for s in (0,1)).expand()
    ga=avg(mat(0))
    U=ga.subs(x,0)
    L=1-b*ga.diff(x)
    cross=mat(0,2)
    rr=[[sp.expand(wt.dot(sp.Matrix(o)*wt)) for o in row] for row in cross]
    pr=sp.expand(p-4*a*a+q*x*x/b+avg(mat(1))+sum((t if s else 1-t)*(t if n else 1-t)*rr[s][n] for s,n in it.product((0,1),repeat=2)))
    cov=sp.expand(rr[0][0]+rr[1][1]-rr[0][1]-rr[1][0])
    def sub(f):return sp.cancel(f.subs(x,b*U/L))
    return nums,U,L,sub(pr),sub(cov)
