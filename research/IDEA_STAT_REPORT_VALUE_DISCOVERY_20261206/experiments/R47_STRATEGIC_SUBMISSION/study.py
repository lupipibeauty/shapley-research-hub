"""R47. Run with stock Python. All values and posterior checks use fractions."""
import csv,sqlite3,itertools,json
from pathlib import Path
from fractions import Fraction as F
root=Path(__file__).resolve().parent
def save(name,rows):
    with (root/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def powerset(X):
    return [frozenset(s) for n in range(len(X)+1) for s in itertools.combinations(sorted(X),n)]
def ids(X):return '+'.join(sorted(X)) or 'empty'
old=root.parent/'R44_C1_PARTIAL_INFO'
sql=(root.parent/'R42_C1_SQL/report.sql').read_text()
con=sqlite3.connect(':memory:')
con.executescript('''create table cost_obs(source,shipment_token,cost real);
create table crosswalk(source,shipment_token,shipment_id);
create table shipment(shipment_id,region integer,units real);
create table region(region integer,population_weight real);
create table active_sources(source);''')
for tab in ('cost_obs','crosswalk','shipment','region'):
    with (old/(tab+'.csv')).open() as f:
        r=csv.reader(f);n=len(next(r));con.executemany(f"insert into {tab} values ({','.join('?' for _ in range(n))})",(x for x in r if x))
con.executescript('''create table raw as select * from cost_obs;
create table maps as select * from crosswalk;
insert into active_sources values('D0'),('A'),('K0'),('C');''')
assert con.execute('select count(*) from raw').fetchone()[0]==18
T={'L':set('a0 a1 a2 a3 a4'.split()),'H':set('a0 a3 a4 e1 e2'.split()),
   'F':set('a0 a1 a2 a3 a4 e1 e2 e3'.split()),'H4':set('a0 a3 e1 e2'.split()),
   'H5':set('a0 a3 e1 e2 b1'.split())}
A=T['L']
auth={i:A&t for i,t in T.items()}
base=set(['a0','e1'])
q={'missing':base|{'a1'},'minus_e3':A|{'e1','e2'},'full':A|{'e1','e2','e3'}}
for j,z in enumerate(('e1 e2 e3','a3 e1 e2','a4 e1 e2','a3 a4 e1')):
    q['R44_'+str(j)]=set(z.split())
def wa(i,t,b=F(6,7)):
    h=1+len(T[i])
    return F(120*t,h*(h+t))+b
def wb(n):return F(30*n,2*(2+n))+F(20,3)
def sql_book():
    ans={};rows=[]
    for key,allow in q.items():
        con.execute('delete from crosswalk')
        con.executemany('insert into crosswalk select * from maps where shipment_id=? and source in ("K0","C")',[(x,) for x in sorted(allow|{'f'+str(i) for i in range(6)})])
        for D in powerset(A):
            con.executescript("delete from cost_obs;insert into cost_obs select * from raw where source='D0';")
            con.executemany("insert into cost_obs select * from raw where source='A' and shipment_token=?", [('invoice_'+i,) for i in sorted(D)])
            rr=con.execute(sql).fetchall()
            E={x[0] for x in con.execute('select distinct shipment_id from cost_obs join crosswalk using(shipment_token) join shipment using(shipment_id) where region=0')}
            assert E==allow&({'a0','e1','e2','e3'}|D)
            M=(D&allow)-{'a0'}
            n=len(E);assert rr[0][1]==n and rr[1][1]==6 and rr[2][1]==n+6
            assert abs(rr[2][4]-(rr[0][4]+rr[1][4])/2)<1e-9
            assert abs(rr[2][2]-rr[0][2]-rr[1][2])<1e-9
            for i in T:
                if not D<=auth[i]:continue
                t=len(E-T[i]);v=wa(i,t)
                ans[key,i,D]=(v,wb(n),len(M),n)
                rows.append(dict(Q=key,type=i,I=ids(T[i]),D=ids(D),used_A=ids(M),report_R1=ids(E),n1=n,n2=6,
                                 sum1=rr[0][2],sum2=rr[1][2],mean1=rr[0][4],mean2=rr[1][4],national=rr[2][4],
                                 total=rr[2][2],tA=t,local_A=wa(i,t,0),joint_A=v,B=wb(n)))
    for key,i,D in ans:
        assert ans[key,i,D][0]==ans[key,i,frozenset()][0]
    save('subsets.csv',rows)
    return ans
book=sql_book()
pi=F(3,5);cost=F(1,4);unit=F(1,2);pb=18
def setup(j,z):
    key=['minus_e3','full'][z]
    S=frozenset((auth[j]-{'a0'}));U=frozenset(A-{'a0'})
    h=book[key,'L',U][0];l=book[key,j,S][0]
    assert h>l>0
    assert book[key,'L',S][0]==h
    return key,S,U,h,l
def release(h,l,p=pi):
    return max(F(0),p-(1-p)*l/(h-l))
def stats(j,z,R):
    _,S,U,h,l=setup(j,z);n=3+z+len(S);m=len(U-S)
    W=(1-R)*wb(n)+R*wb(n+m)
    buy=(1-R)*(wb(n)>=pb)+R*(wb(n+m)>=pb)
    return len(S)+m*R,n+m*R,W,buy
def check(j,zs,probs,R,xs,r,mode):
    # xs = probability of the low price after submitting exactly S.
    _,S,U,_,_=setup(j,0)
    m=len(U-S); g=m*(r-cost)
    for z,x in zip(zs,xs):
        key,_,_,h,l=setup(j,z)
        if mode=='reuse':
            mu=(pi-R)/(1-R)
            assert (not x or l>=mu*h) and (x==1 or l<=mu*h)
        if mode=='lock':
            assert (x==1 and l>=pi*h) or (x==0 and l<=pi*h)
    # Same pricing kernel for every history. Any D with a unique ID implies L.
    # Other off-path common D are assigned L with probability one under reuse.
    rows=[]
    for i in ['L',j]:
        vals={}
        for D in powerset(auth[i]):
            s=F(0)
            for z,pr,x in zip(zs,probs,xs):
                key,_,_,h,l=setup(j,z)
                v,b,k,n=book[key,i,D]
                xl=x if mode=='lock' or D==S else F(0)
                s+=pr*(r*k-cost*len(D)+xl*max(v-l,0)+(1-xl)*max(v-h,0))
            vals[D]=s
        top=max(vals.values())
        if i==j or R<pi:assert vals[S]==top
        if i=='L' and R>0:assert vals[U]==top
        for D,s in vals.items():
            prob=(F(1) if i==j else 1-R/pi) if D==S else R/pi if D==U else F(0)
            assert not prob or s==top
            rows.append(dict(type=i,D=ids(D),prob=prob,utility=s,regret=top-s))
    return rows
def solve(j,z,r=unit,mode='reuse'):
    key,S,U,h,l=setup(j,z);m=len(U-S);g=m*(r-cost);d=h-l
    assert 0<g<d
    if mode=='reuse':
        R=release(h,l);x=g/d if R else F(1)
    else:
        R=pi;x=F(int(l>=pi*h))
    dev=check(j,[z],[F(1)],R,[x],r,mode)
    M,n,w,buy=stats(j,z,R)
    salesA=max(l,pi*h)
    priceHprob=1-x
    realized=(R*h+(1-R)*x*l+(pi-R)*(1-x)*h if mode=='reuse' else x*l+(1-x)*pi*h)
    assert realized==salesA
    return dict(model=j,Q=key,policy=mode,h=h,l=l,delta=d,shared=ids(S),exclusive=ids(U-S),
                R=R,share_L_full=R/pi,posterior_L_common=(pi-R)/(1-R),p_low=x,
                A_buys=pi+(1-pi)*x,A_sales=salesA,paid_records=M,expected_n=n,expected_WB=w,
                B_buys=buy,B_rev=pb*buy,profit=salesA+pb*buy-r*M,
                profit_B_flexible=salesA+w-r*M),dev
market=[];devs=[]
for j,z,mode in itertools.product(['H','H4','H5'],range(2),['lock','reuse']):
    row,deviations=solve(j,z,mode=mode)
    market.append(row)
    devs.extend(dict(model=j,Q=row['Q'],policy=mode,**v) for v in deviations)
save('market.csv',market);save('deviations.csv',devs)
print('market',len(book),len(devs))
for r in market: print(r['model'],r['Q'],r['policy'],*[round(float(r[k]),5) for k in ('R','expected_n','expected_WB','B_buys','profit','profit_B_flexible')])
# Hold the posterior pricing game fixed. Reveal key availability at t1 vs t3.
early=[];earlydev=[]
for j,r in [('H4',F(1,2)),('H4',F(3,4)),('H',F(1,2)),('H',F(3,4)),('H',F(5,4))]:
    _,S,U,h0,l0=setup(j,0)
    _,_,_,h1,l1=setup(j,1)
    d0=h0-l0;d1=h1-l1; R0=release(h0,l0)
    R1=release(h1,l1)
    assert R0>R1>=0
    g=(r-cost)*len(U-S);a=g/d1
    for x in sorted(set([F(i,40) for i in range(41)]+[a])):
        for branch in (['maximum','minimum'] if x==a else ['unique_flow']):
            if x<a or (x==a and branch=='maximum'):
                R=R0;xs=[(g-x*d1)/((1-x)*d0),F(1)]
            else:
                R=R1;xs=[F(0),g/(x*d1) if R1 else F(1)]
            assert all(0<=y<=1 for y in xs)
            D=check(j,[0,1],[1-x,x],R,xs,r,'reuse')
            earlydev.extend(dict(model=j,rate=r,x=x,branch=branch,**z) for z in D)
            sales=net=size=wb_avg=buy=F(0)
            for z,pr,y in zip([0,1],[1-x,x],xs):
                _,_,_,h,l=setup(j,z)
                paid,n,w,b=stats(j,z,R)
                rev=R*h+(1-R)*y*l+(pi-R)*(1-y)*h
                sales+=pr*rev;net+=pr*(rev+b*pb-paid*r)
                size+=pr*n;wb_avg+=pr*w;buy+=pr*b
            assert sales==(1-x)*pi*h0+x*l1+x*R*d1
            assert net==sales-r*len(S)+R*(pb-r*len(U-S))
            early.append(dict(model=j,rate=r,posterior=x,branch=branch,cutoff=a,R=R,x0=xs[0],x1=xs[1],A_sales=sales,n=size,WB=wb_avg,Bbuy=buy,profit=net))
save('early.csv',early);save('early_deviations.csv',earlydev)
stage=[]
for j,r in [('H4',F(1,2)),('H4',F(3,4)),('H',F(1,2)),('H',F(3,4)),('H',F(5,4))]:
    part=[u for u in early if u['model']==j and u['rate']==r and u['branch']!='minimum']
    a=part[0]['cutoff'];mu=F(1,2)
    def mix(low,high,field):
        u=next(i for i in part if i['posterior']==low)
        v=next(i for i in part if i['posterior']==high)
        return u[field] if high==low else ((high-mu)*u[field]+(mu-low)*v[field])/(high-low)
    for name,lo,hi in [('late',mu,mu),('early',0,1),('best',min(mu,a),F(1))]:
        stage.append(dict(model=j,rate=r,policy=name,low=lo,high=hi,**{k:mix(lo,hi,k) for k in ['R','A_sales','n','WB','Bbuy','profit']}))
    assert stage[-1]['profit']==max(mix(i['posterior'],j['posterior'],'profit') for i in part for j in part if i['posterior']<=mu<=j['posterior'])
save('early_opt.csv',stage)
for s in stage:print(s['rate'],s['policy'],float(s['R']),float(s['profit']))
# Re-optimise reward for the incremental exclusive block. Cash for common rows fixed.
contracts=[]
for j,z in itertools.product(['H','H4','H5'],[0,1]):
    key,S,U,h,l=setup(j,z)
    n=3+z+len(S);d=h-l;m=len(U-S);R=release(h,l)
    for regime in ('18','buyer_specific','best_posted'):
        # Net expected sale to B under release frequency s. B knows n before buying.
        def external(s):
            if regime=='18':return pb*((1-s)*(wb(n)>=pb)+s*(wb(n+m)>=pb))
            if regime=='buyer_specific':return wb(n)+s*(wb(n+m)-wb(n))
            return max(wb(n),s*wb(n+m))
        A0=max(l,pi*h)
        def payoff(s,price,extra=0):
            return price+external(s)-len(S)*unit-s*(m*cost+extra)
        none=payoff(0,A0)
        limited=max(none,payoff(R,A0),payoff(pi,l))
        locked=max(none,payoff(pi,A0))
        assert limited<=locked
        if regime!='best_posted':
            v=external(1)-external(0)-m*cost
            assert locked-limited==min((pi-R)*max(0,v),R*d)
        if regime=='best_posted':assert limited==locked==none
        contracts.append(dict(model=j,z=z,Bprice=regime,no_extra=none,partial_limit=payoff(R,A0),full_limit=payoff(pi,l),best_reuse=limited,best_lock=locked,loss=locked-limited))
save('reward_opt.csv',contracts)
# Sweep role and regional task importance holding the incentive gap below both valuation spreads.
sweep=[]
for j,p,b in itertools.product(['H','H4','H5'],[F(i,100) for i in range(1,100)],[F(i,14) for i in range(1,43)]):
    rates=[]
    for z in (0,1):
        _,S,U,h,l=setup(j,z);k=F(6,7)
        rates.append(release(h-k+b,l-k+b,p))
    a0,a1=(stats(j,z,r) for z,r in enumerate(rates))
    sweep.append(dict(model=j,prior=p,b=b,R0=rates[0],R1=rates[1],dn=a1[1]-a0[1],dWB=a1[2]-a0[2],dsale=a1[3]-a0[3]))
totals={}
for j in ('H','H4','H5'):
    a=[r for r in sweep if r['model']==j]
    save('sensitivity_'+j+'.csv',a)
    totals[j]=dict(grid=len(a),fewer=sum(r['dn']<0 for r in a),less_value=sum(r['dWB']<0 for r in a),less_sales=sum(r['dsale']<0 for r in a))
print(totals)
# Worst prior is the kink where the better-key market starts releasing. Check all grid rows.
front=[]
for j in ('H','H4','H5'):
    _,S,U,_,_=setup(j,0);m=len(U-S);n=3+len(S)
    threshold=(wb(n+1)-wb(n))/(wb(n+m)-wb(n))
    for b in [F(0),F(6,7),F(20)]:
        knots=[F(0),F(1)]
        for z in [0,1]:
            _,_,_,h,l=setup(j,z)
            knots.insert(-1,(l-F(6,7)+b)/(h-F(6,7)+b))
        def gain(p):
            ns=[]
            for z,k in enumerate(knots[1:3]):
                rate=max(0,(p-k)/(1-k))
                ns.append(wb(n+z)+rate*(wb(n+z+m)-wb(n+z)))
            return ns[1]-ns[0]
        vals=list(map(gain,knots));u=(knots[2]-knots[1])/(1-knots[1])
        assert (min(vals)<0)==(u>threshold)
        bounds=[]
        for i in range(3):
            if vals[i]*vals[i+1]<0:
                bounds.append(knots[i]-vals[i]*(knots[i+1]-knots[i])/(vals[i+1]-vals[i]))
        front.append(dict(model=j,b=b,m=m,n=n,tau0=knots[1],tau1=knots[2],crowd=u,critical=threshold,
                          worst=min(vals),prior_lo=bounds[0] if bounds else '',prior_hi=bounds[-1] if bounds else ''))
save('boundary.csv',front)
print('bounds',front[4])
# Restore the nearly informed F type in R44. The second-region task gives F positive value.
three=[];three_dev=[]
for j,z,f in itertools.product(['H','H4','H5'],[0,1],[F(1,20),F(1,5)]):
    key,S,U,h,l=setup(j,z);b=book[key,'F',U][0]
    m=len(U-S);g=m*(unit-cost);y=1-pi-f
    left=pi-y*l/(h-l);right=f*b/(h-b)
    R=max(left,right)
    assert 0<R<pi and left!=right and 0<g<h-l
    xs=g/(h-l) if left>right else F(1)
    xu=F(0) if left>right else (h-l-g)/(h-b)
    # best responses for pricing after common and more extensive submission
    def price_test(masses,pr):
        revenues={p:sum(t for t,v in masses if v>=p)*p for p in (b,l,h)}
        assert sum(pr.values())==1 and min(pr.values())>=0
        for price,prob in pr.items():
            assert not prob or revenues[price]==max(revenues.values())
        return max(revenues.values())
    ar=price_test([(pi-R,h),(y,l)],{l:xs,h:1-xs})+price_test([(R,h),(f,b)],{b:xu,h:1-xu})
    for typ in ['L',j,'F']:
        vals={}
        for D in powerset(auth[typ]):
            v,_,k,_=book[key,typ,D]
            # At all other histories place probability one on L.
            val=unit*k-cost*len(D)
            if D==U:val+=xu*max(v-b,0)
            if D==S:val+=xs*max(v-l,0)
            vals[D]=val
        for D,v in vals.items():
            prob=(R/pi if typ=='L' else int(typ=='F')) if D==U else ((1-R/pi if typ=='L' else int(typ==j)) if D==S else 0)
            regret=max(vals.values())-v
            assert not prob or regret==0
            three_dev.append(dict(model=j,z=z,f=f,type=typ,D=ids(D),prob=prob,regret=regret))
    M,n,w,buy=stats(j,z,R+f)
    three.append(dict(model=j,z=z,f=f,common_bound=left,full_bound=right,Lfull_mass=R,
        low_price_S=xs,bottom_price_U=xu,full_mass=R+f,n=n,WB=w,Bbuy=buy,Asales=ar,profit=ar+buy*pb-M*unit))
save('three_types.csv',three);save('three_deviations.csv',three_dev)
print('3 types',len(three_dev))
# Same B also needs to forecast the interregional spread. Outsourcing caps risk.
def spread_gain(n,k):
    return max(F(0),k-F(1,2+n)-F(1,9))
dual=[]
for j in ['H','H4','H5']:
    _,S,U,h,l=setup(j,0)
    _,_,_,h1,l1=setup(j,1)
    n=3+len(S);m=len(U-S)
    for p in [pi,l1/h1]:
        for denom in [6,7,8,9,10]:
            k=F(1,9)+F(1,denom)
            def expect(z,prob,func):
                return (1-prob)*func(n+z)+prob*func(n+z+m)
            for policy in ['reuse','lock']:
                s0,s1=(release(h,l,p),release(h1,l1,p)) if policy=='reuse' else (p,p)
                dN=expect(1,s1,wb)-expect(0,s0,wb)
                opt=lambda t:spread_gain(t,k)
                dS=expect(1,s1,opt)-expect(0,s0,opt)
                for lam in [0,30,60,120,240]:
                    both=lambda t:wb(t)+lam*opt(t)
                    v0,v1=expect(0,s0,both),expect(1,s1,both)
                    bought=lambda t:int(both(t)>=pb)
                    assert v1-v0==dN+lam*dS
                    assert policy!='lock' or v1>=v0
                    dual.append(dict(model=j,prior=p,policy=policy,K=k,weight=lam,dnational=dN,
                        dspread=dS,break_even=-dN/dS if dS<0 and dN>=0 else '',
                        V0=v0,V1=v1,dV=v1-v0,buy0=expect(0,s0,bought),buy1=expect(1,s1,bought)))
save('joint_tasks.csv',dual)
main=[v for v in dual if v['model']=='H' and v['prior']==pi and v['policy']=='reuse' and v['K']==F(17,72)]
assert main[0]['dV']>0>main[3]['dV'] and main[0]['buy0']==main[3]['buy0'] and main[0]['buy1']==main[3]['buy1']
print('same report',main[3])
assert len(three_dev)==832 and len(earlydev)==8216 and len(devs)==448 and len(book)==560
assert totals['H']['less_value']==totals['H5']['less_value']==0
info=dict(physical_subsets=32,subset_type_state=len(book),deviations=len(devs),early_deviations=len(earlydev),
          three_deviations=len(three_dev),joint_tasks=len(dual),sensitivity=totals)
# Joint choice of public experiment and a linear uniform piece rate.
# Include the full-release boundary; these payoffs take the favorable tie or limit.
joint=[];optdev=[]
for j in ('H','H4','H5'):
    _,S,U,h0,l0=setup(j,0)
    _,_,_,h1,l1=setup(j,1)
    d0=h0-l0;d1=h1-l1;R0=release(h0,l0);R1=release(h1,l1)
    m=len(U-S);s=len(S);mu=F(1,2);db=(d0+d1)/2
    assert d0>d1 and R0>R1 and pb-m*cost>d0
    def choices(x):
        base=(1-x)*max(pi*h0,l0)+x*max(pi*h1,l1)-s*cost
        return [(F(0),R1,base+R1*(pb-m*cost)),
                (x*d1,R0,base+R0*(pb-m*cost)-x*d1*(R1+F(s,m))),
                ((1-x)*d0+x*d1,pi,base+pi*(pb-m*cost)-(1-x)*d0*(R0+F(s,m))-x*d1*(R1+F(s,m)))]
    def kernel(x,g):
        bar=(1-x)*d0+x*d1
        if g>=bar: R=pi;xs=[F(1),F(1)]
        elif g>=x*d1: R=R0;xs=[(g-x*d1)/((1-x)*d0),F(1)]
        else: R=R1;xs=[F(0),g/(x*d1) if R1 else F(1)]
        r=cost+g/m
        dev=check(j,[0,1],[1-x,x],R,xs,r,'reuse')
        sales=0
        for z,pr,y in zip([0,1],[1-x,x],xs):
            _,_,_,h,l=setup(j,z)
            sales+=pr*(R*h+(1-R)*y*l+(pi-R)*(1-y)*h)
        return sales-r*(s+R*m)+R*pb,R,dev
    def at(x):
        vals=choices(x)
        for g,R,v in vals:
            if (x==0 and R==R1) or (x==1 and R==R0):continue
            assert kernel(x,g)[0]==v,(j,x,g,R,v,kernel(x,g)[:2])
        return max(vals,key=lambda a:a[2])
    bounds=[F(0),mu*d1,d1,db,d0]
    def opt(g):
        if g<mu*d1:lo,hi=g/d1,F(1)
        elif d1<=g<db:lo,hi=F(0),(d0-g)/(d0-d1)
        else:lo=hi=mu
        return lo,hi
    def evaluate(lo,hi,gl,gh,regime,record=True):
        prob=F(1) if lo==hi else (hi-mu)/(hi-lo)
        v=mass=0
        for x,g,w in [(lo,gl,prob),(hi,gh,1-prob)]:
            if not w:continue
            profit,R,dev=kernel(x,g)
            v+=w*profit;mass+=w*R
            if record:
                optdev.extend(dict(model=j,regime=regime,gl=gl,gh=gh,x=x,**i) for i in dev)
        if record:
            joint.append(dict(model=j,regime=regime,g_low=gl,g_high=gh,x_low=lo,x_high=hi,
                              prob_low=prob,R=mass,profit=v))
        return v
    best=max(evaluate(*opt(g),g,g,'common') for g in bounds)
    late=evaluate(mu,mu,at(mu)[0],at(mu)[0],'late_adjust')
    conditional=evaluate(F(0),F(1),at(F(0))[0],at(F(1))[0],'signal_adjust')
    assert conditional>=best>=late
    for g in sorted(set(bounds+[i*d0/20 for i in range(21)])):
        top=evaluate(*opt(g),g,g,'check',False)
        grid=sorted(set([F(i,12) for i in range(13)]+list(opt(g))))
        assert top<=best
        for x in grid:assert at(x)[2]<=(1-x)*at(F(0))[2]+x*at(F(1))[2]
        vals={x:kernel(x,g)[0] for x in grid}
        assert top==max(vals[x] if x==y else ((y-mu)*vals[x]+(mu-x)*vals[y])/(y-x)
                        for x in grid for y in grid if x<=mu<=y)
save('joint_opt.csv',joint);save('joint_deviations.csv',optdev)
info.update(joint_opt=len(joint),joint_deviations=len(optdev))
(root/'checks.json').write_text(json.dumps(info,indent=2)+'\n')
