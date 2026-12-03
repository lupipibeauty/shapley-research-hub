import numpy as np, pandas as pd, itertools as it, math, json, sqlite3, time, pathlib, sys
from math import comb
from collections import defaultdict

OUT=pathlib.Path(__file__).resolve().parent
K=4; P=3; N=K*P; M=24
RHOS=[0.0,0.5,1.0]
RS=[1,2,3]
QS=[1,2,3]
LAMBDAS=[0.5,1.0,2.0,5.0,10.0]
REPS=50


def make_instance(r,q,rho,weight_mode,rep):
    seed=20261203 + r*100000 + q*10000 + int(rho*1000) + (0 if weight_mode=='equal' else 5000) + rep
    rng=np.random.default_rng(seed)
    role_combos=list(it.combinations(range(K),r))
    dominant=role_combos[int(rng.integers(len(role_combos)))]
    probs=np.array([(1-rho)/len(role_combos) + (rho if z==dominant else 0.0) for z in role_combos],dtype=float)
    task_combo_idx=rng.choice(len(role_combos),size=M,p=probs)
    tasks=[]
    for t,ci in enumerate(task_combo_idx):
        roles=role_combos[int(ci)]
        role_masks=[]
        for role in roles:
            pool=np.arange(role*P,(role+1)*P)
            chosen=sorted(map(int,rng.choice(pool,size=q,replace=False)))
            mask=sum(1<<i for i in chosen)
            role_masks.append((role,mask,chosen))
        weight=1 if weight_mode=='equal' else int(rng.integers(1,6))
        tasks.append({'id':t,'roles':list(roles),'role_masks':[x[1] for x in role_masks],
                      'eligible':{str(role):chosen for role,mask,chosen in role_masks},'weight':weight})
    return {'seed':seed,'r':r,'q':q,'rho':rho,'weight_mode':weight_mode,'rep':rep,
            'dominant_roles':list(dominant),'tasks':tasks}


def eval_instance(inst, verify=False):
    n=N; tasks=inst['tasks']; r=inst['r'];q=inst['q'];m=len(tasks)
    S=np.arange(1<<n,dtype=np.uint16)
    pop=np.fromiter((int(x).bit_count() for x in S),dtype=np.int8,count=len(S))
    X=((S[:,None]>>np.arange(n))&1).astype(np.int8)
    U=np.zeros((len(S),m),dtype=np.uint8)
    Z=np.zeros((len(S),m),dtype=np.float64)
    for t,task in enumerate(tasks):
        masks=task['role_masks']
        hit=np.ones(len(S),dtype=bool)
        for mask in masks:
            hit &= ((S & mask)!=0)
        U[:,t]=hit
        union=0
        for mask in masks: union |= mask
        ids=[i for i in range(n) if (union>>i)&1]
        Z[:,t]=X[:,ids].sum(axis=1)/(r*q)
    weights=np.array([t['weight'] for t in tasks],dtype=np.float64)
    v=U@weights
    phi_total=Z@weights
    # exact analytical Shapley for each task: 1/(r*q) for every eligible source, 0 otherwise.
    # Verify one task with a direct subset-formula calculation once when requested.
    if verify:
        task=tasks[0];t=0
        vals=U[:,t].astype(float); brute=np.zeros(n)
        for i in range(n):
            for mask in range(1<<n):
                if mask>>i&1: continue
                k=int(mask).bit_count()
                coeff=1/(n*comb(n-1,k))
                brute[i]+=coeff*(vals[mask|(1<<i)]-vals[mask])
        expected=np.zeros(n)
        for mask in task['role_masks']:
            for i in range(n):
                if mask>>i&1: expected[i]=1/(r*q)
        assert np.allclose(brute,expected,atol=1e-12), (brute,expected)
        assert np.allclose(Z[:,t],X[:,np.flatnonzero(expected)].sum(axis=1)/(r*q))
    rows=[]
    for k in [3,6,9]:
        cand=S[pop==k]
        opt=float(v[cand].max())
        def record(method,score,kind='exact'):
            vals=score[cand]
            mx=float(vals.max())
            ix=cand[np.isclose(vals,mx,atol=1e-10,rtol=0)]
            uv=v[ix]
            rows.append({'r':r,'q':q,'rho':inst['rho'],'weight_mode':inst['weight_mode'],'rep':inst['rep'],
                         'k':k,'method':method,'tie_count':len(ix),'mean_ratio':float(uv.mean()/opt),
                         'worst_ratio':float(uv.min()/opt),'best_ratio':float(uv.max()/opt),
                         'all_ties_optimal':int(np.all(uv==opt)),'opt_value':opt,
                         'selected_mean_value':float(uv.mean()),'proxy_kind':kind})
        record('top_shapley',phi_total)
        for lam in LAMBDAS:
            ns=(-np.exp(-lam*Z))@weights
            record(f'nash_exact_{lam:g}',ns)
            if lam==2.0:
                # Greedy maximization of the same NASH proxy.
                chosen=0
                for _ in range(k):
                    options=[chosen|(1<<i) for i in range(n) if not (chosen>>i)&1]
                    chosen=max(options,key=lambda z:(ns[z],-z))
                rows.append({'r':r,'q':q,'rho':inst['rho'],'weight_mode':inst['weight_mode'],'rep':inst['rep'],
                             'k':k,'method':'nash_greedy_2','tie_count':1,'mean_ratio':float(v[chosen]/opt),
                             'worst_ratio':float(v[chosen]/opt),'best_ratio':float(v[chosen]/opt),
                             'all_ties_optimal':int(v[chosen]==opt),'opt_value':opt,'selected_mean_value':float(v[chosen]),'proxy_kind':'greedy'})
        # Random subset baseline: exact expected utility under uniform fixed-k sampling.
        rows.append({'r':r,'q':q,'rho':inst['rho'],'weight_mode':inst['weight_mode'],'rep':inst['rep'],
                     'k':k,'method':'random_expectation','tie_count':len(cand),'mean_ratio':float(v[cand].mean()/opt),
                     'worst_ratio':float(v[cand].min()/opt),'best_ratio':float(v[cand].max()/opt),
                     'all_ties_optimal':0,'opt_value':opt,'selected_mean_value':float(v[cand].mean()),'proxy_kind':'random'})
        # True marginal-gain greedy.
        chosen=0
        for _ in range(k):
            options=[chosen|(1<<i) for i in range(n) if not (chosen>>i)&1]
            chosen=max(options,key=lambda z:(v[z],-z))
        rows.append({'r':r,'q':q,'rho':inst['rho'],'weight_mode':inst['weight_mode'],'rep':inst['rep'],
                     'k':k,'method':'true_greedy','tie_count':1,'mean_ratio':float(v[chosen]/opt),
                     'worst_ratio':float(v[chosen]/opt),'best_ratio':float(v[chosen]/opt),
                     'all_ties_optimal':int(v[chosen]==opt),'opt_value':opt,'selected_mean_value':float(v[chosen]),'proxy_kind':'greedy'})
        rows.append({'r':r,'q':q,'rho':inst['rho'],'weight_mode':inst['weight_mode'],'rep':inst['rep'],
                     'k':k,'method':'oracle','tie_count':int(np.sum(v[cand]==opt)),'mean_ratio':1.0,
                     'worst_ratio':1.0,'best_ratio':1.0,'all_ties_optimal':1,'opt_value':opt,
                     'selected_mean_value':opt,'proxy_kind':'exact'})
    # per-task irreducible collision error from the scalar Shapley sum, exact combinatorics.
    active=r*q
    err=0
    for s in range(active+1):
        total=comb(active,s)
        good=sum(((-1)**j)*comb(r,j)*comb((r-j)*q,s) for j in range(r+1) if (r-j)*q>=s)
        good=max(0,min(total,good))
        err += min(good,total-good)
    collision_error=err/(2**active)
    return rows, {'r':r,'q':q,'rho':inst['rho'],'weight_mode':inst['weight_mode'],'rep':inst['rep'],
                  'seed':inst['seed'],'dominant_roles':'-'.join(map(str,inst['dominant_roles'])),
                  'observed_dominant_share':sum(1 for t in tasks if tuple(t['roles'])==tuple(inst['dominant_roles']))/m,
                  'mean_path_count':float(q**r),'log_path_count':float(r*math.log(q)),
                  'task_shapley_collision_error':collision_error,
                  'num_tasks':m,'n':n}


def sql_verify(inst, all_coalitions=False, rngseed=1):
    db=sqlite3.connect(':memory:')
    db.execute('CREATE TABLE task(task_id INTEGER PRIMARY KEY, required_roles INTEGER)')
    db.execute('CREATE TABLE eligible(task_id INTEGER, role_id INTEGER, owner_id INTEGER)')
    taskrows=[]; erows=[]
    for t in inst['tasks']:
        taskrows.append((t['id'],len(t['roles'])))
        for role,owners in t['eligible'].items():
            erows.extend((t['id'],int(role),owner) for owner in owners)
    db.executemany('INSERT INTO task VALUES (?,?)',taskrows)
    db.executemany('INSERT INTO eligible VALUES (?,?,?)',erows)
    query='''SELECT e.task_id FROM eligible e JOIN task t ON t.task_id=e.task_id
             WHERE e.owner_id IN ({}) GROUP BY e.task_id,t.required_roles
             HAVING COUNT(DISTINCT e.role_id)=t.required_roles'''
    n=N
    if all_coalitions: masks=range(1<<n)
    else:
        rng=np.random.default_rng(rngseed);masks=[0]+list(map(int,rng.choice(1<<n,size=100,replace=False)))
    for mask in masks:
        chosen=[i for i in range(n) if mask>>i&1]
        if not chosen: got=set()
        else: got={x[0] for x in db.execute(query.format(','.join(map(str,chosen))))}
        expected=set()
        for t in inst['tasks']:
            if all(any(mask>>i&1 for i in t['eligible'][str(role)]) for role in t['roles']): expected.add(t['id'])
        assert got==expected,(mask,got,expected)
    db.close();return len(masks)


def main():
    all_rows=[];diag=[];sql_rows=[];instance_meta=[];start=time.time();count=0
    # Main controlled grid: alternative density q, required role count r, task-demand concentration rho.
    for r,q,rho,weight_mode,rep in it.product(RS,QS,RHOS,['equal','heterogeneous'],range(REPS)):
        inst=make_instance(r,q,rho,weight_mode,rep)
        rows,d=eval_instance(inst,verify=(count==0))
        all_rows.extend(rows);diag.append(d);instance_meta.append(inst)
        if rep==0:
            checked=sql_verify(inst,all_coalitions=(r,q,rho)==(3,3,1.0),rngseed=1000+r*100+q*10+int(rho*10))
            sql_rows.append({'r':r,'q':q,'rho':rho,'weight_mode':weight_mode,'rep':rep,'sql_coalitions_checked':checked})
        count+=1
        if count%50==0: print(f'{count} instances; elapsed {time.time()-start:.1f}s',flush=True)
    df=pd.DataFrame(all_rows);dg=pd.DataFrame(diag);ds=pd.DataFrame(sql_rows)
    df.to_csv(OUT/'e5_selection.csv',index=False)
    dg.to_csv(OUT/'e5_instance_diagnostics.csv',index=False)
    ds.to_csv(OUT/'e5_sql_validation.csv',index=False)
    summary=(df.groupby(['r','q','rho','weight_mode','k','method'])
               .agg(instances=('mean_ratio','size'),mean_ratio=('mean_ratio','mean'),
                    std_ratio=('mean_ratio','std'),median_ratio=('mean_ratio','median'),
                    p10_ratio=('mean_ratio',lambda x: x.quantile(.10)),p90_ratio=('mean_ratio',lambda x: x.quantile(.90)),
                    worst_case_ratio=('worst_ratio','min'),tie_mean=('tie_count','mean'),
                    all_ties_optimal_rate=('all_ties_optimal','mean'))
               .reset_index())
    summary.to_csv(OUT/'e5_summary.csv',index=False)
    dg_summary=(dg.groupby(['r','q','rho','weight_mode'])
                 .agg(instances=('rep','size'),dominant_share=('observed_dominant_share','mean'),
                      path_count=('mean_path_count','mean'),collision_error=('task_shapley_collision_error','mean'))
                 .reset_index())
    dg_summary.to_csv(OUT/'e5_structure_summary.csv',index=False)
    # Compact comparisons for NASH lambda 2 and Top Shapley, grouped by r/q/rho/k/weight mode.
    pivot=summary[summary.method.isin(['top_shapley','nash_exact_2','nash_greedy_2','true_greedy','random_expectation','oracle'])].pivot_table(
        index=['r','q','rho','weight_mode','k'],columns='method',values='mean_ratio').reset_index()
    pivot.to_csv(OUT/'e5_method_comparison.csv',index=False)
    # Analytical theorem checks: same task-level Shapley score is count of selected eligible providers/(rq).
    theory=[]
    for r in RS:
      for q in QS:
        active=r*q
        err=0
        for s in range(active+1):
          total=comb(active,s)
          good=sum(((-1)**j)*comb(r,j)*comb((r-j)*q,s) for j in range(r+1) if (r-j)*q>=s)
          good=max(0,min(total,good));err+=min(good,total-good)
        theory.append({'r':r,'q':q,'active_players':active,'alternative_paths_per_task':q**r,
                       'shapley_score_collision_error':err/(2**active),
                       'exact_recovery_from_task_shapley_sum':int(err==0)})
    pd.DataFrame(theory).to_csv(OUT/'e5_analytic_collision.csv',index=False)
    # Store one representative instance per config to make the data generator auditable.
    reps=[]
    for inst in instance_meta:
        if inst['weight_mode']=='equal' and inst['rep']==0: reps.append(inst)
    (OUT/'e5_representative_instances.json').write_text(json.dumps(reps,ensure_ascii=False),encoding='utf-8')
    print('\n=== KEY COMPARISON r/q/rho, equal weights, k=3 ===')
    print(pivot[(pivot.weight_mode=='equal')&(pivot.k==3)].to_string(index=False))
    print('\n=== STRUCTURE COLLISION ===')
    print(pd.DataFrame(theory).to_string(index=False))
    print('\n=== SQL CHECKS ===')
    print(ds.to_string(index=False))
    print(f'\nDONE: {count} instances, {len(df)} method rows, elapsed {time.time()-start:.1f}s')

if __name__=='__main__':main()