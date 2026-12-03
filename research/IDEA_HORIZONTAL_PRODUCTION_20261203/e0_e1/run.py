import numpy as np, csv, json, math, itertools as it
from fractions import Fraction as F
from pathlib import Path
from sklearn.datasets import load_digits
P=Path(__file__).resolve().parent

def save(name,rows):
    with (P/name).open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def masks(n): return np.array([[(s>>i)&1 for i in range(n)] for s in range(2**n)],dtype=int)
def label(s,n): return ''.join(chr(65+i) for i in range(n) if s>>i&1) or 'empty'
def shap(U,n):
    U=np.asarray(U); z=np.zeros((n,)+U.shape[1:]);
    for i in range(n):
        for s in range(2**n):
            if not s>>i&1: z[i]+=(U[s|1<<i]-U[s])/(n*math.comb(n-1,s.bit_count()))
    return z
def perm(U,n):
    U=np.asarray(U);z=np.zeros((n,)+U.shape[1:]);
    for order in it.permutations(range(n)):
        s=0
        for i in order:
            t=s|1<<i;z[i]+=U[t]-U[s];s=t
    return z/math.factorial(n)
def top(p,k):return sum(1<<int(i) for i in np.argsort(-p,kind='stable')[:k])
def greedy(scores,n,k):
    s=0
    for _ in range(k):
        opts=[s|1<<i for i in range(n) if not s>>i&1];s=max(opts,key=lambda t:scores[t])
    return s
# E0 Table 1 exact rational via independent permutations
V=[[0,F(1,3),F(1,3),F(2,3),F(1,3),F(2,3),F(2,3),1],[0,F(2,3),F(2,3),F(2,3),F(1,3),1,1,1]]
rows=[];e0=[]
for j,v in enumerate(V):
    q=[sum((F(v[s|1<<i])-F(v[s]))/ (3*math.comb(2,s.bit_count())) for s in range(8) if not s>>i&1) for i in range(3)]
    assert q==[F(1,3)]*3 and np.allclose(perm(np.array(v,float),3),np.array(q,float))
    for s in range(8):rows.append(dict(game=j+1,coalition=label(s,3),utility=str(v[s])))
    candidates=[s for s in range(8) if s.bit_count()==2];opt=max(v[s] for s in candidates)
    e0.append(dict(game=j+1,shapley=[str(x) for x in q],optimal=[label(s,3) for s in candidates if v[s]==opt],top_ab=str(v[3]),random_mean=str(sum(F(v[s]) for s in candidates)/3),opt=str(opt)))
save('e0_table1.csv',rows)
# MTM: fixed n, independent weight samples including negative weights; each function normalized at empty
rng=np.random.default_rng(20261203); n=6; X=masks(n); rows=[];maxerr=0
funcs={'linear':lambda x:x,'logistic':lambda x:1/(1+np.exp(-x)),'softplus':lambda x:np.logaddexp(0,x),'threshold':lambda x:(x>=0).astype(float)}
for name,f in funcs.items():
    for t in range(100):
        w=rng.integers(-5,6,n); b=int(rng.integers(-5,6)); v=f(b+X@w)-f(b+np.zeros(len(X))); p=shap(v,n);r=perm(v,n);maxerr=max(maxerr,float(np.max(abs(p-r))))
        # tolerance tie handling: test ALL score maximizers, not arbitrary floating order
        for k in range(1,n):
            cand=np.where(X.sum(1)==k)[0];sc=X@p;best=cand[np.isclose(sc[cand],sc[cand].max(),atol=1e-10,rtol=0)]; opt=v[cand].max();reg=float(opt-v[best].min());rows.append(dict(function=name,trial=t,k=k,weights=' '.join(map(str,w)),offset=b,optimal=float(opt),score_ties=len(best),worst_topk_regret=reg))
assert max(r['worst_topk_regret'] for r in rows)<1e-10
save('e0_mtm.csv',rows)
# E1 controlled role coverage example: A,B cover 3 roles, C covers one other role
n=3; X=masks(n); U=np.column_stack([np.repeat(((X[:,0]+X[:,1])>0)[:,None],3,axis=1),X[:,2]]).astype(float); G=shap(U,n);assert np.allclose(G,perm(U,n));v=U.mean(1);p=shap(v,n);assert np.allclose(p,G.mean(1)); Z=X@G; rows=[]
for lam in [.1,.5,1,2*math.log(2),2,5,10]:
    obj=-np.exp(-lam*Z).sum(1);cand=np.where(X.sum(1)==2)[0];g=greedy(obj,n,2);best=cand[np.isclose(obj[cand],obj[cand].max(),atol=1e-12,rtol=0)]
    for s in cand:rows.append(dict(lambda_=lam,subset=label(int(s),n),true_utility=v[s],linear_score=Z[s].mean(),nash_score=obj[s],greedy=bool(s==g),proxy_optimal=bool(s in best)))
save('e1_controlled.csv',rows)
# Small independent real-data mechanism test: digits 3 vs 8; fixed-size train/validation; kernel sign classifier.
# No author's benchmark replication. Empty utility 0. All subsets evaluated once; exact shared scores.
D=load_digits();xx=D.data/16; yy=np.where(D.target==3,1,-1); ids=[np.where(D.target==c)[0] for c in (3,8)];n=8;X=masks(n); rng=np.random.default_rng(20261204); rows=[]; checks=[]; idxrows=[]
for seed in range(40):
    tr=[];va=[]
    for ix in ids:
        z=rng.permutation(ix);tr.extend(z[:4]);va.extend(z[4:24])
    tr=np.array(tr)[rng.permutation(8)];va=np.array(va);idxrows.append(dict(trial=seed,train=' '.join(map(str,tr)),validation=' '.join(map(str,va))))
    dist=((xx[tr,None,:]-xx[None,va,:])**2).sum(2);K=np.exp(-dist/4);pred=np.where(X@(K*yy[tr,None])>=0,1,-1);U=(pred==yy[va]).astype(float);U[0]=0
    v=U.mean(1);G=shap(U,n);p=shap(v,n);Z=X@G;err=float(abs(G.mean(1)-p).max());eff=float(abs(G.sum(0)-(U[-1]-U[0])).max());checks.append(dict(trial=seed,linearity_error=err,efficiency_error=eff,negative_component_fraction=float((G<-1e-12).mean())))
    if seed==0: assert np.allclose(G,perm(U,n))
    for k in (2,4,6):
        cand=np.where(X.sum(1)==k)[0];opt=float(v[cand].max());ts=top(p,k);rnd=float(v[cand].mean())
        for lam in (.5,1,2,5,10):
            obj=-np.exp(-lam*Z).sum(1);g=greedy(obj,n,k);best=int(cand[np.argmax(obj[cand])]);rows.append(dict(trial=seed,k=k,lambda_=lam,top_set=label(ts,n),nash_greedy_set=label(g,n),nash_exact_set=label(best,n),random_expected=rnd,top=float(v[ts]),nash_greedy=float(v[g]),nash_exact=float(v[best]),oracle=opt,proxy_greedy=float(obj[g]),proxy_exact=float(obj[best])))
save('e1_digits.csv',rows);save('e1_checks.csv',checks);save('e1_digits_indices.csv',idxrows)
summary=[]
for lam in (.5,1,2,5,10):
 for k in (2,4,6):
    rr=[r for r in rows if r['lambda_']==lam and r['k']==k]; a=np.array([r['nash_greedy']-r['top'] for r in rr]);summary.append(dict(lambda_=lam,k=k,**{key:float(np.mean([r[key] for r in rr])) for key in ('random_expected','top','nash_greedy','nash_exact','oracle')},wins=int((a>1e-10).sum()),ties=int((abs(a)<=1e-10).sum()),losses=int((a< -1e-10).sum()),proxy_optimal_count=sum(abs(r['proxy_exact']-r['proxy_greedy'])<1e-9 for r in rr)))
save('e1_digits_summary.csv',summary)
res=dict(e0_table1=e0,e0_mtm_cases=2000,e0_max_perm_error=maxerr,e1_controlled_phi=shap(np.column_stack([np.repeat(((masks(3)[:,0]+masks(3)[:,1])>0)[:,None],3,axis=1),masks(3)[:,2]]).astype(float),3).tolist(),e1_max_linearity_error=max(r['linearity_error'] for r in checks),e1_max_efficiency_error=max(r['efficiency_error'] for r in checks),e1_digits_summary=summary)
(P/'results.json').write_text(json.dumps(res,indent=2),encoding='utf-8');print(json.dumps(res,indent=2))

# Original NASH Appendix C.1/C.2 exact mechanism examples.
rows=[]
n=3; X=masks(n)
for name,v in [('C1_modular',X@np.array([2.,-1.,3.])),('C1_useful_set',100*((X[:,0]+X[:,1])>0).astype(float)),('C2_zero_vector',np.array([0,2.,1.,1.,0,2.,3.,0]))]:
    # C2 x=1,y=2,z=3, indexed by bit masks; exact zero scores.
    p=shap(v,n); assert np.allclose(p,perm(v,n));z=X@p
    if name=='C1_modular': assert np.allclose(z,v)
    elif name=='C1_useful_set': assert np.allclose(100*(z>0),v)
    else: assert np.allclose(p,0)
    for t in range(8): rows.append(dict(example=name,subset=label(t,n),utility=v[t],sum_shapley=z[t],phi_A=p[0],phi_B=p[1],phi_C=p[2]))
save('e1_original_appendix.csv',rows)