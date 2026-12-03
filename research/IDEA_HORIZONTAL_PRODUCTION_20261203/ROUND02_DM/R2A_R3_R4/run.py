from pathlib import Path
import os, sys, sqlite3, json, itertools, math, hashlib, time
import numpy as np
import pandas as pd
import j_exg_original as author
P=Path(__file__).resolve().parent
assert hashlib.sha1(b'blob '+str((P/'j_exg_original.py').stat().st_size).encode()+b'\0'+(P/'j_exg_original.py').read_bytes()).hexdigest()=='46e7dddffea86639d92532a10ac47d8e7603b375'
# Compatibility layer only. Do not edit upstream source.
_read=pd.read_csv
def compat(*a,**kw):
    if 'error_bad_lines' in kw: kw['on_bad_lines']='error' if kw.pop('error_bad_lines') else 'skip'
    kw.pop('warn_bad_lines',None)
    return _read(*a,**kw)
author.pd.read_csv=compat
TYPES=['house','townhouse','apartment','unit','residential land','terrace','other','lifestyle','duplex/semi-detached','villa','acreage/semi-rural','cropping','mixed farming']
HASH=['0d126f8c','2043410d','49502c6a','3f9e804f','a8b8b356']
BLOBS=['70315bac700bcd125677fa1c264eb49f0635dff0','4fc5ce2e330f519e0a00e476ff13925259166306','17fa6eb22da3c81d6d220226a63bf1f02e38ca9e','d6cad7ea20bf7945e2bbaeff94f71af6c10991f7','4cb34abea1d5a4da3cfea6a65fe60049aaf217df']
rows=[]
for i,line in enumerate((P/'estate_projection.txt').read_text().splitlines()):
    h=2166136261
    for x in line:h=((h^ord(x))*16777619)&0xffffffff
    assert f'{h:08x}'==HASH[i]
    for j,x in enumerate(line.split()):
        a,b=x.split(':');rows.append((i*80+j,i,j+1,'Vic' if a[0]=='V' else 'NSW',TYPES[int(a[1],16)],int(b)))
df=pd.DataFrame(rows,columns=['rid','source_file','line','state','type','price']);df.to_csv(P/'estate_projection.csv',index=False)
(P/'source_manifest.json').write_text(json.dumps({'repo':'https://github.com/DataAutonomyLab/DM','commit':'8e888b80fb3c6d5e29172fcf94cc7b9d113b6e4f','author_blob':'46e7dddffea86639d92532a10ac47d8e7603b375','files':[{'path':f'data/estate/estate_{i}.txt','lines':'1-80','blob':b,'projection_fnv32':HASH[i]} for i,b in enumerate(BLOBS)],'column_indices_zero_based':[4,6,5],'note':'projection transported through connector, FNV32 verified against remote projection; full file bytes not downloaded'},indent=2))
# Utilities
N=12; NN=1<<N
masks=np.arange(NN,dtype=np.int32)
BITS=((masks[:,None]>>np.arange(N))&1).astype(np.int32)
def c_mask(bs):return sum(1<<int(x) for x in bs)
def members(m):return [i for i in range(N) if m>>i&1]
def catalog_author(views):return {str(j):{'bases':[str(i) for i in members(b)],'tuples':set((str(x),) for x in s)} for j,(b,s) in enumerate(views)}
def repo_run(cat,c,B):
    res=author.exact_greedy(cat,{str(i):int(x) for i,x in enumerate(c)},int(B),int(sum(c)))
    return c_mask(map(int,res['purchased_base_datasets'])),res['covered_tuple_count']
def unions(views):
    vb=[(b,sum(1<<int(x) for x in s)) for b,s in views]
    res=[]
    for m in range(NN):
        r=0
        for b,u in vb:
            if m&b==b:r|=u
        res.append(r)
    return res

def oracle(v,c,B):
    ok=np.flatnonzero(c<=B);return int(ok[np.argmax(v[ok])])
def ratio_greedy(views,c,B,utility=lambda s:len(s),start=None,closure=False):
    # independent exact paper-style ratio, deterministic ties, optional single seed / closure
    selected=0; covered=set(); remain=list(range(len(views))); spent=0
    def add(j):
        nonlocal selected,covered,spent
        selected|=views[j][0];covered|=views[j][1];spent=sum(c[i] for i in members(selected));remain.remove(j)
        if closure:
            for b,s in views:
                if b&selected==b:covered|=s
    if start is not None:add(start)
    while remain:
        best=None;score=0.
        for j in remain:
            b,s=views[j];new=selected|b;ic=sum(c[i] for i in members(b&~selected))
            if spent+ic>B:continue
            ext=covered|s
            if closure:
                for bb,ss in views:
                    if bb&new==bb:ext|=ss
            gain=utility(ext)-utility(covered)
            if gain<=1e-12:continue
            q=gain/max(ic,1e-9)
            if q>score:best=j;score=q
        if best is None:break
        add(best)
    return selected

def paper_and_seeds(views,c,B,vals,base=None,utility=lambda s:len(s),seed_all=False):
    if base is None:base=ratio_greedy(views,c,B,utility)
    feasible=[j for j,(m,s) in enumerate(views) if sum(c[i] for i in members(m))<=B]
    paper=max([base]+[views[j][0] for j in feasible],key=lambda m:vals[m])
    # Multi-start is a simple strong control, not GBMC author's algorithm.
    multi=max([paper]+[ratio_greedy(views,c,B,utility,start=j,closure=True) for j in feasible],key=lambda m:vals[m]) if seed_all else paper
    return paper,multi

start=time.time(); out=[]; check=[]; data=df[df.price>0].copy(); print('data',len(data),flush=True)
data['group']=(data.state=='NSW').astype(int)*2+(data.type!='house').astype(int)
group=dict(zip(data.rid,data.group)); prices=dict(zip(data.rid,data.price/1e6))
# 12 independent market resamplings, same 400-row real projection.
for seed in range(12):
    rng=np.random.default_rng(4200+seed)
    cal=[];test=[];pool=[]
    for g in range(4):
        ids=rng.permutation(data.loc[data.group==g,'rid'].to_numpy());a=len(ids)//5
        cal.extend(ids[:a]);test.extend(ids[a:2*a]);pool.extend(ids[2*a:])
    cal=np.array(cal);test=np.array(test);pool=np.array(pool); assert not (set(cal)&set(test) or set(pool)&set(test) or set(cal)&set(pool))
    cg=np.array([sum(group[x]==g for x in cal) for g in range(4)])
    cm=np.array([np.mean([prices[x] for x in cal if group[x]==g]) for g in range(4)])
    cv=np.array([np.var([prices[x] for x in cal if group[x]==g],ddof=1) for g in range(4)])
    tm=np.array([np.mean([prices[x] for x in test if group[x]==g]) for g in range(4)])
    conn=sqlite3.connect(':memory:'); tables=[]; costs=[]; views=[]; raw=[]
    # Three different attribute roles, with four overlapping providers in each.
    for role in range(3):
        for j in range(4):
            i=4*role+j
            ids=[int(x) for x in pool if rng.random() < (.78 if group[x]==j else .30)]
            tables.append(set(ids)); costs.append(max(1,int(len(ids)*rng.uniform(.65,1.0))))
            col=['state','type','price'][role];name=f's{i}'
            subset=df.set_index('rid').loc[ids,[col]].reset_index();subset.to_sql(name,conn,index=False)
            if seed==0:subset.to_csv(P/f'sample_source_{i:02}.csv',index=False)
    c=np.array(costs); costs_m=BITS@c
    sql_ct=0
    work=P/'sample_join.csv'
    queries={'target_schema':['rid','state','type','price'],'queries':[{'cols':['price'],'mins':['1'],'maxs':['1000000']},{'cols':['price'],'mins':['500000'],'maxs':['3000000']}]}
    for a,b,d in itertools.product(range(4),range(4,8),range(8,12)):
        q=f'SELECT DISTINCT a.rid,a.state,b.type,d.price FROM s{a} a JOIN s{b} b USING(rid) JOIN s{d} d USING(rid)'
        joined=pd.read_sql_query(q,conn);joined.to_csv(work,index=False)
        tup=author.compute_distinctiveness_from_queries(str(work),queries)
        ids={int(x[0]) for x in tup};expected=tables[a]&tables[b]&tables[d]
        expected={x for x in expected if 1<=prices[x]*1e6<=3000000}
        # floating precision of dollars avoided for actual threshold, all input below 3m
        assert ids==expected
        sql_ct+=1;views.append((c_mask([a,b,d]),ids));raw.append(tup)
    conn.close();work.unlink(missing_ok=True)
    un=unions(views); role_bits=[ [sum(1<<x for x in t) for t in tables[i:i+4]] for i in range(0,12,4)]
    for m,b in enumerate(un):
        role_union=[0,0,0]
        for role in range(3):
            for j in range(4):
                if m>>(role*4+j)&1:role_union[role]|=role_bits[role][j]
        assert b==role_union[0]&role_union[1]&role_union[2]
    # V0 record coverage; V1 weighted coverage (inverse calibration group size);
    # V2 plug-in variance reduction for four stratum sample means, equal weights.
    gmask=[sum(1<<int(x) for x in pool if group[x]==g) for g in range(4)]
    counts=np.array([[(b&gm).bit_count() for gm in gmask] for b in un]);v0=counts.sum(axis=1)
    v1=(counts/cg).sum(axis=1)
    vlin=(counts*(cv/cg**2)).sum(axis=1)
    v2=((1/cg-1/(counts+cg))*cv).sum(axis=1)/4
    def utility(s):
        nn=np.bincount([group[x] for x in s],minlength=4)
        return float(np.sum(cv*(1/cg-1/(cg+nn)))/4)
    def holdout(m):
        ids=[x for x in pool if un[m]>>int(x)&1]
        sums=np.bincount([group[x] for x in ids],weights=[prices[x] for x in ids],minlength=4)
        pred=(cg*cm+sums)/(cg+counts[m]);return float(np.mean((pred-tm)**2))
    cat=catalog_author(views)
    for frac in [.25,.4,.55]:
        B=int(sum(c)*frac)
        mrepo,repval=repo_run(cat,c,B);assert repval==v0[mrepo]
        m0=oracle(v0,costs_m,B);m1=oracle(v1,costs_m,B);m2=oracle(v2,costs_m,B)
        optcount=np.flatnonzero((costs_m<=B)&(v0==v0[m0]));m0best=int(optcount[np.argmax(v2[optcount])]);mlin=oracle(vlin,costs_m,B)
        mp,mm=paper_and_seeds(views,c,B,v0,base=mrepo)
        mg2=ratio_greedy(views,c,B,utility=utility,closure=True)
        m2paper,_=paper_and_seeds(views,c,B,v2,base=mg2,utility=utility)
        for name,m in [('JEXG_repo',mrepo),('JEXG_paper',mp),('count_oracle',m0),('count_oracle_best_tie',m0best),('weighted_oracle',m1),('linearized_variance_oracle',mlin),('variance_greedy',m2paper),('variance_oracle',m2)]:
            assert costs_m[m]<=B
            out.append(dict(seed=seed,budget_fraction=frac,budget=B,method=name,mask=m,spend=int(costs_m[m]),count=int(v0[m]),count_opt=int(v0[m0]),count_ratio=v0[m]/v0[m0] if v0[m0] else np.nan,weighted=float(v1[m]),variance_gain=float(v2[m]),variance_opt=float(v2[m2]),variance_ratio=v2[m]/v2[m2] if v2[m2]>0 else np.nan,holdout_mse=holdout(m),baseline_mse=holdout(0),group0=int(counts[m,0]),group1=int(counts[m,1]),group2=int(counts[m,2]),group3=int(counts[m,3])))
    check.append(dict(seed=seed,pool=len(pool),calibration=len(cal),holdout=len(test),sql_views=sql_ct,coalitions=NN,full_count=int(v0[-1]),group_cal=cg.tolist(),group_variance=cv.tolist()))
    if seed==0:
        (P/'sample_market.json').write_text(json.dumps({'costs':costs,'calibration_ids':cal.tolist(),'test_ids':test.tolist(),'pool_ids':pool.tolist(),'views':[{'sources':members(b),'records':sorted(s)} for b,s in views]},indent=2))
pd.DataFrame(out).to_csv(P/'r2a_r4_results.csv',index=False);pd.DataFrame(check).to_csv(P/'r2a_validation.csv',index=False)
print('R2/R4 done',time.time()-start,flush=True)
# R3: known full candidate catalogue, shared costs, overlaps and alternative central source.
r3=[]
for seed in range(10):
    rng=np.random.default_rng(9000+seed);sz=rng.integers(8,21,size=8); distract=int(rng.integers(8,19));basecost=rng.integers(1,4,size=8)
    for overlap in [0.,.5,.9]:
        # Each leaf has identical output count across overlap conditions. Shared prefix controlled.
        outs=[]
        for j,n in enumerate(sz):
            common=int(n*overlap);outs.append(set(range(common))|set(range(40+j*25,40+j*25+int(n)-common)))
        for alt in [0,1]:
            views=[(c_mask([0,j+2]),s) for j,s in enumerate(outs)]
            if alt:views.extend((c_mask([1,j+2]),outs[j]) for j in range(4))
            views.append((c_mask([10,11]),set(range(300,300+distract))))
            cat=catalog_author(views);un=unions(views);v=np.array([x.bit_count() for x in un]);
            for hub in [2,6,12,24]:
                c=np.array([hub,max(1,round(.75*hub)),*basecost,2,2]);cm=BITS@c
                for frac in [.5,.75,1.]:
                    B=int((hub+sum(basecost))*frac); opt=oracle(v,cm,B);mrep,rep=repo_run(cat,c,B);assert v[mrep]==rep
                    mp,mm=paper_and_seeds(views,c,B,v,base=mrep,seed_all=True)
                    for name,m in [('repo',mrep),('paper',mp),('multistart',mm),('oracle',opt)]:
                        assert cm[m]<=B
                        r3.append(dict(seed=seed,overlap=overlap,alternative=alt,hub_cost=hub,budget_fraction=frac,budget=B,hub_affordable=B>=hub+min(basecost),method=name,mask=m,cost=int(cm[m]),value=int(v[m]),opt=int(v[opt]),ratio=v[m]/v[opt] if v[opt] else np.nan))
pd.DataFrame(r3).to_csv(P/'r3_results.csv',index=False)
print('R3 done',time.time()-start,flush=True)
# summary raw values grouped over equal weighting per decision
r=pd.DataFrame(r3);s=pd.DataFrame(out)
a=r.groupby('method').agg(n=('ratio','count'),mean_ratio=('ratio','mean'),min_ratio=('ratio','min'),hit=('ratio',lambda x:(abs(x-1)<1e-10).mean())).reset_index();a.to_csv(P/'r3_summary.csv',index=False)
r.groupby(['hub_cost','overlap','alternative','method']).agg(mean_ratio=('ratio','mean'),min_ratio=('ratio','min'),hit=('ratio',lambda x:(abs(x-1)<1e-10).mean())).reset_index().to_csv(P/'r3_factor_summary.csv',index=False)
b=s.groupby('method').agg(n=('count_ratio','count'),count_ratio=('count_ratio','mean'),variance_ratio=('variance_ratio','mean'),holdout_mse=('holdout_mse','mean'),baseline_mse=('baseline_mse','mean'),count_hit=('count_ratio',lambda x:(abs(x-1)<1e-10).mean()),variance_hit=('variance_ratio',lambda x:(abs(x-1)<1e-10).mean())).reset_index();b.to_csv(P/'r2a_r4_summary.csv',index=False)
print(a.to_string(index=False));print(b.to_string(index=False));print('elapsed',time.time()-start)
