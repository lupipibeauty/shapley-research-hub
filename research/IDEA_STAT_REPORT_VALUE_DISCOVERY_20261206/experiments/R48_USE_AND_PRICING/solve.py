"""R48. Run from this directory with scipy and numpy. No random sampling."""
from pathlib import Path
from itertools import combinations,product
from math import exp,sqrt,pi,erf
from functools import lru_cache
import csv, sqlite3, json, sys
import numpy as np
import scipy
from scipy.integrate import quad
from scipy.optimize import brentq,minimize_scalar
from scipy.special import roots_legendre

root=Path(__file__).resolve().parent
def save(name,rows):
    with (root/(name+'.csv')).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def powers(i):
    return [frozenset(x) for j in range(len(i)+1) for x in combinations(sorted(i),j)]
def tag(s):return '+'.join(sorted(s)) or '-'
S=frozenset(['a3','a4']); U=S|{'a1','a2'}
sets={'L':U|{'a0'},'H':S|{'a0'}}
b=6/7; H=5+b; prior=.6; c=.25
sql=(root.parent/'R42_C1_SQL/report.sql').read_text()
db=sqlite3.connect(':memory:')
db.executescript('''create table cost_obs(source,shipment_token,cost real);
create table crosswalk(source,shipment_token,shipment_id);
create table shipment(shipment_id,region integer,units real);
create table region(region integer,population_weight real);
create table active_sources(source);
insert into active_sources values('A'),('D0'),('K0'),('C');''')
for tn in ['cost_obs','crosswalk','shipment','region']:
    with (root.parent/'R44_C1_PARTIAL_INFO'/(tn+'.csv')).open() as file:
        r=csv.reader(file);n=len(next(r))
        db.executemany('insert into '+tn+' values ('+','.join('?'*n)+')',(x for x in r if x))
db.executescript('create table raw as select * from cost_obs;create table km as select * from crosswalk;')
fees=dict(db.execute("select substr(shipment_token,9),cost from raw"))
q0=abs(fees['a3']-fees['a4'])
sqlrows=[]; numbers={}
for z,D in product(sorted(S),powers(sets['L'])):
    valid={z,'e1','e2','a1','a2'}|{'f'+str(i) for i in range(6)}
    db.executescript("delete from crosswalk;delete from cost_obs;insert into cost_obs select * from raw where source='D0';")
    db.executemany("insert into crosswalk select * from km where shipment_id=? and source in ('C','K0')",[(i,) for i in sorted(valid)])
    db.executemany("insert into cost_obs select * from raw where source='A' and shipment_token=?", [('invoice_'+i,) for i in sorted(D)])
    rr=db.execute(sql).fetchall()
    rows={'e1','e2'}|(valid&D)
    n=len(rows);numbers[z,D]=n
    assert rr[0][1]==n and rr[1][1]==6 and rr[2][1]==6+n
    assert abs(rr[0][2]-sum(fees[i] for i in rows))<1e-9
    assert abs(rr[2][4]-(rr[0][4]+rr[1][4])/2)<1e-9
    sqlrows.append(dict(z=z,D=tag(D),R1=tag(rows),n=n,total=rr[0][2],regional1=rr[0][4],
                        regional2=rr[1][4],national=rr[2][4]))
for D in (S,U,U-{'a4'},U-{'a3'}):
    for z in S:
        n=numbers[z,D]
        assert int(z in D)==int(n in (3,5))
        if n==4:assert U-S<=D and z not in D
save('sql',sqlrows)

# A's conditional value when the two possible known shifts differ by q.
# eps = mistake rate of a symmetric cue about the matched row.
@lru_cache(None)
def loss(q,eps=.5):
    if eps==0 or q==0:return 0.
    t=q/(2*sqrt(8/3))
    def f(y):
        a=(1-eps)*exp(-.5*(y-t)**2);e=eps*exp(-.5*(y+t)**2)
        return a*e/(a+e)/sqrt(2*pi) if a+e else 0.
    return 120*q*q/64*quad(f,-14,14,epsabs=1e-13,epsrel=1e-12)[0]
def direct(q,eps):
    t=q/(2*sqrt(8/3))
    def f(y):
        a=(1-eps)*exp(-.5*(y-t)**2);e=eps*exp(-.5*(y+t)**2)
        return 5*(a*(y-t)+e*(y+t))**2/(a+e)/sqrt(2*pi) if a+e else 0.
    return quad(f,-18,18,epsabs=1e-12)[0]
cues=[]
for q,eps in product([0.,.5,1.,2.,3.,q0,5.,6.,8.,10.],[0,.05,.1,.2,.3,.4,.5]):
    d=loss(q,eps);v=direct(q,eps)
    assert abs(v+d-5)<1e-9
    cues.append(dict(q=q,error=eps,loss=d,posterior_value=v,A_value=b+v,full_net_threshold=v))
save('inference',cues)
d0=loss(q0)
# A market: k is premium per eligible submitted record AFTER cost, G=2k.
# A sales knows q at U and S but not the realized match z. H has value b.
# Each cell is (probability observed by sales, [(conditional prob, L's W at purchase)]).
def cells(mode,d,rho=.5):
    lo=H-d
    if mode=='ordinary':return [(1.,[(1.,lo)])]
    if mode=='exact':return [(1.,[(1.,H)])]
    if mode=='late':return [(1.,[(1.,lo+rho*d)])]
    if mode=='partial':
        # For rho=.70, announce exact eligibility for a .645 share of all reports.
        t=.645
        return [(1.,[(1-t,H-d*(1-rho)/(1-t)),(t,H)])]
    if mode=='private':return [(1.,[(1-rho,lo),(rho,H)])]
    if mode=='public':return [(1-rho,[(1.,lo)]),(rho,[(1.,H)])]
    raise ValueError(mode)
def revenue(p,prob,ws):
    return p*((1-prob)*(p<=b)+prob*sum(a for a,v in ws if v>=p))
def best(ws):
    return max((v for a,v in ws),key=lambda v:(revenue(v,1,ws),-v))
def positive(ws,p):return sum(a*max(0,v-p) for a,v in ws)
def solve(mode,policy,q=q0,k=1.5,rho=.5,eps=.5,locked=b,pr=prior,detail=False):
    d=loss(q,eps); cc=cells(mode,d,rho)
    # targeted: certificate only at U. All other ambiguous bundles ordinary.
    if policy=='target':assert mode=='ordinary'
    target=policy=='target'
    high=[best(w) for a,w in cc]
    gain=[positive(w,b)-positive(w,p) for (a,w),p in zip(cc,high)]
    cut=[max(0.,pr-(1-pr)*b/(revenue(p,1,w)-b)) for (a,w),p in zip(cc,high)]
    threshold=sum(a*f for (a,w),f in zip(cc,gain))
    G=2*k; ys=[0.]*len(cc)
    if policy=='lock':
        gap=max(H-locked,0)-sum(a*positive(w,locked) for a,w in cc)
        R=pr if k>=gap else 0.
    elif G>=threshold-1e-12:
        R=pr;ys=[1.]*len(cc)
    else:
        left=G
        for j in sorted(range(len(cc)),key=lambda t:cut[t]):
            width=cc[j][0]*gain[j]
            if left<width-1e-12:
                R=cut[j];ys[j]=left/width if R>1e-12 else 1.;break
            left-=width;ys[j]=1.
        else:raise ArithmeticError
    if policy!='lock' and R==0:
        ys=[float(revenue(b,pr,w)>=revenue(p,pr,w)-1e-11) for (a,w),p in zip(cc,high)]
    single=pr-R if policy=='lock' else 0.
    pn=np.array([1-R-single,.5*single,R+.5*single])
    if not detail:return pn
    mu=(pr-R)/(1-R) if policy!='lock' else 0.
    fields=[];stats=dict(Asales=0.,Abuy=0.,Ause=0.,Aoption=0.,paid=0.,Aprofit=0.,missed_use=0.)
    for typ,allowed in sets.items():
        mass=pr if typ=='L' else 1-pr
        for D in powers(allowed):
            prob=(float(D==S) if typ=='H' else
                  R/pr if D==U else (1-R/pr) if D==(frozenset(['a1','a2','a3']) if policy=='lock' else S) else 0.)
            states=cc if S<=D and not (target and D==U) else cells('exact',d)
            sales=buys=opt=use=gross=0.
            for j,(a,w) in enumerate(states):
                W=w if typ=='L' else [(1.,b)]
                hi=best(w)
                y=ys[j] if D==S else 0.
                prices=[(1.,locked)] if policy=='lock' else [(y,b),(1-y,hi)]
                if policy!='lock':
                    post=mu if D==S else 1.
                    top=max(revenue(v,post,w) for v in [b]+[v for _,v in w])
                    assert all(not t or abs(revenue(p,post,w)-top)<1e-9 for t,p in prices),(post,w,y,mode)
                for t,p in prices:
                    for weight,v in W:
                        f=a*t*weight;gross+=f*v
                        if v>=p-1e-12:
                            sales+=f*p;buys+=f;opt+=f*(v-p);use+=f*v
            net=k*len(D&U)-c*int('a0' in D)
            fields.append(dict(mode=mode,policy=policy,k=k,rho=rho,eps=eps,pfix=locked,type=typ,D=tag(D),
                               prob=prob,gross_value=gross,option=opt,net=net,utility=opt+net))
            for fld,val in zip(stats,[sales,buys,use,opt,len(D&U),opt+net,(H if typ=='L' else b)-use]):
                stats[fld]+=mass*prob*val
        ff=[v for v in fields if v['type']==typ];vmax=max(v['utility'] for v in ff)
        assert abs(sum(r['prob'] for r in ff)-1)<1e-9
        for row in ff:
            row['regret']=vmax-row['utility']
            assert not row['prob'] or abs(row['regret'])<1e-9,row
    assert abs(stats['Ause']-stats['Asales']-stats['Aoption'])<1e-10
    return dict(mode=mode,policy=policy,q=q,k=k,rho=rho,eps=eps,pfix=locked,loss=d,
                gap_full=threshold if policy!='lock' else max(0,gap)*2,
                R=R,cond_full=R/pr,single=single,postS=mu,low_prob='+'.join(map(str,ys)),
                p3=pn[0],p4=pn[1],p5=pn[2],mean_n=pn@[3,4,5],
                potential_L=b+5-(0 if target else d*(1-single/pr)*(1 if mode=='ordinary' else 0 if mode=='exact' else 1-rho)),
                **stats,payout=(k+c)*stats['paid']),fields
M=[];dev=[]
def record(*args,**kwargs):
    row,f=solve(*args,detail=True,**kwargs)
    M.append(row);dev.extend(f)
for mode,pol in product(('ordinary','exact','late','private','public'),('lock','reuse')):
    record(mode,pol)
record('ordinary','target')
for mode,pfix in product(['ordinary','exact','late','private','public'],[b+1,H-1,H]):
    record(mode,'lock',locked=pfix)
for mode,k in product(['ordinary','exact'],[.25,.5,1.,1.25,1.75,2.,2.45,2.55]):
    record(mode,'reuse',k=k)
for mode in ['late','private','public','partial']:
    record(mode,'reuse',rho=.7)
    record(mode,'lock',rho=.7)
save('market',M);save('deviations',dev)
for row in M[:11]:
    print(row['mode'],row['policy'],*[round(row[k],6) for k in ['R','mean_n','Ause','Aoption','Asales','payout','gap_full']])
# Whole-population check: q=|a3-a4| ~ |N(0,2)|. Conditioning on selected n
# changes the noise distribution for B. Integrate the posterior rather than plugging E[n] into W.
def breaks(levels):
    cut={0.,12.}
    for v in levels:
        if not 0<v<5:continue
        grid=np.arange(0,12.01,.05)
        for lo,hi in zip(grid,grid[1:]):
            if (loss(lo)-v)*(loss(hi)-v)<0:
                cut.add(brentq(lambda x:loss(x)-v,lo,hi,xtol=1e-14))
    return sorted(cut)
# union of k, 5-G, (5-G)/(1-rho), H*(1-rho), and used small-rate controls
modes=[(m,p,1.5) for m,p in product(('ordinary','exact','late','private','public'),('lock','reuse'))]+[
    ('ordinary','target',1.5),('ordinary','reuse',.5),('exact','reuse',.5)]
modes=[(*r,.5) for r in modes]+[(m,'reuse',1.5,.7) for m in ['late','private','public','partial']]+[('ordinary','reuse',2.2,.5),('exact','reuse',2.2,.5)]
knots=breaks([1.5,2.,4.,H/2,H*.3,2*.355/.3,.6])
# G=3>2.5 => in public treatment with rho=.5 only upper cut can bind in the mixed region.
# All solutions here have positive mixing cutoffs. High prices are selected
# off-path for common subbundles, except S where posterior follows Bayes' rule.
def gauss(lo,hi,N):
    v,w=roots_legendre(N)
    return lo+(v+1)*(hi-lo)/2,w*(hi-lo)/2
def b_value(n,q,weights,ny):
    if n==4:
        # The selected member of the ambiguous pair was NOT matched.
        # Only e1,e2,a1,a2 are in the sum. Selection on q is ancillary here.
        return 30*(.5-1/6)+20/3,0.
    assert n in (3,5)
    # theta minus B's mean has variance 1/2. E has noise variance n-.5 given q.
    # sigma signs are equally likely. beta maps residual to posterior mean change.
    var=n**2/2+n-.5;beta=n/(2*var)
    y,w=gauss(-11*sqrt(var),11*sqrt(var),ny)
    y=y[:,None];sh=np.r_[q/2,-q/2][None,:];ww=np.tile(weights/2,2)
    lik=np.exp(-.5*(y-sh)**2/var)/sqrt(2*pi*var)*ww
    fy=np.sum(lik,axis=1);shift=np.sum(lik*sh,axis=1)/fy
    shiftvar=np.sum(lik*(sh-shift[:,None])**2,axis=1)/fy
    postvar=.5-(n/2)**2/var+beta**2*shiftvar
    ev=w*fy;assert abs(ev.sum()-1)<1e-10
    # Total variance identity also checks the mean update.
    assert abs(ev@(postvar+beta**2*(y[:,0]-shift)**2)-.5)<1e-10
    nat=30*(.5-ev@postvar)+20/3
    # Adaptive integration also checks the non-linear exercise decision.
    def extra(y):
        a=sh[0];f=ww*np.exp(-.5*(y-a)**2/var)/sqrt(2*pi*var)
        density=f.sum();center=(f@a)/density
        post=.5-(n/2)**2/var+beta**2*(f@(a-center)**2)/density
        return 120*density*max(0,1/6-post)
    spread=2*quad(extra,0,11*sqrt(var),points=np.linspace(0,11*sqrt(var),45)[1:-1],
                  epsabs=1e-12,epsrel=1e-11,limit=400)[0]
    return nat,spread
def population(N):
    x,w=zip(*(gauss(a,d,N) for a,d in zip(knots,knots[1:])))
    x=np.concatenate(x);w=np.concatenate(w)*np.exp(-x*x/4)/sqrt(pi)
    assert abs(w.sum()-1)<1e-11
    pop=[];B=[]
    for mode,pol,k,rho in modes:
        rows=[];pn=[]
        for q in x:
            s=solve(mode,pol,q,k,rho)
            row,_=solve(mode,pol,q,k,rho,detail=True)
            pn.append(s);rows.append(row)
        pn=np.array(pn)
        masses=w@pn
        vals={key:w@np.array([r[key] for r in rows]) for key in
              ['R','single','paid','payout','mean_n','Ause','Aoption','Asales','Abuy','Aprofit','potential_L']}
        assert abs(masses.sum()-1)<1e-10
        WB=Bbuy=Buse=0.
        for j,mass in enumerate(masses):
            if mass<1e-14:continue
            n=3+j;tw=w*pn[:,j]/mass
            nat,spr=b_value(n,x,tw,4*N)
            tot=nat+spr
            B.append(dict(mode=mode,policy=pol,k=k,rho=rho,n=n,mass=mass,qmean=tw@x,q2=tw@(x*x),national=nat,spread=spr,
                          total=tot,buy=int(tot>=18)))
            WB+=mass*tot;Bbuy+=mass*(tot>=18);Buse+=mass*tot*(tot>=18)
        gain=vals['Ause']+Buse-c*vals['paid']
        profit=vals['Asales']+18*Bbuy-vals['payout']
        assert abs(gain-(profit+vals['Aprofit']+Buse-18*Bbuy))<1e-8
        pop.append(dict(mode=mode,policy=pol,k=k,rho=rho,**vals,full_L=vals['R']/prior,p3=masses[0],p4=masses[1],p5=masses[2],
                        WB=WB,Bbuy=Bbuy,Buse=Buse,profit=profit,welfare=gain))
    return pop,B
pop,B=population(48)
p2,B2=population(72)
def maxdiff(X,Y):
    assert len(X)==len(Y)
    return max(abs(r[k]-s[k]) for r,s in zip(X,Y) for k in r if not isinstance(r[k],str))
err=max(maxdiff(pop,p2),maxdiff(B,B2));assert err<1e-8,err
save('population',p2);save('buyer_B',B2)
print('q0 d0 breaks maximum gap',q0,d0,knots,err)
for row in p2:
    print(row['mode'],row['policy'],row['k'],*[round(row[key],7) for key in ['full_L','mean_n','Ause','WB','Bbuy','profit','welfare']])

# Population crossing for full ordinary vs full exact delivery.
peak=minimize_scalar(lambda q:-loss(q),bounds=(.01,10),method='bounded').x
def interval(v):
    if v>=loss(peak):return peak,peak
    if v<=0:return 0.,12.
    return brentq(lambda q:loss(q)-v,0.,peak),brentq(lambda q:loss(q)-v,peak,24.)
def mass(pair):return erf(pair[1]/2)-erf(pair[0]/2)
def share(k,N=48):
    if k>=2.5:return 1.
    l,u=interval(5-2*k)
    v=0.
    for low,high in [(0,l),(min(u,12.),12)]:
        if low==high:continue
        q,w=gauss(low,high,N)
        v+=sum(weight*exp(-x*x/4)/sqrt(pi)/(5-loss(x)) for x,weight in zip(q,w))
    return 1-v*b*(1-prior)/prior
exact_flow=1-b*(1-prior)/(5*prior)
def cross(N):
    return brentq(lambda k:share(k,N)-exact_flow,1.31,2.49)
kstar=cross(48)
assert abs(kstar-cross(72))<1e-9
front=[]
for k in sorted(set([j/40 for j in range(1,111)]+[kstar])):
    lo,up=interval(5-2*k)
    harm=mass((lo,up)) if k<2.5 else 0.
    lock=1-mass(interval(k))
    rate=share(k)
    fixed=exact_flow if k<2.5 else 1.
    front.append(dict(k=k,ordinary_lock=lock,exact_lock=1,ordinary_reuse=rate,exact_reuse=fixed,
                      change_reuse=fixed-rate,interaction=fixed-rate-(1-lock),
                      hurt_share=harm,q_low=lo,q_high=up))
save('phase',front)
for r in p2:
    if r['mode']=='ordinary' and r['policy']=='reuse':assert abs(share(r['k'])-r['full_L'])<1e-9
# Smallest possible premium using arbitrary private eligibility signals.
# A prior at rho has conditional values in [low,H]. Candidate seller revenue a
# is sustainable iff a>=low and a*(1+log(H/a))>=vbar, using the buyer-friendly tie.
from math import log
design=[]
for rho in [j/100 for j in range(1,100)]:
    low=H-d0;avg=low+rho*d0
    floor=max(low,brentq(lambda a:a*(1+log(H/a))-avg,.01,H))
    weight=(avg-floor)/(floor*log(H/floor))
    assert -1e-10<=weight<=1+1e-10
    tv=min(rho,1-sqrt((H-avg)/H))
    # maximal probability of confirming the good case with a second, pooled message,
    # keeping the low price optimal. At equality use the lower price.
    low2=H-(H-avg)/(1-tv)
    assert low2>=tv*H-1e-9 and low2>=floor-1e-9
    for p in np.linspace(low,H,301):
        sell=p if p<=floor else weight*floor
        assert sell<=floor+1e-9
    design.append(dict(rho=rho,late=avg-b,public=avg-b,private_full=low-b if low>=rho*H else avg-b,
                      max_confirm=tv,binary_min=low2-b,any_private_min=floor-b,mix_weight=weight))
save('design',design)
# Policy reversals at constant physical product and robustness checks.
assert M[0]['single']==prior and M[2]['R']==prior and M[1]['R']==prior and M[3]['R']<prior
assert M[6]['R']==M[8]['R']==prior and M[7]['R']==prior and M[9]['R']<prior
info={'python':sys.version.split()[0],'numpy':np.__version__,'scipy':scipy.__version__,
      'q_fixture':q0,'d_fixture':d0,'cue_check_maxdiff':max(abs(r['posterior_value']+r['loss']-5) for r in cues),
      'q_peak_numeric':float(peak),'d_peak_numeric':float(loss(peak)),
      'kstar':kstar,'interval_k15':interval(2.),'hurt_k15':mass(interval(2.)),
      'sql':len(sqlrows),'market':len(M),'deviations':len(dev),'population':len(p2),'population_knots':knots,
      'max_grid_diff':float(err),'positive_action_maxregret':max(r['regret'] for r in dev if r['prob']>0)}
(root/'checks.json').write_text(json.dumps(info,indent=2)+'\n')
print(info)
# Exact delivery, full-sale benchmark vs. profitable feasible deviations.
# g is the net incremental bonus, separate from reimbursement at cost.
# For a full-supply limit with S and U, epsilon premia implement strict actions.
bench=[]
for name,R,payA,gS,gU,servedH,servedL in [
    ('locked_low',prior,b,0.,0.,1.,1.),
    ('locked_high',prior,prior*H,0.,0.,0.,1.),
    ('reuse_full_bonus',prior,prior*H+(1-prior)*b,0.,5.,1.,1.),
    ('reuse_full_linear',prior,prior*H+(1-prior)*b,5.,10.,1.,1.),
    ('reuse_partial_limit',prior*exact_flow,prior*H,0.,0.,0.,1.)]:
    npaid=2+2*R
    payout=npaid*c+(1-R)*gS+R*gU
    profit=payA+18*R-payout
    useA=prior*H*servedL+(1-prior)*b*servedH
    benefitB=R*(15-30/7+20/3+120*(1/6-1/7))
    welfare=useA+benefitB-c*npaid
    bench.append(dict(contract=name,R=R,A_sales=payA,H_buy=servedH,L_buy=servedL,transfer=payout,
                      profit=profit,welfare=welfare,A_net=useA-payA+payout-c*npaid))
assert abs(bench[0]['profit']-bench[2]['profit'])<1e-10
assert bench[4]['profit']>bench[2]['profit'] and bench[4]['welfare']<bench[2]['welfare']
save('contracts',bench)
