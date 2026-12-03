import os, json, pickle, sqlite3, importlib.util, sys, itertools
from pathlib import Path
import pandas as pd

# Compatibility shim: the original file is kept byte-identical; only removed pandas kwargs are filtered.
_orig_read_csv=pd.read_csv
def compat_read_csv(*args,**kwargs):
    kwargs.pop('error_bad_lines',None); kwargs.pop('warn_bad_lines',None)
    return _orig_read_csv(*args,**kwargs)
pd.read_csv=compat_read_csv
PKG_ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('author_j_exg',Path(__file__).resolve().parent/'j_exg_original.py')
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)

results=[]
for k in [2,3,4,5,8,12,20,50,100]:
    root=PKG_ROOT/f'r1_shared_cost_author/k{k}'
    base=root/'base'; views=root/'views'; cache=root/'cache'; query=root/'query.txt'; out=root/'results'
    for p in [base,views,cache,out]: p.mkdir(parents=True,exist_ok=True)
    con=sqlite3.connect(':memory:')
    # Common source H and k leaves L_j. Each H-L_j join yields two unique rows.
    H=pd.DataFrame([(i,'H') for i in range(2*k)],columns=['id','attr'])
    H.to_csv(base/'H.csv',index=False); H.to_sql('H',con,index=False,if_exists='replace')
    prices={'H.csv':k*k}
    catalog_truth={}
    for j in range(k):
        name=f'L{j:03d}'
        L=pd.DataFrame([(2*j,100+2*j),(2*j+1,101+2*j)],columns=['id','val'])
        L.to_csv(base/f'{name}.csv',index=False); L.to_sql(name,con,index=False,if_exists='replace')
        prices[f'{name}.csv']=1
        stem=f'view_H_{name}'
        df=pd.read_sql_query(f'SELECT H.id AS id,H.attr AS attr,{name}.val AS val FROM H JOIN {name} USING(id)',con)
        df.to_csv(views/f'{stem}.csv',index=False)
        (views/f'{stem}.json').write_text(json.dumps({'join_graph':f'H.csv.id JOIN {name}.csv.id'}),encoding='utf-8')
        catalog_truth[stem]={'bases':['H.csv',f'{name}.csv'],'tuples':set(map(tuple,df.astype(str).itertuples(index=False,name=None)))}
    # Independent X-Y product costs k+1 and yields 3 unique rows.
    X=pd.DataFrame([(2*k+i,'X') for i in range(3)],columns=['id','attr'])
    Y=pd.DataFrame([(2*k+i,900+2*k+i) for i in range(3)],columns=['id','val'])
    X.to_csv(base/'X.csv',index=False);Y.to_csv(base/'Y.csv',index=False)
    X.to_sql('X',con,index=False,if_exists='replace');Y.to_sql('Y',con,index=False,if_exists='replace')
    prices['X.csv']=1;prices['Y.csv']=k
    df=pd.read_sql_query('SELECT X.id AS id,X.attr AS attr,Y.val AS val FROM X JOIN Y USING(id)',con)
    df.to_csv(views/'view_XY.csv',index=False)
    (views/'view_XY.json').write_text(json.dumps({'join_graph':'X.csv.id JOIN Y.csv.id'}),encoding='utf-8')
    catalog_truth['view_XY']={'bases':['X.csv','Y.csv'],'tuples':set(map(tuple,df.astype(str).itertuples(index=False,name=None)))}
    con.close()
    query.write_text('1\nid,attr,val\nval;0;100000\n',encoding='utf-8')
    with open(cache/'price_cache.pkl','wb') as f: pickle.dump(prices,f)
    total_possible=sum(prices.values())
    budget=k*k+k
    ratio=budget/total_possible
    mod.CONFIG.update({'view_folder':str(views),'base_folder':str(base),'data_folder':str(cache),'query_file':str(query),'budget_ratio':ratio,'output_folder':str(out)})
    mod.main()
    repo=json.loads((out/'selection_result_exact_10.json').read_text(encoding='utf-8'))
    # Exact oracle over all candidate view subsets for k<=12; analytic for larger k.
    if k<=12:
        names=list(catalog_truth)
        best={'value':-1,'cost':None,'subset':None}
        for r in range(len(names)+1):
            for ss in itertools.combinations(names,r):
                bases=set();tuples=set()
                for nm in ss:
                    bases.update(catalog_truth[nm]['bases']);tuples|=catalog_truth[nm]['tuples']
                cost=sum(prices[b] for b in bases)
                if cost<=budget and len(tuples)>best['value']:
                    best={'value':len(tuples),'cost':cost,'subset':list(ss)}
        oracle=best['value']; oracle_check='enumerated'
    else:
        oracle=max(2*k,3);oracle_check='analytic'
    results.append({'k':k,'budget':budget,'budget_ratio':ratio,'candidates':k+1,'author_jexg_value':repo['covered_tuple_count'],'author_jexg_spend':repo['spend'],'chosen_views':repo['chosen_views'],'oracle':oracle,'ratio':repo['covered_tuple_count']/oracle,'oracle_check':oracle_check})

(PKG_ROOT/'shared_cost_author_jexg.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
print(json.dumps(results,indent=2))
