import pickle, itertools, json, importlib.util
from pathlib import Path
PKG_ROOT=Path(__file__).resolve().parents[1]
root=PKG_ROOT/'r1_author_synthetic'
with open(root/'cache/view_cache_10.pkl','rb') as f: catalog=pickle.load(f)
prices={'A.csv':1,'B.csv':1,'C.csv':1,'D.csv':1}
spec=importlib.util.spec_from_file_location('author_j_exg',Path(__file__).resolve().parent/'j_exg_original.py')
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
out=[]
for B in [1,2,3,4]:
    r=mod.exact_greedy(catalog,prices,B,total_possible=4)
    best={'value':-1,'subset':None,'cost':None}
    names=list(catalog)
    for k in range(len(names)+1):
        for ss in itertools.combinations(names,k):
            bases=set(); tuples=set()
            for v in ss:
                bases.update(catalog[v]['bases']); tuples |= catalog[v]['tuples']
            cost=sum(prices[b] for b in bases)
            if cost<=B and len(tuples)>best['value']:
                best={'value':len(tuples),'subset':list(ss),'cost':cost}
    out.append({'budget':B,'author_j_exg_value':r['covered_tuple_count'],'author_j_exg_spend':r['spend'],'author_views':r['chosen_views'],'oracle':best,'ratio':r['covered_tuple_count']/best['value'] if best['value'] else None})
(root/'r1_budget_sweep.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
