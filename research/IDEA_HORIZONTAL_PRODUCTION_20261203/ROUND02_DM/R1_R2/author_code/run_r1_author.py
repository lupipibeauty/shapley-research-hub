import os, sys, json, pickle, sqlite3, importlib.util
from pathlib import Path
import pandas as pd

PKG_ROOT = Path(__file__).resolve().parents[1]
ROOT = PKG_ROOT / 'r1_author_synthetic'
BASE = ROOT/'base'
VIEWS = ROOT/'views'
DATA = ROOT/'cache'
OUT = ROOT/'results'
for p in [BASE,VIEWS,DATA,OUT]: p.mkdir(parents=True, exist_ok=True)

# Create base relational tables.
base_rows = {
    'A.csv': [('id','region'), (1,'North'),(2,'North'),(3,'North'),(4,'North')],
    'C.csv': [('id','region'), (5,'South'),(6,'South'),(7,'South')],
    'D.csv': [('id','region'), (8,'West'),(9,'West')],
    'B.csv': [('id','loss'), *[(i, 10*i) for i in range(1,10)]],
}
for fn, rows in base_rows.items():
    pd.DataFrame(rows[1:], columns=rows[0]).to_csv(BASE/fn, index=False)

# Materialize candidate JOIN views with SQLite, matching the author's expected paired CSV/JSON input.
con = sqlite3.connect(':memory:')
for fn in base_rows:
    con.execute(f'CREATE TABLE "{fn[:-4]}" AS SELECT * FROM read_csv_auto(?)') if False else None
    df = pd.read_csv(BASE/fn)
    df.to_sql(fn[:-4], con, index=False, if_exists='replace')
view_specs = {
    'view_ab': ('A JOIN B ON A.id=B.id', 'A.csv.id JOIN B.csv.id'),
    'view_cb': ('C JOIN B ON C.id=B.id', 'C.csv.id JOIN B.csv.id'),
    'view_db': ('D JOIN B ON D.id=B.id', 'D.csv.id JOIN B.csv.id'),
}
for stem,(sql,join_graph) in view_specs.items():
    q = f'SELECT {sql.split(" ON ")[0].split(" JOIN ")[0]}.id AS id, {sql.split(" ON ")[0].split(" JOIN ")[0]}.region AS region, B.loss AS loss FROM {sql}'
    df = pd.read_sql_query(q, con)
    df.to_csv(VIEWS/f'{stem}.csv', index=False)
    (VIEWS/f'{stem}.json').write_text(json.dumps({'join_graph':join_graph}, indent=2), encoding='utf-8')

# Query format expected by the author script: count, target schema, then col;min;max.
(ROOT/'query.txt').write_text('1\nid,region,loss\nloss;0;1000\n', encoding='utf-8')
# Fix deterministic base prices and make the budget exactly 3 of total base cost 4.
with open(DATA/'price_cache.pkl','wb') as f:
    pickle.dump({'A.csv':1,'B.csv':1,'C.csv':1,'D.csv':1}, f)

# Compatibility shim only: pandas 2.x removed the two deprecated arguments used by the author's source.
_orig_read_csv = pd.read_csv
def compat_read_csv(*args, **kwargs):
    kwargs.pop('error_bad_lines', None)
    kwargs.pop('warn_bad_lines', None)
    return _orig_read_csv(*args, **kwargs)
pd.read_csv = compat_read_csv

spec = importlib.util.spec_from_file_location('author_j_exg', Path(__file__).resolve().parent / 'j_exg_original.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
mod.CONFIG.update({
    'view_folder': str(VIEWS),
    'base_folder': str(BASE),
    'data_folder': str(DATA),
    'query_file': str(ROOT/'query.txt'),
    'budget_ratio': 0.75,
    'output_folder': str(OUT),
})
result = mod.main()
# The source main() writes the result file; load it for explicit checks.
res = json.loads((OUT/'selection_result_exact_10.json').read_text(encoding='utf-8'))

# Independent brute-force oracle over the same candidate views and source-level shared costs.
import itertools
catalog = {}
for stem,(sql,join_graph) in view_specs.items():
    df = pd.read_csv(VIEWS/f'{stem}.csv')
    tuples = set(map(tuple, df[['id','region','loss']].astype(str).itertuples(index=False, name=None)))
    bases = [x for x in ['A.csv','B.csv','C.csv','D.csv'] if x in join_graph]
    catalog[stem] = (bases, tuples)
best = {'value':-1,'cost':None,'subset':None}
for r in range(len(catalog)+1):
    for subset in itertools.combinations(catalog, r):
        purchased = set()
        tuples = set()
        for v in subset:
            purchased.update(catalog[v][0])
            tuples |= catalog[v][1]
        cost = sum({'A.csv':1,'B.csv':1,'C.csv':1,'D.csv':1}[b] for b in purchased)
        if cost <= 3 and len(tuples)>best['value']:
            best={'value':len(tuples),'cost':cost,'subset':list(subset)}

summary = {
    'author_script_result': res,
    'oracle': best,
    'base_rows': {k: len(v)-1 for k,v in base_rows.items()},
    'view_rows': {p.stem: len(pd.read_csv(p)) for p in VIEWS.glob('*.csv')},
    'query_count': 1,
    'budget': 3,
    'price_cache': {'A.csv':1,'B.csv':1,'C.csv':1,'D.csv':1},
    'source_script': 'DataAutonomyLab/DM code/heterogeneous/j_exg.py, GitHub blob 46e7dddffea86639d92532a10ac47d8e7603b375',
    'compatibility': 'Pandas 2.x shim removes only error_bad_lines and warn_bad_lines; selection logic unchanged.'
}
(ROOT/'r1_result.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
print(json.dumps(summary, indent=2))
