import json, itertools, importlib.util, math
from pathlib import Path
from collections import defaultdict
from statistics import mean

PKG_ROOT=Path(__file__).resolve().parents[1]
src=str(Path(__file__).resolve().parent/'j_exg_original.py')
spec=importlib.util.spec_from_file_location('author_j_exg',src)
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
insts=json.loads((PKG_ROOT/'e5_representative_instances.json').read_text(encoding='utf-8'))
rows=[]
for idx,inst in enumerate(insts):
    n=12; cat=defaultdict(set)
    for j,t in enumerate(inst['tasks']):
        # E5 tasks store role -> eligible provider indices. Each Cartesian combination is a minimal production witness.
        import itertools as it
        for comb in it.product(*t['eligible'].values()):
            w=sum(1<<i for i in comb)
            cat[w].add((f'T{j:02d}',))
    catalog={str(w):{'bases':[f'P{i:02d}.csv' for i in range(n) if (w>>i)&1], 'tuples':tset} for w,tset in cat.items()}
    prices={f'P{i:02d}.csv':1 for i in range(n)}
    # all coalition oracle
    def v(mask):
        u=set()
        for w,tset in cat.items():
            if w & mask == w: u |= tset
        return len(u)
    S=list(range(1<<n)); pop=[int(s).bit_count() for s in S]
    for k in [3,6,9]:
        opt=max(v(s) for s in S if pop[s]<=k)
        repo=mod.exact_greedy(catalog,prices,k,total_possible=n)
        repo_value=repo['covered_tuple_count']
        # Published Algorithm 4's final best-single-candidate comparison, applied to same candidate catalog.
        best_single=max((w for w in cat if w.bit_count()<=k), key=lambda w:(len(cat[w]),-w), default=0)
        single_value=len(cat[best_single]) if best_single else 0
        paper_value=max(repo_value,single_value)
        rows.append({
            'instance':idx,'r':inst['r'],'q':inst['q'],'rho':inst['rho'],'seed':inst['seed'],
            'budget_k':k,'candidate_count':len(cat),'oracle':opt,
            'repo_source_value':repo_value,'repo_source_ratio':repo_value/opt if opt else None,
            'repo_source_optimal':repo_value==opt,
            'best_single_value':single_value,'paper_alg4_with_single_check_value':paper_value,
            'paper_alg4_ratio':paper_value/opt if opt else None,
            'paper_alg4_optimal':paper_value==opt,
            'repo_chosen_views':repo['chosen_views'],
            'repo_spend':repo['spend'],
        })
summary=[]
for r in [1,2,3]:
    group=[x for x in rows if x['r']==r]
    summary.append({
        'r':r,'n':len(group),
        'repo_source_mean_ratio':mean(x['repo_source_ratio'] for x in group),
        'repo_source_optimal_count':sum(x['repo_source_optimal'] for x in group),
        'paper_alg4_mean_ratio':mean(x['paper_alg4_ratio'] for x in group),
        'paper_alg4_optimal_count':sum(x['paper_alg4_optimal'] for x in group),
        'min_repo_source_ratio':min(x['repo_source_ratio'] for x in group),
        'min_paper_alg4_ratio':min(x['paper_alg4_ratio'] for x in group),
    })
out={'instances':len(insts),'tasks_per_instance':24,'players':12,'budgets':[3,6,9],'results':rows,'summary':summary}
(PKG_ROOT/'e5_exact_author_source_results.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
(PKG_ROOT/'e5_exact_author_source_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps(summary,indent=2))
print('total source optimal',sum(x['repo_source_optimal'] for x in rows),'of',len(rows))
print('total paper optimal',sum(x['paper_alg4_optimal'] for x in rows),'of',len(rows))
print('min source',min(x['repo_source_ratio'] for x in rows),'min paper',min(x['paper_alg4_ratio'] for x in rows))
