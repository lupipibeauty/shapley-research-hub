from pathlib import Path
import numpy as np, pandas as pd, scipy.sparse as sp
from scipy.optimize import linprog
from itertools import combinations
from math import comb, prod
import json, time, hashlib
P=Path(__file__).resolve().parent; D=P/'input/dm_r2a_r3_r4'
df=pd.read_csv(D/'estate_projection.csv'); df=df[df.price>0].copy(); df['group']=(df.state=='NSW').astype(int)*2+(df.type!='house').astype(int)
old=pd.read_csv(D/'r2a_r4_results.csv'); checks=pd.read_csv(D/'r2a_validation.csv')
N=12; M=1<<N; masks=np.arange(M); bits=((masks[:,None]>>np.arange(N))&1).astype(int); sizes=bits.sum(1)
# Each row of L maps all coalition utilities to one owner's Shapley.
L=np.zeros((N,M)); edges=[]
for i in range(N):
    lo=masks[bits[:,i]==0]; hi=lo+(1<<i); wt=np.array([1/(N*comb(N-1,int(k))) for k in sizes[lo]])
    L[i,lo]=-wt; L[i,hi]=wt; edges.append((lo,hi,wt))
def shap(v):return L@v
def norm(v):return v/v[-1]
def opt(v,feas):return int(feas[np.argmax(v[feas])])
def fit(A,y,nonneg=True,anchored=False):
    # LP: best possible uniform value approximation, normalized by v(N).
    X=sp.csr_matrix(A,dtype=float); ones=sp.csr_matrix(-np.ones((len(y),1))); Z=sp.vstack([sp.hstack([X,ones]),sp.hstack([-X,ones])],format='csr')
    E=sp.csr_matrix(np.r_[A[-1],0][None,:]) if anchored else None
    r=linprog(np.r_[np.zeros(A.shape[1]),1],A_ub=Z,b_ub=np.r_[y,-y],A_eq=E,b_eq=[1.] if anchored else None,bounds=[(0,None) if nonneg else (None,None)]*A.shape[1]+[(0,None)],method='highs')
    assert r.success,r.message
    w=r.x[:-1]; yp=A@w; err=max(abs(yp-y)); assert abs(err-r.fun)<1e-7
    return w,yp,err

def reversals(p,q):
    return sum((p[i]-p[j])*(q[i]-q[j])< -1e-12 for i,j in combinations(range(N),2))
F=[]; Q=[]; H=[]; T=[]; S=[]; W=[]; V=[]; manifests=[]; t0=time.time()
for seed in range(12):
    rng=np.random.default_rng(4200+seed); cal=[];test=[];pool=[]
    for g in range(4):
        ids=rng.permutation(df.loc[df.group==g,'rid'].to_numpy());a=len(ids)//5;cal.extend(ids[:a]);test.extend(ids[a:2*a]);pool.extend(ids[2*a:])
    cal=df.set_index('rid').loc[cal];test=df.set_index('rid').loc[test];pool=df.set_index('rid').loc[pool]; g=pool.group.to_numpy(); x=pool.price.to_numpy()/1e6
    a=cal.groupby('group').size().to_numpy(); cm=cal.groupby('group').price.mean().to_numpy()/1e6; cv=cal.groupby('group').price.var().to_numpy()/1e12; tm=test.groupby('group').price.mean().to_numpy()/1e6
    true_mu=df.groupby('group').price.mean().to_numpy()/1e6; true_var=df.groupby('group').price.var().to_numpy()/1e12
    cover=[];cost=[]
    # Preserve the original RNG draw order, including a price draw after each source.
    for role in range(3):
        for j in range(4):
            ids=np.array([rng.random()<(.78 if gg==j else .30) for gg in g]);cover.append(ids);cost.append(max(1,int(ids.sum()*rng.uniform(.65,1.0))))
    cover=np.array(cover,dtype=int);c=bits@cost; A=np.ones((M,len(pool)),dtype=bool)
    for role in range(3): A&=(bits[:,role*4:role*4+4]@cover[role*4:role*4+4]>0)
    A&=(x>=.000001)&(x<=3.)
    C=A@np.eye(4,dtype=int)[g]; v0=C.sum(1);v1=(C/a).sum(1); vl=(C*cv/a**2).sum(1)/4;v=((1/a-1/(C+a))*cv).sum(1)/4; vt=((1/a-1/(C+a))*true_var).sum(1)/4
    pred=(a*cm+A@(np.eye(4)[g]*x[:,None]))/(C+a); loss=((pred-true_mu)**2).mean(1); testloss=((pred-tm)**2).mean(1)
    # Match archived result for every selected mask, independent of tie rules.
    for row in old[old.seed==seed].itertuples():
        m=int(row.mask); assert v0[m]==row.count and c[m]==row.spend and abs(v[m]-row.variance_gain)<1e-12 and abs(testloss[m]-row.holdout_mse)<1e-12,(seed,row.method,m)
    assert v0[-1]==checks.iloc[seed].full_count and np.allclose(cv,json.loads(checks.iloc[seed].group_variance))
    # Restrict to producible records; duplicate columns are allowed.
    active=A[-1]; A=A[:,active]; gact=g[active]; ac=cover[:,active]; assert np.all(A.sum(1)==v0)
    # Luo 2022 record decomposition + independent closed form for disjoint AND-of-OR role sets.
    gamma=L@A.astype(float); analytic=np.zeros_like(gamma)
    for j in range(A.shape[1]):
        r=[int(ac[k*4:k*4+4,j].sum()) for k in range(3)]; assert min(r)>0
        for k in range(3):
            oth=[r[z] for z in range(3) if z!=k]; p=sum((-1)**len(ss)/(r[k]+sum(ss)) for h in range(3) for ss in combinations(oth,h));analytic[k*4:k*4+4,j]=ac[k*4:k*4+4,j]*p
    assert np.max(abs(gamma-analytic))<1e-12
    base_err=max(np.max(abs(shap(v0)-analytic@np.ones(A.shape[1]))),np.max(abs(shap(vl)-analytic@(cv[gact]/a[gact]**2/4))))
    assert base_err<1e-10
    # Threshold games; independently reconstruct each minimal-synthesis DNF via subset zeta OR.
    phi_th=np.zeros(N); thresh_n=0; min_count=0; max_min=0; witness_refs=0; threshold_refs=0
    for j in range(A.shape[1]):witness_refs+=prod(int(ac[k*4:k*4+4,j].sum()) for k in range(3))
    for gg in range(4):
        cnt=C[:,gg]; prevmax=np.zeros(M,int)
        for i,(lo,hi,_) in enumerate(edges):prevmax[hi]=np.maximum(prevmax[hi],cnt[lo])
        for k in range(1,int(cnt[-1])+1):
            q=cnt>=k; mini=q&(prevmax<k); rec=mini.copy()
            for lo,hi,_ in edges:rec[hi]|=rec[lo]
            assert np.array_equal(rec,q)
            w=cv[gg]/(4*(a[gg]+k-1)*(a[gg]+k));phi_th+=w*shap(rec.astype(float)); z=int(mini.sum());min_count+=z;max_min=max(max_min,z);thresh_n+=1;threshold_refs+=int(sizes[mini].sum()); T.append(dict(seed=seed,group=gg,k=k,minimal_syntheses=z,source_refs=int(sizes[mini].sum())))
    ph=shap(v); assert np.max(abs(phi_th-ph))<1e-12
    # Fit the strongest fixed-weight representations using ALL coalitions (in-sample, privileged).
    y=norm(v); normlin=norm(vl); group_w,group_fit,group_err=fit(C,y,anchored=True)
    w,yp,err=fit(A,y,anchored=False); wa,ya,ea=fit(A,y,anchored=True); _,ys,es=fit(A,y,nonneg=False,anchored=False)
    # Shapley matching is a weaker criterion than reconstructing the entire game.
    z=linprog(np.zeros(A.shape[1]),A_eq=gamma,b_eq=shap(y),bounds=(0,None),method='highs')
    zerr=float(np.max(abs(gamma@z.x-shap(y)))) if z.success else None
    for j,rid in enumerate(pool.index[active]):W.append(dict(seed=seed,rid=int(rid),group=int(gact[j]),unanchored_weight=w[j],anchored_weight=wa[j]))
    vals={'count':norm(v0),'linear':normlin,'fit_group_anchored':group_fit,'fit_record':yp,'fit_record_anchored':ya,'fit_signed':ys,'stat_oracle':y,'known_variance':norm(vt)}
    if z.success:vals['phi_matched']=A@z.x
    for method,u in vals.items():
        pp=shap(u); p=norm(np.r_[0.,np.cumsum(pp)])[1:] if False else pp/u[-1]; ref=shap(y)
        assert abs(p.sum()-1)<1e-8
        H.append(dict(seed=seed,method=method,max_game_error=float(max(abs(u-y))),payout_L1_1000=float(sum(abs(p-ref))*1000),max_owner_diff_1000=float(max(abs(p-ref))*1000),strict_rank_reversals=reversals(p,ref),top_owner_match=int(np.argmax(p)==np.argmax(ref))))
        for i in range(N):S.append(dict(seed=seed,method=method,owner=i,share=p[i],payout_1000=1000*p[i],target_share=ref[i]))
        for frac in [.25,.4,.55]:
            B=int(sum(cost)*frac);f=masks[c<=B];m=opt(u,f); o=opt(y,f); ties=f[np.isclose(u[f],u[m],atol=1e-10,rtol=1e-10)]
            Q.append(dict(seed=seed,budget_fraction=frac,budget=B,method=method,mask=m,stat_ratio=y[m]/y[o],worst_tie_ratio=min(y[ties])/y[o],best_tie_ratio=max(y[ties])/y[o],finite_truth_mse=loss[m],holdout_mse=testloss[m],baseline_finite_mse=loss[0],baseline_holdout_mse=testloss[0]))
    for scale in [.5,1,2,4,8]:
        aa=np.maximum(1,np.rint(a*scale)); vv=((1/aa-1/(C+aa))*cv).sum(1)/4;ll=(C*cv/aa**2).sum(1)/4
        for frac in [.25,.4,.55]:
            f=masks[c<=int(sum(cost)*frac)]; m=opt(ll,f);o=opt(vv,f);eta=float(np.max(C[f]/aa));ratio=vv[m]/vv[o];assert ratio>=1/(1+eta)-1e-10
            V.append(dict(seed=seed,prior_scale=scale,budget_fraction=frac,eta=eta,bound=1/(1+eta),ratio=ratio,max_abs_error_over_full=float(max(abs(ll-vv))/vv[-1])))
    F.append(dict(seed=seed,producible_records=A.shape[1],rank=np.linalg.matrix_rank(A.astype(float)),luo2022_error=base_err,threshold_error=float(max(abs(phi_th-ph))),threshold_games=thresh_n,record_minimal_syntheses=witness_refs,threshold_minimal_syntheses=min_count,max_threshold_syntheses=max_min,threshold_source_refs=threshold_refs,record_source_refs=3*witness_refs,fit_group_anchored=group_err,fit_record=err,fit_record_anchored=ea,fit_signed=es,phi_exact_feasible=bool(z.success),phi_match_error=zerr))
    manifests.append(dict(seed=seed,calibration_ids=cal.index.tolist(),holdout_ids=test.index.tolist(),pool_ids=pool.index.tolist(),costs=cost,source_ids=[pool.index[s.astype(bool)].tolist() for s in cover]));print('seed',seed,'fit',round(err,5),'anchored',round(ea,5),'phi match',z.success,'elapsed',round(time.time()-t0,1),flush=True)
for name,rows in [('coverage',F),('procurement',Q),('shapley_metrics',H),('thresholds',T),('shares',S),('weights',W),('prior_sensitivity',V)]:pd.DataFrame(rows).to_csv(P/(name+'.csv'),index=False)
(P/'markets.json').write_text(json.dumps(manifests,indent=2))
print(pd.DataFrame(F).mean(numeric_only=True).to_string()); print(pd.DataFrame(H).groupby('method').mean(numeric_only=True).to_string());print(pd.DataFrame(Q).groupby('method').agg(ratio=('stat_ratio','mean'),worst=('stat_ratio','min'),finite=('finite_truth_mse','mean'),holdout=('holdout_mse','mean')).to_string()); print(pd.DataFrame(V).groupby('prior_scale').agg(ratio=('ratio','mean'),worst=('ratio','min'),bound=('bound','mean')).to_string()); print('done',time.time()-t0)
