import importlib.util, itertools, json
from pathlib import Path
PKG_ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('author_j_exg',Path(__file__).resolve().parent/'j_exg_original.py')
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)

# A constructed instance where the repository implementation's greedy-only output
# differs from the paper's Algorithm 4, which explicitly compares against the best single candidate.
prices={f'{x}.csv':1 for x in 'ABCDEFG'}
catalog={
 'view_ab': {'bases':['A.csv','B.csv'], 'tuples':{('t1',),('t2',),('t3',),('t4',)}},
 'view_cd': {'bases':['C.csv','D.csv'], 'tuples':{('t5',),('t6',),('t7',),('t8',)}},
 'view_efg': {'bases':['E.csv','F.csv','G.csv'], 'tuples':{('t9',),('t10',),('t11',),('t12',),('t13',)}},
}
B=3
repo=mod.exact_greedy(catalog,prices,B,total_possible=7)
# Paper-faithful safeguard: compare greedy output with best standalone candidate feasible under B.
best_single=max((v for v in catalog), key=lambda v: len(catalog[v]['tuples']) if sum(prices[b] for b in catalog[v]['bases'])<=B else -1)
single_cost=sum(prices[b] for b in catalog[best_single]['bases'])
single_value=len(catalog[best_single]['tuples']) if single_cost<=B else 0
paper_result = {'chosen_views':[best_single], 'spend':single_cost, 'covered_tuple_count':single_value} if single_value>repo['covered_tuple_count'] else repo
# Exhaustive oracle
best={'value':-1,'subset':None,'cost':None}
for r in range(len(catalog)+1):
 for ss in itertools.combinations(catalog,r):
  bases=set(); tuples=set()
  for v in ss:
   bases.update(catalog[v]['bases']); tuples |= catalog[v]['tuples']
  cost=sum(prices[b] for b in bases)
  if cost<=B and len(tuples)>best['value']:
   best={'value':len(tuples),'subset':list(ss),'cost':cost}
out={
 'budget':B,
 'repository_j_exg_code':repo,
 'paper_algorithm4_single_candidate_check':paper_result,
 'best_single_candidate':{'view':best_single,'cost':single_cost,'value':single_value},
 'global_oracle':best,
 'difference': 'The repository code returns the greedy set only; the published Algorithm 4 lines 19-20 include a final best-single-candidate comparison.'
}
(PKG_ROOT/'r1_algorithm4_gap.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
