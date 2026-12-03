import numpy as np, csv, itertools
from scipy.optimize import minimize_scalar
from pathlib import Path
P=Path(__file__).parent

def max1(fn):
    z=minimize_scalar(lambda x:-fn(x),bounds=(0,1),method='bounded',options={'xatol':1e-13})
    return max([0.,1.,z.x],key=fn)
def clip(x): return min(1.,max(0.,x))
def buyer(e,r,a,pe,pr):
    def ye(z): return max(a*z,clip(e/pe-1)) if pe>0 else 1.
    def u(z):
        y=ye(z); return 2*e*np.log1p(y)+r*np.log1p(z)-2*pe*(y-a*z)-pr*z
    z=max1(u); return ye(z),z

def calc(e,r,a,b,pe,pr):
    y,z=buyer(e,r,a,pe,pr); x=y-a*z; R=2*pe*x+pr*z; C=b*(2*y+2*x+2*z)
    return dict(pe=pe,pr=pr,xe=x,xr=z,ye=y,R=R,C=C,profit=R-C)
def oracle(e,r,a,b):
    y0=clip(np.sqrt(e/(2*b))-1)
    def f(y,z): return 2*e*y/(1+y)+r*z/(1+z)-b*(4*y+2*(1-a)*z)
    z=max1(lambda z:f(max(y0,a*z),z)); y=max(y0,a*z)
    pe=e/(1+y); pr=r/(1+z)+2*a*pe
    q=calc(e,r,a,b,pe,pr); assert abs(q['profit']-f(y,z))<1e-7,(q,y,z)
    return q

def printed(e,r,a,b):
    pe=e/(1+a*a) if e<=2*(1+a)**2*b else np.sqrt(2*b*e) if e<=8*b else e/2
    pr=np.sqrt(2*(1-a)*b*r)+2*a*pe if r<=8*(1-a)*b else r/2+2*a*pe
    return max([calc(e,r,a,b,pe,pr),calc(e,r,a,b,e,r+2*a*e)],key=lambda q:q['profit'])

def direct(e,c):
    x=clip(np.sqrt(e/c)-1); p=e/(1+x);return x,p,(p-c)*x

rows=[]
for e,r,a in itertools.product([.6,.8,1.2,1.6,3.,4.],[.6,.8,1.2,1.6,3.,4.],[0,.25,.5,.75,1.]):
    b=.2;o=oracle(e,r,a,b);t=printed(e,r,a,b);x,p,d=direct(e,b); _,_,d2=direct(e,2*b)
    rows.append(dict(mu_e=e,mu_r=r,alpha=a,beta=b,**{f'opt_{k}':v for k,v in o.items()},**{f'printed_{k}':v for k,v in t.items()},gap=o['profit']-t['profit'],direct_d=d,direct_d2=d2,original_net=o['profit']/4,positive_extra=o['profit']-2*d,original_IR_direct=int(o['profit']/4>=d-1e-8),original_IR_double=int(o['profit']/4>=d2-1e-8)))
with open(P/'grid.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
print('n',len(rows),'printed gap >1e-6',sum(q['gap']>1e-6 for q in rows),'max gap',max(q['gap'] for q in rows))
print('direct IR fails',sum(not q['original_IR_direct'] for q in rows),'double',sum(not q['original_IR_double'] for q in rows),'surplus nonpositive',sum(q['positive_extra']<=1e-8 for q in rows))
for e,r,a in [(3,4,.5),(.65,4,.5)]:
    b=.2;o=oracle(e,r,a,b);t=printed(e,r,a,b);d=direct(e,b)[2];d2=direct(e,2*b)[2]
    print('example',e,r,a,'oracle',o,'printed',t,'direct',d,'direct2',d2,'gains',o['profit']-2*d,'original net',o['profit']/4)
