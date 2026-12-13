import csv, sqlite3, json, pathlib, itertools, math
import numpy as np
from scipy.special import logsumexp, ndtr
from scipy.integrate import quad
from numpy.polynomial.hermite import hermgauss
P=pathlib.Path(__file__).resolve().parent
# R43 CSV fixture is the experimenter's ground truth, not the seller's observation.
con=sqlite3.connect(':memory:')
con.executescript('CREATE TABLE cost_obs(source TEXT,shipment_token TEXT,cost REAL); CREATE TABLE crosswalk(source TEXT,shipment_token TEXT,shipment_id TEXT); CREATE TABLE shipment(shipment_id TEXT,region INT,units REAL); CREATE TABLE region(region INT,population_weight REAL); CREATE TABLE selected_map(shipment_id TEXT PRIMARY KEY); CREATE TABLE submitted(shipment_id TEXT PRIMARY KEY); CREATE TABLE private_ids(shipment_id TEXT PRIMARY KEY);')
for tab in ('cost_obs','crosswalk','shipment','region'):
    rows=list(csv.reader((P/(tab+'.csv')).open()))[1:];con.executemany('INSERT INTO '+tab+' VALUES ('+','.join('?' for _ in rows[0])+')',rows)
D={'a3','a4'}; con.executemany('INSERT INTO submitted VALUES (?)',[(i,) for i in sorted(D)])
worlds=[{'e1','e2','e3'},{'a3','e1','e2'},{'a4','e1','e2'},{'a3','a4','e1'}]
types={'L':{'a0','a1','a2','a3','a4'},'H':{'a0','a3','a4','e1','e2'},'F':{'a0','a1','a2','a3','a4','e1','e2','e3'}}
base='''WITH m AS (SELECT DISTINCT shipment_token,shipment_id FROM crosswalk JOIN selected_map USING(shipment_id)),
 linked AS (SELECT DISTINCT m.shipment_id,s.region,c.cost FROM cost_obs c JOIN m USING(shipment_token) JOIN shipment s USING(shipment_id) WHERE c.source='D0' OR (c.source='A' AND m.shipment_id IN (SELECT shipment_id FROM submitted))) '''
query=base+'SELECT region,COUNT(*) AS n,SUM(cost) AS total,AVG(cost) AS mean FROM linked GROUP BY region ORDER BY region'
cert=base+'SELECT COUNT(*) FROM linked JOIN submitted USING(shipment_id) WHERE region=0'
truth=base+'SELECT COUNT(*) FROM linked JOIN private_ids USING(shipment_id) WHERE region=0'
(P/'queries.sql').write_text(query+';\n'+cert+';\n-- Researcher-only ground truth, NOT available to platform:\n'+truth+';\n')
vals=dict(con.execute("SELECT DISTINCT m.shipment_id,c.cost FROM cost_obs c JOIN (SELECT DISTINCT shipment_token,shipment_id FROM crosswalk) m USING(shipment_token)"));
k=120; K=lambda h,t:k*(1/(1+h)-1/(1+h+t)); rows=[]; bounds=[]
U={i for (i,) in con.execute('SELECT shipment_id FROM shipment WHERE region=0')}; assert len(U)==9
for z,R in enumerate(worlds):
    con.execute('DELETE FROM selected_map');con.executemany('INSERT INTO selected_map VALUES (?)',[(i,) for i in sorted(R|{f'f{i}' for i in range(6)})]); rpt=con.execute(query).fetchall(); od=con.execute(cert).fetchone()[0]
    assert [r[1] for r in rpt]==[3,6] and od==len(R&D) and abs(rpt[0][2]-sum(vals[i] for i in R))<1e-10
    for typ,I in types.items():
        con.execute('DELETE FROM private_ids');con.executemany('INSERT INTO private_ids VALUES (?)',[(i,) for i in sorted(I)]);o=con.execute(truth).fetchone()[0];assert o==len(R&I)
        rows.append(dict(state=z,typ=typ,report_mean=rpt[0][3],n=3,submitted_overlap=od,h=len(I),true_overlap=o,ideal=K(len(I),3-o)))
    for fixed_h in (5,None):
        possible=[]
        for j in range(len(U-D)+1):
            for ext in itertools.combinations(sorted(U-D),j):
                I=D|set(ext)
                if fixed_h is None or len(I)==fixed_h:possible.append(K(len(I),len(R-I)))
        hi=K(fixed_h or len(D),len(R-D));assert abs(max(possible)-hi)<1e-10 and min(possible)==0
        bounds.append(dict(state=z,known_h=fixed_h,submitted_overlap=od,worlds=len(possible),lo=min(possible),hi=max(possible)))
# Given I, theta|I=N(m,1/(1+h)). Observation is centered REPORT SUM, not raw records.
# Hidden state conditional prior uniform within each announced group. Full state independent of theta.
# GH integration of E[(posterior mean - m)^2] for continuous mixture; t=0 worlds have point masses,
# which identify a zero-new-information case almost surely with exact continuous measurements.
def structure(I):
    ids=sorted(I); t=np.array([len(R-I) for R in worlds]); A=np.array([[i in R for i in ids] for R in worlds],float);return ids,t,A
modes={'none':[[0,1,2,3]],'submitted_count':[[0],[1,2],[3]],'full_provenance':[[0],[1],[2],[3]]}
def conditional(own,t,A,groups,nodes=64):
    own=np.atleast_2d(own); h=own.shape[1]; v=1/(1+h); m=own.sum(axis=1)*v; off=own@A.T; out=np.zeros((len(own),4)); gx,gw=hermgauss(nodes);gw=gw/np.sqrt(np.pi)
    for group in groups:
        pos=[i for i in group if t[i]>0];
        if not pos:continue
        if len(pos)==1: w=np.full(len(own),K(h,t[pos[0]])/len(group))
        else:
            mu=off[:,pos]+m[:,None]*t[pos]; var=t[pos]+v*t[pos]**2; coeff=v*t[pos]/var
            w=np.zeros(len(own))
            for j in range(len(pos)):
                y=mu[:,j,None]+np.sqrt(2*var[j])*gx
                diff=y[:,:,None]-mu[:,None,:]; logs=-.5*(np.log(var)[None,None,:]+diff**2/var[None,None,:]); q=np.exp(logs-logsumexp(logs,axis=2,keepdims=True)); shift=np.sum(q*diff*coeff[None,None,:],axis=2)
                w+=k*((shift**2)@gw)/len(group)
        out[:,group]=w[:,None]
    return out
# Exact scalar integration independent of GH, including mixed atomic/continuous case.
def scalar_quad(own,t,A,group):
    h=len(own);v=1/(1+h);m=sum(own)*v;off=A@own;pos=[i for i in group if t[i]>0]
    if not pos:return 0.
    mu=off[pos]+t[pos]*m;var=t[pos]+v*t[pos]**2;coeff=v*t[pos]/var
    def integrand(y):
        d=y-mu;l=-.5*(np.log(2*np.pi*var)+d*d/var); z=logsumexp(l);shift=np.dot(np.exp(l-z),coeff*d);return k*math.exp(z)*shift**2/len(group)
    return quad(integrand,min(mu-12*np.sqrt(var)),max(mu+12*np.sqrt(var)),epsabs=1e-11)[0]
# Relax exact arithmetic: platform discloses rounded sum, bin width step. No certificate after sale.
# Integrate bin mass and conditional first moment analytically; t=0 atoms now mix in same bins.
def rounded(own,t,A,groups,step):
    h=len(own);v=1/(1+h);m=sum(own)*v;off=A@own;out=np.zeros(4);mu=off+t*m;var=t+v*t*t;sd=np.sqrt(var);lo=math.floor(min(mu-12*sd)/step)-1;hi=math.ceil(max(mu+12*sd)/step)+1;center=np.arange(lo,hi+1)*step;left=center-step/2;right=center+step/2
    for group in groups:
        mass=np.zeros(len(center)); moment=np.zeros(len(center))
        for z in group:
            if t[z]==0:mass[np.argmin(abs(center-mu[z]))]+=1/len(group);continue
            l=(left-mu[z])/sd[z];r=(right-mu[z])/sd[z]; q=ndtr(r)-ndtr(l);shift=(v*t[z]/sd[z])*(np.exp(-l*l/2)-np.exp(-r*r/2))/np.sqrt(2*np.pi);mass+=q/len(group);moment+=shift/len(group)
        assert abs(mass.sum()-1)<1e-10
        out[group]=k*np.sum(np.divide(moment**2,mass,out=np.zeros_like(mass),where=mass>0))
    return out
fixture={}; rnd={}; sample={}; rng=np.random.default_rng(4401); N=6000
# Generate common theta and errors for all possible IDs, paired across types and policies.
uid=sorted(U);theta=rng.normal(size=N); allown=theta[:,None]+rng.normal(size=(N,len(uid))); zdraw=rng.integers(0,4,N)
for typ,I in types.items():
    ids,t,A=structure(I); own=np.array([vals[i]-100 for i in ids]);fixture[typ]={};rnd[typ]={};sample[typ]={}
    for mode,groups in modes.items():
        q=conditional(own,t,A,groups,96)[0];q2=np.zeros(4)
        for g in groups:q2[g]=scalar_quad(own,t,A,g)
        assert np.max(abs(q-q2))<2e-5,(typ,mode,q,q2)
        fixture[typ][mode]=q2.tolist()
        for step in (0.03,0.3,1.5):
            rr=rounded(own,t,A,groups,step);assert np.all(rr<=q2+1e-8);rnd[typ][f'{mode}/{step}']=rr.tolist()
        # Each sampled buyer knows own observations and type; seller doesn't. Z drawn independent.
        xx=allown[:,[uid.index(i) for i in ids]]; w=[]; err=0
        for start in range(0,N,300):
            a=conditional(xx[start:start+300],t,A,groups,64);b=conditional(xx[start:start+300],t,A,groups,128);err=max(err,float(np.max(abs(a-b))));w.extend(b[np.arange(len(b)),zdraw[start:start+len(b)]])
        sample[typ][mode]=np.array(w);print(typ,mode,'fixture',q2,'sim mean',np.mean(w),'GH max diff',err)
        assert err<0.025
    assert np.mean(fixture[typ]['none'])<=np.mean(fixture[typ]['submitted_count'])+1e-10<=np.mean(fixture[typ]['full_provenance'])+2e-10
    for step in (0.03,0.3,1.5):assert np.mean(rnd[typ][f'none/{step}'])<=np.mean(rnd[typ][f'submitted_count/{step}'])+1e-9<=np.mean(rnd[typ][f'full_provenance/{step}'])+2e-9
# Uniform price posted before hidden Z, no private reporting, ordinary report unchanged.
# Type probabilities illustrative; equal L/H first, then optional F. No state-dependent price.
sales=[]; profits=[]
for mix in ([.5,.5,0],[.8,.2,0],[.2,.8,0],[.4,.4,.2]):
    for mode in modes:
        for price in (0.5,1,2,3,4,5,6):
            prob=sum(mix[j]*np.mean(sample[typ][mode]>=price-1e-10) for j,typ in enumerate(types));sales.append(dict(mix=mix,mode=mode,p=price,prob=prob,revenue=price*prob))
        # Declared finite grid, not continuous optimum; price=0 is allowed but no revenue.
        cand=[]
        for price in np.arange(0.0,7.0001,.05):
            prob=sum(mix[j]*np.mean(sample[typ][mode]>=price-1e-10) for j,typ in enumerate(types));cand.append((price*prob,float(price),prob))
        r,p,prob=max(cand);profits.append(dict(mix=mix,mode=mode,p=p,prob=prob,revenue=r))
# Loss under naive evaluation from D only: evaluator pretends I=D (h=2) and exact deduction.
# Compare estimates on same type-independent public state, not assertion of seller belief.
naive=[K(len(D),len(R-D)) for R in worlds]
res={'fixture_sql':rows,'bounds':bounds,'naive_D_only':naive,'fixture_actual':fixture,'rounded_sum':rnd,'sim_N_per_type':N,'sim_mean':{typ:{m:float(w.mean()) for m,w in v.items()} for typ,v in sample.items()},'sales':sales,'grid_opt':profits}
(P/'results.json').write_text(json.dumps(res,indent=2));
for name,data in [('sql_states',rows),('sales',sales),('bounds',bounds),('grid_opt',profits)]:
    with (P/(name+'.csv')).open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(data[0]));writer.writeheader();writer.writerows(data)
print('bounds',bounds); print('naive',naive);print('fixture actual',fixture);print('rounded',rnd);print('grid_opt',profits); print('sales equal', [r for r in sales if r['mix']==[.5,.5,0]])
