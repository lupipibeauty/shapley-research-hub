"""R43: conditional Gaussian decision value for an aggregate with hidden lineage.
Run: python run.py [R42_csv_directory]. Requires numpy/scipy; no network.
Default data path is the frozen R42 fixture. Historical coverage is a new controlled
counterfactual, not the original R42 contribution coalitions.
"""
import csv, itertools, json, math, pathlib, sqlite3, sys
import numpy as np
from scipy.integrate import quad
from scipy.special import logsumexp
from fractions import Fraction as F
from numpy.polynomial.hermite import hermgauss
P=pathlib.Path(__file__).resolve().parent
D=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else P/'fixture'
def load(n):
    with (D/(n+'.csv')).open() as f: return list(csv.DictReader(f))
con=sqlite3.connect(':memory:')
con.executescript('CREATE TABLE cost_obs(source TEXT,shipment_token TEXT,cost REAL); CREATE TABLE crosswalk(source TEXT,shipment_token TEXT,shipment_id TEXT); CREATE TABLE shipment(shipment_id TEXT,region INT,units REAL); CREATE TABLE history(shipment_id TEXT PRIMARY KEY);')
for name,cols in [('cost_obs','source shipment_token cost'),('crosswalk','source shipment_token shipment_id'),('shipment','shipment_id region units')]:
    cols=cols.split();con.executemany('INSERT INTO '+name+' VALUES ('+','.join('?' for _ in cols)+')',[[r[c] for c in cols] for r in load(name)])
rows=con.execute('SELECT DISTINCT m.shipment_id,s.region,c.cost FROM cost_obs c JOIN crosswalk m USING(shipment_token) JOIN shipment s USING(shipment_id)').fetchall()
assert len(rows)==17
Y={i:y for i,g,y in rows}; own=sorted(r[0] for r in con.execute("SELECT DISTINCT m.shipment_id FROM cost_obs c JOIN crosswalk m USING(shipment_token) WHERE c.source='A'"));assert len(own)==5
pool=sorted(i for i,g,y in rows if g==0 and i!='e1');assert len(pool)==8
h=len(own);a=1+h;k=120;n=3
worlds=[]
for extra in itertools.combinations(pool,2):
    ids=('e1',)+extra;con.execute('DELETE FROM history');con.executemany('INSERT INTO history VALUES (?)',[(i,) for i in ids])
    # Cost and map copies are identical; deduplicate canonical records before aggregation.
    q=con.execute('WITH linked AS (SELECT DISTINCT m.shipment_id,c.cost FROM cost_obs c JOIN crosswalk m USING(shipment_token) JOIN shipment s USING(shipment_id) JOIN history h USING(shipment_id)) SELECT COUNT(*),SUM(cost) FROM linked').fetchone()
    O=tuple(sorted(set(ids)&set(own)));assert q[0]==n and abs(q[1]-sum(Y[i] for i in ids))<1e-8
    worlds.append(dict(ids=ids,O=O,o=len(O),t=n-len(O),z=sum(Y[i] for i in O),report_sum=q[1]))
assert len(worlds)==28
with (P/'worlds.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['ids','overlap_ids','o','t','overlap_sum','report_sum','W_full'])
    for r in worlds:w.writerow([' '.join(r['ids']),' '.join(r['O']),r['o'],r['t'],r['z'],r['report_sum'],k*(1/a-1/(a+r['t']))])
# All 28 sets equiprobable, independent of theta and all signal errors.
# Conditional on own observations x, theta~N(m,1/a). Center report sum at n*m.
# Each state's likelihood: Normal(z-o*m, t+t^2/a); posterior mean shift
# (r-(z-o*m))/(a+t). Use actual Bayes mixture; no plug-in expected overlap.
def calc(x, mode, check=True):
    m=(100+sum(x.values()))/a
    groups={}
    for r in worlds:
        o,t=r['o'],r['t'];z=sum(x[i] for i in r['O'])
        key={'none':0,'count':o,'ids':r['O'],'count_sum':(o,z)}[mode]
        groups.setdefault(key,[]).append((z-o*m,t))
    out=[]
    nodes,weights=hermgauss(96)
    for key,rs in groups.items():
        mu=np.array([s[0] for s in rs]);t=np.array([s[1] for s in rs]);sd=np.sqrt(t+t*t/a);L=len(rs)
        def f(y, density=False):
            log=-.5*((y-mu)/sd)**2-np.log(sd)-.5*np.log(2*np.pi)
            norm=logsumexp(log);post=np.exp(log-norm);shift=np.dot(post,(y-mu)/(a+t));return shift**2*(np.exp(norm)/L if density else 1)
        lo=min(mu-12*sd);hi=max(mu+12*sd)
        val=k*quad(lambda y:f(y,True),lo,hi,epsabs=1e-10,epsrel=1e-10,limit=300)[0]
        full=k*np.mean(1/a-1/(a+t));assert -1e-9<=val<=full+1e-8
        gh=k*sum(sum(w*f(y) for w,y in zip(weights,b+np.sqrt(2)*s*nodes))/np.sqrt(np.pi) for b,s in zip(mu,sd))/L if check else None
        if check:assert abs(gh-val)<1e-5,(mode,key,gh,val)
        out.append(dict(key=str(key),worlds=L,prob=L/len(worlds),value=val,full=float(full),loss=float(full-val),gh=gh))
    return {'value':sum(r['prob']*r['value'] for r in out),'groups':out}
x={i:Y[i] for i in own};res={s:calc(x,s) for s in ('none','count','ids','count_sum')}
assert abs(res['ids']['value']-res['count_sum']['value'])<1e-9
assert res['none']['value']<=res['count']['value']<=res['ids']['value']
# Pre-purchase disclosure of a key independent of theta conditional on x has no direct estimation benefit.
# Post-purchase identity certificate promised in all contracts; pre key only changes selection.
price_grid=[]
for p in np.linspace(0,8,801):
    vals=[k*(F(1,a)-F(1,a+n-int(g['key']))) for g in res['count']['groups']];probs=[F(g['worlds'],len(worlds)) for g in res['count']['groups']]
    p_exact=F(str(round(float(p),2)));base=sum(v*pr for v,pr in zip(vals,probs));buy0=float(base>=p_exact);buy1=float(sum(pr for v,pr in zip(vals,probs) if v>=p_exact))
    price_grid.append([float(p),buy0,buy1,float(p*buy0),float(p*buy1),float(max(base-p_exact,0)),float(sum(pr*max(v-p_exact,0) for v,pr in zip(vals,probs)))])
with (P/'price_grid.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['price','buy_no_early_count','buy_early_count','revenue_no_early_count','revenue_early_count','buyer_surplus_no_early_count','buyer_surplus_early_count']);w.writerows(price_grid)
# Change own sample dispersion without changing its mean; keep hidden coverage and noise fixed.
bar=np.mean(list(x.values()));sens=[]
for scale in (0,.5,1,2,4):
    xs={i:bar+scale*(v-bar) for i,v in x.items()};d={s:calc(xs,s,False)['value'] for s in ('none','count','ids')};sens.append(dict(scale=scale,**d))
# Query determinacy / leakage: if A gets exact count+sum, known distinct subset sums can identify O.
subsets=[(tuple(s),sum(x[i] for i in s)) for size in range(3) for s in itertools.combinations(own,size)]
leak={str(d):len(set((len(s),round(z,d)) for s,z in subsets)) for d in (0,1,2,6,12)}
result={'own':x,'prior_posterior_mean':(100+sum(x.values()))/a,'world_count':len(worlds),'modes':res,'dispersion_sensitivity':sens,'overlap_subsets':len(subsets),'distinct_count_rounded_sum':leak,'price_examples':{str(p):price_grid[round(p*100)] for p in (3.2,4,5,6)},'continuous_optima':{'no_early_count':str(base),'early_count':str(max(p*sum(pr for v,pr in zip(vals,probs) if v>=p) for p in vals))},'grid_optima':{'no_early_count':max(price_grid,key=lambda r:r[3]),'early_count':max(price_grid,key=lambda r:r[4])}}
(P/'results.json').write_text(json.dumps(result,indent=2,ensure_ascii=False))
print(json.dumps({**result,'modes':{s:{'value':v['value'],'groups':v['groups'] if s in ('none','count') else len(v['groups'])} for s,v in res.items()}},indent=2))
