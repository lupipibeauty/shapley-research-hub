from pathlib import Path
import itertools as it, json, math, sqlite3, zipfile
import numpy as np, pandas as pd
from scipy.optimize import linprog
P=Path(__file__).resolve().parent

def setup(n):
    M=1<<n; masks=np.arange(M); L=np.zeros((n,M)); B=((masks[:,None]>>np.arange(n))&1).astype(int)
    for i in range(n):
        lo=masks[B[:,i]==0]; w=np.array([1/(n*math.comb(n-1,int(x))) for x in B[lo].sum(1)])
        L[i,lo]=-w;L[i,lo+(1<<i)]=w
    return masks,B,L

def games(n,paths):
    masks,B,L=setup(n); A=np.column_stack([np.logical_or.reduce([(masks&w)==w for w in ws]) for ws in paths]).astype(float)
    return A,L

def fit(G,p):
    # best L1 distance to the convex hull; probability shares, no signed weights
    n,m=G.shape; eye=np.eye(n); z=np.zeros(n)
    r=linprog(np.r_[np.zeros(m),np.ones(n)], A_ub=np.block([[G,-eye],[-G,-eye]]),b_ub=np.r_[p,-p],A_eq=np.r_[np.ones(m),z][None,:],b_eq=[1.],bounds=(0,None),method='highs')
    assert r.success,r.message
    q=G@r.x[:m]; assert abs(q.sum()-1)<1e-8 and abs(sum(abs(q-p))-r.fun)<1e-7
    return float(sum(abs(q-p))),q

def calc(n,paths,counts,a,groups=None,prior=None,var=None):
    A,L=games(n,paths); C=A@counts
    v=(1/a-1/(a+C)) if groups is None else ((1/prior-1/(prior+A@groups))*var).sum(1)
    v=v/v[-1]; G=L@A; p=L@v; pc=G@counts/counts.sum(); err,q=fit(G,p)
    assert np.all(G>=-1e-10) and np.allclose(G.sum(0),1) and abs(p.sum()-1)<1e-9
    return p,pc,err,q,G,v

def hall(p,edges,left,right):
    # max excess of required left mass over adjacent right mass
    return max((sum(p[i] for i in left if b>>i&1)-sum(p[j] for j in right if any(b>>i&1 and (i,j) in edges for i in left)),b) for b in range(1<<len(left)))

rows=[];cert=[]; share=[]; scales=[.05,.2,1,5]
# Equal full output = 2520 integer records, equal count per allowed edge; no isolated players.
for mask in range(1,512):
    edges=[(i,3+j) for i in range(3) for j in range(3) if mask>>(3*i+j)&1]
    if len(set(it.chain.from_iterable(edges)))<6:continue
    paths=[[(1<<i)|(1<<j)] for i,j in edges]; counts=np.full(len(edges),2520//len(edges),float)
    for a in scales:
        p,pc,err,q,G,v=calc(6,paths,counts,2520*a)
        h,b=hall(p,edges,range(3),range(3,6));imb=float(p[:3].sum()-.5)
        assert (err<1e-8)==(abs(imb)<1e-8 and h<1e-8)
        assert err+1e-8>=2*abs(imb)
        rows.append(dict(graph=mask,edges=len(edges),prior_ratio=a,left_share=p[:3].sum(),l1=err,hall_excess=h,hall_subset=b,role_balanced=int(abs(imb)<1e-8),feasible=int(err<1e-8),extra_hall_gap=err-2*abs(imb)))
        if abs(imb)<1e-8 and err>1e-8:cert.append(dict(graph=mask,edges=edges,prior_ratio=a,p=p.tolist(),fit=q.tolist(),hall=h,subset=b))
        for i in range(6):share.append(dict(family='graph',instance=mask,prior_ratio=a,owner=i,stat=p[i],count=pc[i],fit=q[i]))
pd.DataFrame(rows).to_csv(P/'graph_results.csv',index=False)
# Two potential hubs + three leaves; one unique product block per leaf, each can use H0, H1, or either. Full output 60.
alt=[]
for k,opts in enumerate(it.product([1,2,3],repeat=3)):
    paths=[[(1<<l)|(1<<h) for h in range(2) if o>>h&1] for l,o in enumerate(opts,2)]
    for a in scales:
        p,pc,err,q,G,v=calc(5,paths,np.full(3,20.),60*a)
        alt.append(dict(instance=k,options=''.join(map(str,opts)),alt_blocks=opts.count(3),prior_ratio=a,hub_share=p[:2].sum(),count_hub_share=pc[:2].sum(),min_hub_share=G[:2].sum(0).min(),max_hub_share=G[:2].sum(0).max(),l1=err,feasible=int(err<1e-8)))
        for i in range(5):share.append(dict(family='alternative',instance=k,prior_ratio=a,owner=i,stat=p[i],count=pc[i],fit=q[i]))
pd.DataFrame(alt).to_csv(P/'alternative_results.csv',index=False)
# Single indispensable hub and multiple equal-size disjoint blocks; cross-check independent permutation Shapley at k<=5.
star=[]
for k in range(1,9):
    paths=[[(1<<0)|(1<<i)] for i in range(1,k+1)];counts=np.full(k,30.)
    for a in scales:
        p,pc,err,q,G,v=calc(k+1,paths,counts,30*k*a)
        t=30*k*a; f=lambda n:1/t-1/(t+n)
        exact=sum(f(j*30) for j in range(k+1))/((k+1)*f(k*30)); assert abs(p[0]-exact)<1e-10 and abs(err-2*abs(exact-.5))<1e-9
        if k<=5:
            per=np.zeros(k+1)
            for perm in it.permutations(range(k+1)):
                s=0
                for i in perm:per[i]+=v[s|1<<i]-v[s];s|=1<<i
            per/=math.factorial(k+1);assert np.allclose(per,p,atol=1e-10)
        star.append(dict(k=k,prior_ratio=a,hub_share=p[0],analytic=exact,l1=err))
pd.DataFrame(star).to_csv(P/'star_results.csv',index=False)
pd.DataFrame(share).to_csv(P/'owner_shares.csv',index=False)
(P/'hall_certificates.json').write_text(json.dumps(cert,indent=2))
# SQL independent checks: materialize 3x3 graph with 2520 rows and alternative catalog with 60 rows, all coalition counts.
checks=[]
for family,idx,n,paths,counts in [('graph',m,6,[[(1<<i)|(1<<(3+j))] for i in range(3) for j in range(3) if m>>(3*i+j)&1],None) for m in [511,273,79,117]] + [('alternative',k,5,[[(1<<l)|(1<<h) for h in range(2) if o>>h&1] for l,o in enumerate(opts,2)],20) for k,opts in enumerate([(1,1,1),(1,2,3),(3,3,3),(1,3,3)])]:
    count=counts or 2520//len(paths); A,L=games(n,paths); conn=sqlite3.connect(':memory:'); conn.execute('create table facts(owner int, rid int, role int)')
    for j,ws in enumerate(paths):
        for i in range(n):
            if any(w>>i&1 for w in ws):conn.executemany('insert into facts values (?,?,?)',[(i,j*count+r,int(i>=(3 if family=='graph' else 2))) for r in range(count)])
    for m in range(1<<n):
        res=conn.execute('select count(*) from (select rid from facts where ((? >> owner)&1)=1 group by rid having count(distinct role)=2)',(m,)).fetchone()[0]
        assert res==A[m].sum()*count;checks.append(dict(family=family,instance=idx,mask=m,count=res))
    conn.close()
pd.DataFrame(checks).to_csv(P/'sql_checks.csv',index=False)
# Frozen original markets: reproduce actual fixed-weight feasibility under prior scales.
with zipfile.ZipFile(P.parent/'R4A_Independent_Utility_Coverage.zip') as z:
    markets=json.loads(z.read('R4A_coverage/markets.json'))
print('market keys',markets[0].keys())
# frozen original data examined separately below
print('graph results',pd.DataFrame(rows).groupby('prior_ratio').agg(n=('feasible','size'),feasible=('feasible','sum'),balanced=('role_balanced','sum'),l1=('l1','mean'),max_l1=('l1','max'),extra=('extra_hall_gap','max')).to_string())
print('hall balanced but infeasible',len(cert)); print('alt results',pd.DataFrame(alt).groupby(['alt_blocks','prior_ratio']).agg(n=('feasible','size'),feasible=('feasible','sum'),l1=('l1','mean'),max_l1=('l1','max')).to_string());print('SQL',len(checks))
# Preserve the original records and data values, remove only alternative providers of each role.
with zipfile.ZipFile(P.parent/'R4A_Independent_Utility_Coverage.zip') as z:
    import io
    df=pd.read_csv(io.BytesIO(z.read('R4A_coverage/input/dm_r2a_r3_r4/estate_projection.csv'))).set_index('rid')
df['group']=(df.state=='NSW').astype(int)*2+(df.type!='house').astype(int)
masks,B,L=setup(12); real=[]
for market in markets:
    seed=market['seed'];pool=np.array(market['pool_ids']);cal=df.loc[market['calibration_ids']];g=df.loc[pool,'group'].to_numpy();a=cal.groupby('group').size().to_numpy();K=cal.groupby('group').price.var().to_numpy()/1e12/4
    cov=np.array([np.isin(pool,s) for s in market['source_ids']],int)
    active=np.logical_and.reduce([cov[r*4:r*4+4].sum(0)>0 for r in range(3)]) & (df.loc[pool,'price'].to_numpy()>=1)&(df.loc[pool,'price'].to_numpy()<=3000000)
    cov=cov[:,active];g=g[active];Gmat=np.eye(4)[g]; rng=np.random.default_rng(20261203+seed)
    for draw in range(4):
        order=rng.permutation(3);single=cov.copy()
        for r in range(3):
            for j in range(len(g)):
                choices=np.flatnonzero(cov[4*r:4*r+4,j]); selected=rng.choice(choices);single[4*r:4*r+4,j]=0;single[4*r+selected,j]=1
        for pruned in range(4):
            if draw and pruned==0:continue
            c=cov.copy()
            for r in order[:pruned]:c[4*r:4*r+4]=single[4*r:4*r+4]
            A=np.ones((len(masks),len(g)),bool)
            for r in range(3):A &= B[:,4*r:4*r+4]@c[4*r:4*r+4]>0
            assert A[-1].all();C=A@Gmat;Gamma=L@A.astype(float);Gamma=np.unique(Gamma.T.round(12),axis=0).T
            for scale in [.5,1,2,4,8]:
                v=((1/(a*scale)-1/(a*scale+C))*K).sum(1);p=L@(v/v[-1]);err,q=fit(Gamma,p);rg=p.reshape(3,4).sum(1)
                pruned_ids=order[:pruned]; role_lb=(float(abs(rg[pruned_ids[0]]-rg[pruned_ids[1]])) if pruned==2 else float(sum(abs(rg-1/3))) if pruned==3 else 0.)
                assert err+1e-8>=role_lb
                real.append(dict(seed=seed,draw=draw,pruned_roles=pruned,prior_scale=scale,records=len(g),patterns=Gamma.shape[1],pruned_ids='-'.join(map(str,pruned_ids)),role_bound=role_lb,role0=rg[0],role1=rg[1],role2=rg[2],l1=err,feasible=int(err<1e-8)))
pd.DataFrame(real).to_csv(P/'frozen_market_pruning.csv',index=False)
print('frozen results',pd.DataFrame(real).groupby(['pruned_roles','prior_scale']).agg(n=('feasible','size'),feasible=('feasible','sum'),mean_l1=('l1','mean'),max_l1=('l1','max'),patterns=('patterns','mean')).to_string())
# Independent closed form: number of leaves before first interchangeable hub.
rows=[]
for h in range(1,5):
 for k in range(1,7):
  for ratio in scales:
   a=30*k*ratio;f=lambda n:1/a-1/(a+n)
   paths=[[(1<<i)|(1<<(h+j)) for i in range(h)] for j in range(k)]
   p,pc,err,q,G,v=calc(h+k,paths,np.full(k,30.),a)
   probs=[math.comb(h+k-j-1,h-1)/math.comb(h+k,h) for j in range(k+1)]
   expected=sum(probs[j]*f(30*j) for j in range(k+1))/f(30*k)
   assert abs(sum(probs)-1)<1e-10 and abs(expected-p[:h].sum())<1e-10
   assert abs(err-2*(expected-1/(h+1)))<1e-8
   rows.append(dict(hubs=h,leaves=k,prior_ratio=ratio,hub_share=expected,additive_share=1/(h+1),l1=err))
pd.DataFrame(rows).to_csv(P/'fully_substitutable_hubs.csv',index=False)
print('closed form verified',len(rows))
