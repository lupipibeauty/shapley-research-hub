"""Same-count fractional matching and unrestricted within-count benchmark at fixed prices."""
from itertools import product,combinations
from collections import defaultdict
import os,csv,numpy as np
from scipy.optimize import linprog,minimize
os.chdir(os.path.dirname(os.path.abspath(__file__)))
out=[]
for sizes in [(1,1),(1,2),(1,3),(1,1,1),(1,2,3),(1,3,9),(1,2,3,4)]:
 for prior in ['uniform','skew']:
  cells=defaultdict(list)
  for s in product(range(3),repeat=len(sizes)):
   a=s[0];g=a/(1+a)-.5*(a>0)
   h=.5*(a>0)+.5*sum(w*(n>0) for w,n in zip(sizes[1:],s[1:]))/sum(sizes[1:])
   p=3.**-len(s) if prior=='uniform' else np.prod([(i+1)/6 for i in s])
   cells[sum(w*n for w,n in zip(sizes,s))].append((g,h,p))
  score=lower=upper=0.;edges=0
  for cell in cells.values():
   g,h,p=np.array(cell).T
   pairs=[(i,j,-(g[i]-g[j])*(h[i]-h[j])) for i,j in combinations(range(len(g)),2) if (g[i]-g[j])*(h[i]-h[j])< -1e-12]
   if not pairs:continue
   edges+=len(pairs)
   A=np.zeros((len(pairs),len(p)));d=np.array([a[2] for a in pairs])
   for k,(i,j,_) in enumerate(pairs):A[k,[i,j]]=1.
   lp=linprog(-d,A_ub=A.T,b_ub=p,bounds=(0,None),method='highs')
   assert lp.success and np.max(A.T@lp.x-p)<1e-10
   score+=d@lp.x
   # R55 dual adapted to unequal masses: minimize sum p_i u_i^2/2
   s=np.sqrt(d)
   sol=minimize(lambda x:.5*(p*x)@x,np.zeros(len(p)),jac=lambda x:p*x,constraints={'type':'ineq','fun':lambda x:A@x-s,'jac':lambda x:A},method='SLSQP',options={'ftol':1e-14,'maxiter':500})
   assert sol.success
   u=np.maximum(0,sol.x);u+=max(0,max(s-A@u))/2+1e-13
   upper+=.5*(p*u)@u
   z=A*np.maximum(0,sol.multipliers)[:,None]
   z*=p/np.maximum(p*u,z.sum(0))
   assert max(z.sum(0)-p)<1e-10
   for (i,j,c),row in zip(pairs,z):
    x,y=row[i],row[j]
    if x+y>0: lower+=.5*c*x*y/(x+y)
  assert score/4-1e-8<=lower<=upper+1e-10 and upper<=score/2+1e-8 and upper-lower<1e-8
  out.append(dict(sizes='/'.join(map(str,sizes)),prior=prior,counts=len(cells),opposite_pairs=edges,lower=score/4,feasible=lower,dual=upper,upper=score/2))
with open('matching.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=out[0],lineterminator='\n');w.writeheader();w.writerows(out)
print('matched cells, policy versus dual',len(out),max(v['dual']-v['feasible'] for v in out))
