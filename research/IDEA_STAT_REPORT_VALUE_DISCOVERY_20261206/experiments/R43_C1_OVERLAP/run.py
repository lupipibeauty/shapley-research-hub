# Run from the R43 directory; uses the unchanged R42 fixture generator prefix.
# Dependencies: Python 3, numpy, scipy. Generates CSVs, queries.sql and results.json.
import csv, sqlite3, json, pathlib, math
import numpy as np
from scipy.integrate import quad
from scipy.special import logsumexp
P=pathlib.Path(__file__).resolve().parent
if not (P/'cost_obs.csv').exists():
    source=(P.parent/'R42_C1_SQL'/'run.py').read_text().split('weights=((',1)[0]
    exec(compile(source,'R42_fixture_prefix','exec'),{'__file__':str(P/'run.py')})
con=sqlite3.connect(':memory:')
con.executescript('CREATE TABLE cost_obs(source TEXT,shipment_token TEXT,cost REAL); CREATE TABLE crosswalk(source TEXT,shipment_token TEXT,shipment_id TEXT); CREATE TABLE shipment(shipment_id TEXT,region INTEGER,units REAL); CREATE TABLE region(region INTEGER,population_weight REAL); CREATE TABLE selected_map(shipment_id TEXT PRIMARY KEY);')
for tab in ('cost_obs','crosswalk','shipment','region'):
    rows=list(csv.reader((P/(tab+'.csv')).open()))[1:];con.executemany('INSERT INTO '+tab+' VALUES ('+','.join('?' for _ in rows[0])+')',rows)
worlds={'N0':['e1','e2','e3'],'N1a':['a3','e1','e2'],'N1b':['a4','e1','e2'],'N2':['a3','a4','e1']}
base='''WITH c AS (SELECT DISTINCT shipment_token,cost FROM cost_obs WHERE source IN ('D0','A')),
 m AS (SELECT DISTINCT shipment_token,shipment_id FROM crosswalk JOIN selected_map USING(shipment_id)),
 linked AS (SELECT DISTINCT m.shipment_id,s.region,c.cost FROM c JOIN m USING(shipment_token) JOIN shipment s USING(shipment_id)),
 own AS (SELECT DISTINCT m.shipment_id FROM cost_obs c JOIN (SELECT DISTINCT shipment_token,shipment_id FROM crosswalk) m USING(shipment_token) WHERE c.source='A') '''
report_sql=base+''' SELECT region,COUNT(*) AS n,SUM(cost) AS total,AVG(cost) AS mean FROM linked GROUP BY region ORDER BY region'''
cert_sql=base+''' SELECT region,COUNT(*) AS overlap_n,SUM(cost) AS overlap_sum FROM linked JOIN own USING(shipment_id) GROUP BY region ORDER BY region'''
(P/'queries.sql').write_text('-- Private overlap certificate (canonical business ID after JOIN and deduplication)\n'+report_sql+';\n'+cert_sql+';\n')
xs=dict(con.execute("SELECT DISTINCT shipment_token,cost FROM cost_obs WHERE source='A'")); x=np.array(list(xs.values()))-100
m0=x.sum()/6; v0=1/6; k=120
rows=[]
for name,ids in worlds.items():
    con.execute('DELETE FROM selected_map');con.executemany('INSERT INTO selected_map VALUES (?)',[(i,) for i in ids+[f'f{k}' for k in range(6)]])
    rpt=con.execute(report_sql).fetchall(); cert={g:(o,s) for g,o,s in con.execute(cert_sql)}
    assert [r[1] for r in rpt]==[3,6]
    o,s=cert.get(0,(0,0)); t=3-o; off=s-100*o
    assert o==sum(i.startswith('a') for i in ids)
    assert abs(off-sum(xs['invoice_'+i]-100 for i in ids if i.startswith('a')))<1e-10
    rows.append(dict(world=name,ids=ids,n=3,o=o,overlap_sum=s,offset=off,t=t,report_sum=rpt[0][2],report_mean=rpt[0][3],oracle=k*(v0-1/(6+t))))
def calc(group):
    t=np.array([r['t'] for r in group]); off=np.array([r['offset'] for r in group]); mu=off+t*m0; var=t+t*t*v0; cov=t*v0
    def integrand(y):
        logs=-.5*(np.log(2*np.pi*var)+(y-mu)**2/var)-math.log(len(group)); ld=logsumexp(logs); w=np.exp(logs-ld)
        means=m0+cov/var*(y-mu); return math.exp(ld)*float(np.dot(w,(means-np.dot(w,means))**2))
    lo=min(mu-12*np.sqrt(var));hi=max(mu+12*np.sqrt(var)); penalty=k*quad(integrand,lo,hi,epsabs=1e-11)[0]
    oracle=float(np.mean([r['oracle'] for r in group])); return dict(oracle=oracle,penalty=penalty,value=oracle-penalty)
allv=calc(rows); bycount={str(o):calc([r for r in rows if r['o']==o]) for o in (0,1,2)}
rng=np.random.default_rng(4301); N=300000; th=rng.normal(size=N); own=th[:,None]+rng.normal(size=(N,5)); m=own.sum(axis=1)/6
ofs=np.column_stack((np.zeros(N),own[:,3],own[:,4],own[:,3]+own[:,4])); ts=np.array([3,2,2,1]); idx=rng.integers(0,4,N); ii=np.arange(N)
y=ofs[ii,idx]+ts[idx]*th+np.sqrt(ts[idx])*rng.normal(size=N)
mu=ofs+m[:,None]*ts; va=ts+ts**2/6; logs=-.5*(np.log(2*np.pi*va)+(y[:,None]-mu)**2/va); means=m[:,None]+(ts/6)/va*(y[:,None]-mu)
post=[]
for typ in ('none','count','full'):
    ll=logs.copy()
    if typ=='count':ll=np.where(ts[None,:]==ts[idx,None],ll,-np.inf)
    if typ=='full':ll=np.where(np.arange(4)[None,:]==idx[:,None],ll,-np.inf)
    ww=np.exp(ll-logsumexp(ll,axis=1)[:,None]); mm=np.sum(ww*means,axis=1); q=k*(mm-m)**2
    post.append(dict(mode=typ,value=float(q.mean()),se=float(q.std(ddof=1)/np.sqrt(N))))
pol=[]
for p in (2.5,3,4,4.5,5,6):
    for mode in ('none','count_only','none_then_sum','count_then_sum','full'):
        vals=[allv['value']]*4 if mode=='none' else [float(np.mean([r['oracle'] for r in rows]))]*4 if mode=='none_then_sum' else [bycount[str(r['o'])]['value'] for r in rows] if mode=='count_only' else [r['oracle'] for r in rows]
        b=[v>=p-1e-12 for v in vals]; pol.append(dict(p=p,mode=mode,prob=sum(b)/4,revenue=p*sum(b)/4,buyer_surplus=sum(max(v-p,0) for v in vals)/4))
from itertools import combinations
subset_codes=[(o,round(float(sum(x[list(c)])),10)) for o in range(6) for c in combinations(range(5),o)]
assert len(set(subset_codes))==32
example_sum=292.5
actions=[100+(6*m0+example_sum-300-r['offset'])/(6+r['t']) for r in rows if r['o']==1]
assert abs(actions[0]-actions[1])>0.1
res=dict(subset_codes_unique=len(set(subset_codes)),same_report_sum=example_sum,posterior_actions=actions,own_centered=x.tolist(),m0=m0,worlds=rows,none=allv,count=bycount,count_avg=sum(bycount[str(r['o'])]['value'] for r in rows)/4,oracle_avg=np.mean([r['oracle'] for r in rows]),mc=post,policies=pol)
(P/'results.json').write_text(json.dumps(res,indent=2,ensure_ascii=False));print(json.dumps(res,indent=2,ensure_ascii=False))
