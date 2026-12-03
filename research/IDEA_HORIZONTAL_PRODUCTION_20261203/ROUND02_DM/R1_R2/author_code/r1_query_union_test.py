import importlib.util, json
from pathlib import Path
import pandas as pd
PKG_ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('author_j_exg',Path(__file__).resolve().parent/'j_exg_original.py')
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
# Pandas 2.x compatibility wrapper used only for removed legacy kwargs.
_orig=pd.read_csv
def compat(*a,**k):
    k.pop('error_bad_lines',None); k.pop('warn_bad_lines',None); return _orig(*a,**k)
pd.read_csv=compat
csv=str(PKG_ROOT/'r1_author_synthetic/views/view_ab.csv')
queries={
 'target_schema':['id','region','loss'],
 'queries':[
  {'cols':['region'],'mins':['North'],'maxs':['North']},
  {'cols':['loss'],'mins':['20'],'maxs':['60']},
 ]
}
rows=pd.read_csv(csv)
sets=[]
for q in queries['queries']:
    mask=rows[q['cols'][0]].astype(str).between(q['mins'][0],q['maxs'][0]) if q['cols'][0]=='region' else pd.to_numeric(rows[q['cols'][0]]).between(float(q['mins'][0]),float(q['maxs'][0]))
    sets.append(set(map(tuple,rows.loc[mask,queries['target_schema']].astype(str).itertuples(index=False,name=None))))
union=mod.compute_distinctiveness_from_queries(csv,queries)
out={
 'query_1_result_count':len(sets[0]),
 'query_2_result_count':len(sets[1]),
 'intersection_count':len(sets[0]&sets[1]),
 'naive_sum':sum(map(len,sets)),
 'author_code_union_distinctiveness':len(union),
 'expected_union':len(sets[0]|sets[1]),
 'passes':len(union)==len(sets[0]|sets[1]),
}
(PKG_ROOT/'r1_query_union_result.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
