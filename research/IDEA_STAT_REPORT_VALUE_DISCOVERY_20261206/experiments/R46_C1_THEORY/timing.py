"""R46. Exact partitions, numerical conditional variances. Run from any directory."""
from pathlib import Path
import csv, itertools, math, sqlite3
import numpy as np
from scipy.integrate import quad

here=Path(__file__).resolve().parent
base=here.parent/'R44_C1_PARTIAL_INFO'
db=sqlite3.connect(':memory:')
for name,schema in [('cost_obs','source,shipment_token,cost real'),('shipment','shipment_id,region integer,units real'),('crosswalk','source,shipment_token,shipment_id')]:
    db.execute(f'create table {name}({schema})')
    with (base/(name+'.csv')).open() as f:
        r=csv.reader(f); next(r);db.executemany(f'insert into {name} values(?,?,?)',(row for row in r if row))
db.executescript("create table selected_map(shipment_id text primary key);create table submitted(shipment_id text);")
sql=(base/'queries.sql').read_text().split(';')[0]
own=dict(db.execute("select distinct shipment_id,cost-100 from crosswalk join cost_obs using(shipment_token) where cost_obs.source='A'"))
assert set(own)==set('a'+str(i) for i in range(5))
m=sum(own.values())/6
states=['e1 e2 e3','e1 e2 a3','e1 e2 a4','e1 a3 a4']
t=[];b=[]
for keys in states:
    db.execute("delete from selected_map")
    db.executemany('insert into selected_map values(?)',[(x,) for x in keys.split()+['f'+str(i) for i in range(6)]])
    db.execute('delete from submitted')
    before=db.execute(sql).fetchall()
    db.executemany('insert into submitted values(?)',[('a3',),('a4',)])
    after=db.execute(sql).fetchall()
    assert before[1]==after[1] and after[0][1]==3
    t.append(before[0][1]); b.append(sum(own.get(i,0) for i in keys.split()))
    assert abs(after[0][2]-before[0][2]-100*(3-t[-1])-b[-1])<1e-10
assert t==[3,2,2,1]
K=[120*(1/6-1/(6+n)) for n in t]
def partitions(s):
    if not s:
        yield ();return
    for P in partitions(s[1:]):
        yield ((s[0],),)+P
        for i in range(len(P)):
            yield P[:i]+((s[0],)+P[i],)+P[i+1:]
def name(P):
    return '|'.join(''.join(map(str,g)) for g in P)
def save(file,rows):
    with (here/file).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def value(group):
    # Alternative integrals: squared posterior update and lost between-state variance.
    g=list(group); n=np.array(t)[g]; means=np.array(b)[g]+m*n; sd=(n+n*n/6)**.5
    def integrand(y,kind):
        p=np.exp(-.5*((y-means)/sd)**2)/sd/math.sqrt(2*math.pi)/len(g)
        change=(y-means)/(6+n)
        if p.sum()==0:return 0
        gain=(p@change)**2/p.sum()
        return 120*(gain if kind==0 else p@(change**2)-gain)
    res=[quad(integrand,-50,50,args=(j,),epsabs=2e-11,epsrel=2e-11,limit=300) for j in (0,1)]
    full=sum(K[i] for i in g)/len(g)
    assert abs(res[0][0]+res[1][0]-full)<1e-9
    return dict(cell=name([group]),W=res[0][0],oracle=full,loss=res[1][0],quad_error=max(x[1] for x in res))
U=tuple(range(4))
cells={g:value(g) for k in range(1,5) for g in itertools.combinations(U,k)}
save('gaussian_cells.csv',list(cells.values()))
out=[]
for A in partitions(U):
    for B in itertools.product(*(list(partitions(g)) for g in A)):
        w=[sum(len(h)*cells[h]['W'] for h in P)/len(g) for g,P in zip(A,B)]
        oracle=[sum(K[i] for i in g)/len(g) for g in A]
        for p in [3,4,5.5]:
            for d in [0,0.5,1]:
                q=p-d
                def surplus(values):
                    return sum(len(g)*max(0,x-q) for g,x in zip(A,values))/4
                B0=sum(max(0,x-p) for x in K)/4
                full=sum(max(0,x-q) for x in K)/4
                buy=sum(len(g) for g,x in zip(A,w) if x>=q-1e-10)/4
                cost=1; cash=max(0,cost+B0-surplus(w))
                choice=full-surplus(oracle);use=surplus(oracle)-surplus(w)
                assert min(choice,use)>-1e-9
                out.append(dict(p=p,d=d,prebuy=name(A),paid='/'.join(name(P) for P in B),
                    k=len(A),l=max(map(len,B)),W=sum(len(g)*x for g,x in zip(A,w))/4,
                    buy=buy,B0=B0,B1=surplus(w),choice_loss=choice,use_loss=use,
                    cash=cash,net_A=q*buy-cash,participate_at_1_2=int(cash<=1.2+1e-10)))
assert len(out)==60*9
save('timing_raw.csv',out)
front=[]
for p,d,k,l in itertools.product([3,4,5.5],[0,0.5,1],range(1,5),range(1,5)):
    R=[r for r in out if r['p']==p and r['d']==d and r['k']<=k and r['l']<=l]
    for goal in ['min_cash','max_net_A']:
        key=lambda r: (round(r['cash'] if goal=='min_cash' else -r['net_A'],9),round(-r['net_A'] if goal=='min_cash' else r['cash'],9),r['k']+r['l'])
        best=min(R,key=key)
        if p==4 and d==0 and goal=='min_cash':
            assert (abs(best['cash']-1)<1e-8)==(k>=1+math.ceil(3/l))
        front.append(dict(limit_buy=k,limit_paid=l,goal=goal,**best))
save('frontier.csv',front)
print(len(out),'policies with price parameters',len(front),'frontier rows',max(v['quad_error'] for v in cells.values()))
for r in front:
    if r['p']==4 and not r['d'] and r['limit_buy'] in (1,2,3,4) and r['limit_paid'] in (1,2,3,4) and r['goal']=='min_cash':
        print(*(r[k] for k in ['limit_buy','limit_paid','prebuy','paid','cash','buy','net_A']))
