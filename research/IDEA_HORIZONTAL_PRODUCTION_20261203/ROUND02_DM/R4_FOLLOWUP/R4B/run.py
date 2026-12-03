from pathlib import Path
import json, hashlib, math, itertools, time
import numpy as np, pandas as pd
from scipy.optimize import linprog
P=Path(__file__).parent
N=12; M=1<<N; masks=np.arange(M); bits=((masks[:,None]>>np.arange(N))&1).astype(np.int16); sizes=bits.sum(1)
L=np.zeros((N,M)); pairs=[]
for i in range(N):
    lo=masks[bits[:,i]==0];hi=lo+(1<<i);w=np.array([1/(N*math.comb(N-1,int(k))) for k in sizes[lo]]);L[i,lo]=-w;L[i,hi]=w
for i,j in itertools.combinations(range(N),2):
    s=masks[(bits[:,i]==0)&(bits[:,j]==0)];si=s+(1<<i);sj=s+(1<<j);sij=si+(1<<j);w=np.array([1/((N-1)*math.comb(N-2,int(k))) for k in sizes[s]]);assert abs(w.sum()-1)<1e-12
    pairs.append((i,j,s,si,sj,sij,w))
df=pd.read_csv(P/'estate_projection.csv').set_index('rid');df=df[df.price>0].copy();df['group']=(df.state=='NSW').astype(int)*2+(df.type!='house').astype(int)
markets=json.loads((P/'markets.json').read_text());old=pd.read_csv(P/'r4a_baseline_coverage.csv')
summary=[];interaction=[];groupdiag=[];shares=[];controls=[];cert=[];validation=[];control_manifest=[]
def util(C,a,K):return ((1/a-1/(a+C))*K).sum(1)
def sign(x,tol=1e-12):return np.where(x>tol,1,np.where(x< -tol,-1,0))
def fmt(x):return json.dumps(np.asarray(x).tolist())
def fitted_owner(C,v):
    # Disjoint direct supply: independent fixed record weights equivalent to modular owner weights.
    y=v/v[-1]; active=np.flatnonzero((L@(C.sum(1)))>0);B=bits[:,active].astype(float);col=np.ones((M,1));X=np.vstack([np.hstack([B,-col]),np.hstack([-B,-col])]);E=np.r_[np.ones(len(active)),0][None,:]
    r=linprog(np.r_[np.zeros(len(active)),1],A_ub=X,b_ub=np.r_[y,-y],A_eq=E,b_eq=[1.],bounds=(0,None),method='highs');assert r.success
    return r.fun
for market in markets:
    seed=market['seed'];pool=np.array(market['pool_ids']);cal=df.loc[market['calibration_ids']];g=df.loc[pool,'group'].to_numpy();a=cal.groupby('group').size().to_numpy();K=cal.groupby('group').price.var().to_numpy()/1e12/4
    cover=np.array([np.isin(pool,x) for x in market['source_ids']],dtype=np.int16);A=np.ones((M,len(pool)),bool)
    for r in range(3):A&=bits[:,4*r:4*r+4]@cover[4*r:4*r+4]>0
    A&=(df.loc[pool,'price'].to_numpy()<=3000000);active=A[-1];A=A[:,active];g=g[active];ids=pool[active];G=np.eye(4,dtype=np.int16)[g];C=A.astype(np.int16)@G;gamma=L@A.astype(float);assert np.max(abs(gamma.sum(0)-1))<1e-12 and gamma.min()>-1e-12
    v=util(C,a,K);count=C.sum(1);lin=C@(K/a**2);assert np.all(C[-1]>0)
    if old is not None:assert count[-1]==old.loc[old.seed==seed,'producible_records'].iloc[0]
    # Pairwise contextual decomposition: x,y separate additions, z newly enabled only together, o duplicate additions.
    # For each stratum, f(n+x+y-o+z)-f(n+x+y) is production component; remainder concavity component.
    for scale in [.5,1,2,4,8]:
        aa=np.maximum(1,np.rint(a*scale)); vv=util(C,aa,K);ll=C@(K/aa**2); vvfull=vv[-1]
        for i,j,s,si,sj,sij,w in pairs:
            n=C[s];x=C[si]-n;y=C[sj]-n;d=C[sij]-n-x-y;t=aa+n
            cross=(i//4!=j//4);assert np.all(d>=0) if cross else np.all(d<=0)
            delta=(vv[sij]-vv[si]-vv[sj]+vv[s]);prod=K*(1/(t+x+y)-1/(t+x+y+d));sat=K*(1/(t+x)+1/(t+y)-1/t-1/(t+x+y));D=prod+sat
            assert np.max(abs(D.sum(1)-delta))<1e-12 and sat.max()<1e-12
            # Cross-role single-stratum criterion; t^2 <= xy implies no finite positive d suffices.
            h=t*t-x*y;pred=h*(t+x+y+d)-t*(t+x)*(t+y);assert np.array_equal(sign(pred,1e-8),sign(D))
            pcount=d.sum(1);plin=ll[sij]-ll[si]-ll[sj]+ll[s];pos=pcount>0;neg=delta< -1e-12; flip=pos&neg
            assert np.all(sign(plin)[pos]==1)
            if not cross:assert delta.max()<1e-12
            # Cross-role d>0 means new record only producible jointly, not just different value weights.
            stpos=d>0;stflip=stpos&(D< -1e-12); pure=stpos&((x==0)|(y==0));assert not np.any(pure&(D<=1e-12))
            interaction.append(dict(seed=seed,prior_scale=scale,i=i,j=j,cross_role=cross,contexts=len(s),count_positive=int(pos.sum()),count_zero=int((pcount==0).sum()),count_negative=int((pcount<0).sum()),stat_positive=int((delta>1e-12).sum()),stat_negative=int(neg.sum()),strict_flip=int(flip.sum()),positive_weight=float(w[pos].sum()),flip_weight=float(w[flip].sum()),count_SII=float(w@pcount),stat_SII=float(w@delta/vvfull),production_SII=float(w@prod.sum(1)/vvfull),saturation_SII=float(w@sat.sum(1)/vvfull),linear_SII=float(w@plin/ll[-1])))
            groupdiag.append(dict(seed=seed,prior_scale=scale,i=i,j=j,cross_role=cross,stratum_positive=int(stpos.sum()),stratum_flip=int(stflip.sum()),pure_complement=int(pure.sum()),mixed_positive=int((stpos&~pure).sum())))
            if scale==1 and flip.any():
                k=np.flatnonzero(flip)[np.argmin(delta[flip])]; idx=int(s[k]);
                # Independently inspect actual record sets to verify new joint and overlap.
                z=A[sij[k]]&~(A[si[k]]|A[sj[k]]);o=A[si[k]]&A[sj[k]]&~A[idx]
                assert np.array_equal(z.astype(int)@G-o.astype(int)@G,d[k]);assert not o.any()
                cert.append(dict(seed=seed,i=i,j=j,background_mask=idx,background=str(np.flatnonzero(bits[idx]).tolist()),n=fmt(n[k]),x=fmt(x[k]),y=fmt(y[k]),joint_extra=fmt(d[k]),joint_rids=fmt(ids[z]),a=fmt(aa),variance=fmt(K*4),count_delta=int(pcount[k]),stat_delta=float(delta[k]),stat_delta_norm=float(delta[k]/vvfull),production=float(prod[k].sum()),saturation=float(sat[k].sum()),V_S=float(vv[idx]),V_Si=float(vv[si[k]]),V_Sj=float(vv[sj[k]]),V_Sij=float(vv[sij[k]])))
    # Two paired independent complete-record controls: disjoint assignment and OR role collapse.
    # Both match full coalition output, and each record's original Shapley vector in expectation.
    ph_count=L@count/count[-1];ph_lin=L@lin/lin[-1];ph_stat=L@v/v[-1]
    summary.append(dict(seed=seed,model='JOIN',rep=-1,full_records=count[-1],count_share_L1=0.,linear_share_L1=0.,stat_vs_join_L1=0.,stat_vs_linear_L1=float(sum(abs(ph_stat-ph_lin))),count_vs_stat_L1=float(sum(abs(ph_count-ph_stat))),anchored_fit_error=float(old.loc[old.seed==seed,'fit_record_anchored'].iloc[0]) if old is not None else np.nan))
    for i in range(N):shares.append(dict(seed=seed,model='JOIN',rep=-1,owner=i,count=ph_count[i],linear=ph_lin[i],stat=ph_stat[i]))
    for kind in ['direct_disjoint','direct_OR']:
        accum=[]
        for rep in range(24):
            rng=np.random.default_rng(201000+seed*1000+rep+(100 if kind=='direct_OR' else 0));D0=np.zeros((N,len(ids)),dtype=np.int16);pr=np.maximum(gamma,0);pr/=pr.sum(0)
            if kind=='direct_disjoint':
                for k in range(len(ids)):D0[rng.choice(N,p=pr[:,k]),k]=1
            else:
                for k in range(len(ids)):
                    rr=rng.choice(3,p=pr[:,k].reshape(3,4).sum(1));D0[rr*4:rr*4+4,k]=cover[rr*4:rr*4+4,active][...,k]
            B=bits@D0>0;cc=B.astype(np.int16)@G;assert np.array_equal(B[-1],A[-1]);assert np.array_equal(cc[-1],C[-1]);vv=util(cc,a,K);ll=cc@(K/a**2);p0=L@cc.sum(1)/count[-1];pl=L@ll/lin[-1];ps=L@vv/v[-1];assert abs(vv[-1]-v[-1])<1e-12 and abs(ps.sum()-1)<1e-12
            # Check no positive second differences, even for direct_OR with duplicated sources.
            maxc=max(float((cc[sij]-cc[si]-cc[sj]+cc[s]).max()) for _,_,s,si,sj,sij,_ in pairs);maxv=max(float((vv[sij]-vv[si]-vv[sj]+vv[s]).max()) for _,_,s,si,sj,sij,_ in pairs);assert maxc<=0 and maxv<1e-12
            summary.append(dict(seed=seed,model=kind,rep=rep,full_records=count[-1],count_share_L1=float(sum(abs(p0-ph_count))),linear_share_L1=float(sum(abs(pl-ph_lin))),stat_vs_join_L1=float(sum(abs(ps-ph_stat))),stat_vs_linear_L1=float(sum(abs(ps-pl))),count_vs_stat_L1=float(sum(abs(ps-p0))),anchored_fit_error=float(fitted_owner(cc,vv)) if kind=='direct_disjoint' and rep==0 else np.nan))
            for i in range(N):shares.append(dict(seed=seed,model=kind,rep=rep,owner=i,count=p0[i],linear=pl[i],stat=ps[i]))
            accum.append(np.stack([p0,pl,ps]));
            if rep==0:control_manifest.append(dict(seed=seed,model=kind,rep=rep,source_ids=[ids[dd.astype(bool)].tolist() for dd in D0]))
        avg=np.mean(accum,axis=0);controls.append(dict(seed=seed,model=kind,reps=len(accum),count_mean_L1=float(sum(abs(avg[0]-ph_count))),linear_mean_L1=float(sum(abs(avg[1]-ph_lin))),stat_mean_L1=float(sum(abs(avg[2]-ph_stat))),stat_mean_vs_linear_L1=float(sum(abs(avg[2]-avg[1])))))
    validation.append(dict(seed=seed,records=len(ids),full_groups=fmt(C[-1]),full_value=float(v[-1]),original_coverage_cells=int(cover[:,active].sum()),gamma_sum_error=float(np.max(abs(gamma.sum(0)-1))),cross_pairs=48,same_role_pairs=18,controls=48));print('seed',seed,'certs',len(cert),flush=True)
for name,rows in [('structure_comparison',summary),('pair_context',interaction),('stratum_context',groupdiag),('owner_shares',shares),('paired_control_means',controls),('reversal_certificates',cert),('validation',validation)]:pd.DataFrame(rows).to_csv(P/(name+'.csv'),index=False)
(P/'control_examples.json').write_text(json.dumps(control_manifest,indent=2));print('done',flush=True)
