import sqlite3, csv, json, itertools, pathlib, random
from fractions import Fraction as F
P=pathlib.Path(__file__).resolve().parent
NAMES=('A','B','C'); MASKS=range(8)
label=lambda m: ''.join(n for i,n in enumerate(NAMES) if m>>i&1) or '-'
rng=random.Random(4213); theta=[rng.gauss(100,1) for _ in range(2)]
spec=[('a0',0,['D0','A'],'K0'),('e1',0,['D0'],'K0'),('e2',0,['D0'],'C'),('e3',0,['D0'],'C'),('a1',0,['A'],'K0'),('a2',0,['A'],'C'),('a3',0,['A'],'C'),('a4',0,['A'],'C'),('b1',0,['B'],'K0')]+[(f'f{i}',1,['D0'],'K0') for i in range(6)]+[('b2',1,['B'],'K0'),('b3',1,['B'],'K0')]
con=sqlite3.connect(':memory:');con.executescript('CREATE TABLE region(region INTEGER PRIMARY KEY,population_weight REAL); CREATE TABLE shipment(shipment_id TEXT PRIMARY KEY,region INTEGER,units REAL); CREATE TABLE cost_obs(source TEXT,shipment_token TEXT,cost REAL); CREATE TABLE crosswalk(source TEXT,shipment_token TEXT,shipment_id TEXT); CREATE TABLE active_sources(source TEXT PRIMARY KEY);')
con.executemany('INSERT INTO region VALUES (?,?)',[(0,.5),(1,.5)])
own=[set(),set()]; allcost={}
for key,g,srcs,mp in spec:
    v=rng.gauss(theta[g],1); tok='invoice_'+key; allcost[key]=(g,v,srcs,mp)
    con.execute('INSERT INTO shipment VALUES (?,?,1)',(key,g))
    for src in srcs:
        con.execute('INSERT INTO cost_obs VALUES (?,?,?)',(src,tok,v))
        if src in ('A','B'): own['AB'.index(src)].add(key)
    con.execute('INSERT INTO crosswalk VALUES (?,?,?)',(mp,tok,key))
con.execute('INSERT INTO crosswalk VALUES (?,?,?)',('C','invoice_a0','a0'))
con.execute("INSERT INTO crosswalk SELECT 'K1',shipment_token,shipment_id FROM crosswalk WHERE source='C'")
for tab in ('region','shipment','cost_obs','crosswalk'):
    cur=con.execute('SELECT * FROM '+tab)
    with (P/(tab+'.csv')).open('w',newline='') as f:
        w=csv.writer(f);w.writerow([d[0] for d in cur.description]);w.writerows(cur)
weights=((F(1),F(0)),(F(1,2),F(1,2)))
H=[[sum(allcost[x][0]==g for x in own[i]) for g in (0,1)] for i in (0,1)]
sql=(P/'report.sql').read_text(); V={}; T={}; reports=[]
for state in ('missing','complete'):
    V[state]={}; T[state]={}
    for m in MASKS:
        src={'D0','K0'}|({'K1'} if state=='complete' else set())|{n for i,n in enumerate(NAMES) if m>>i&1}
        con.execute('DELETE FROM active_sources');con.executemany('INSERT INTO active_sources VALUES (?)',[(x,) for x in sorted(src)])
        assert not con.execute('SELECT shipment_token FROM cost_obs WHERE source IN (SELECT source FROM active_sources) GROUP BY shipment_token HAVING COUNT(DISTINCT cost)>1').fetchall()
        assert not con.execute('SELECT shipment_token FROM crosswalk WHERE source IN (SELECT source FROM active_sources) GROUP BY shipment_token HAVING COUNT(DISTINCT shipment_id)>1').fetchall()
        full_report=con.execute(sql).fetchall(); report=full_report[:2]; national=full_report[2]
        assert national[0]==2 and national[1]==sum(r[1] for r in report) and abs(national[4]-sum(r[4]*r[5] for r in report))<1e-8
        ids={x for x,(g,v,ss,mp) in allcost.items() if src.intersection(ss) and (mp in src or (mp=='C' and 'K1' in src))}
        sql_ids={x[0] for x in con.execute('SELECT DISTINCT m.shipment_id FROM cost_obs c JOIN crosswalk m USING(shipment_token) JOIN shipment s USING(shipment_id) WHERE c.source IN (SELECT source FROM active_sources) AND m.source IN (SELECT source FROM active_sources)')}
        assert sql_ids==ids
        for g,n,total,units,mean,w in report:
            vals=[allcost[x][1] for x in sorted(ids) if allcost[x][0]==g];assert n==len(vals) and units==n and abs(total-sum(vals))<1e-8 and abs(mean-sum(vals)/n)<1e-8
        n=tuple(r[1] for r in report); T[state][m]=n
        v=[]; other=[]
        for j in (0,1):
            t=[sum(allcost[x][0]==g for x in sql_ids-own[j]) for g in (0,1)];other.append(t)
            v.append(sum(120*weights[j][g]**2*(F(1,1+H[j][g])-F(1,1+H[j][g]+t[g])) for g in (0,1)))
        V[state][m]=tuple(v)
        reports.append([state,label(m),*n,*[r[4] for r in report],national[4],national[2]/national[3],*other[0],*other[1],*map(float,v)])
    for j in (0,1):
        for m in MASKS: assert V[state][m][j]==V[state][m|1<<j][j]
with (P/'coalitions.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['S0','X','n1','n2','mean1','mean2','national_fixed_weight','pooled_mean','T_A1','T_A2','T_B1','T_B2','W_A','W_B']);w.writerows(reports)
with (P/'marginals.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['S0','X','i','delta_W_A','delta_W_B','G_i'])
 for state in V:
  for m in MASKS:
   for i in range(3):
    if m>>i&1:continue
    d=[V[state][m|1<<i][j]-V[state][m][j] for j in (0,1)];w.writerow([state,label(m),NAMES[i],*map(float,d),float(sum(d))])
c=(2,2,3)
def equilibria(state,p,s,d):
    vals=V[state];eq=[]
    for m in MASKS:
        u=[]; b=[]
        for j in (0,1):
            x=m>>j&1; q=p-d[j]*x; b.append(int(vals[m][j]>=q));u.append(x*(s[j]-c[j])+max(vals[m][j]-q,0))
        u.append((m>>2&1)*(s[2]-c[2]))
        if all(u[j]>=((m^1<<j)>>j&1)*(s[j]-c[j])+(max(vals[m^1<<j][j]-p+d[j]*((m^1<<j)>>j&1),0) if j<2 else 0) for j in range(3)):
            rev=sum(b[j]*(p-d[j]*(m>>j&1)) for j in (0,1)); payout=sum(s[j]*(m>>j&1) for j in range(3));eq.append((label(m),tuple(b),rev-payout,rev,payout))
    assert eq
    return eq
fixed={}; optimized={}
for state in V:
 fixed[state]={mode:equilibria(state,15,s,d) for mode,s,d in [('cash',(3,3,4),(0,0)),('discount',(0,0,0),(10,10)),('mixed',(0,0,4),(10,10)),('none',(0,0,0),(0,0))]}
 for mode in ('cash','discount','mixed'):
    best={}; count=0
    for p in range(0,25):
        optsA=[(s,d) for s in ((0,3) if mode!='discount' else (0,)) for d in (range(p+1) if mode!='cash' else (0,))]
        optsC=(0,4) if mode!='discount' else (0,)
        table=[]
        for j in (0,1):
            td={}
            for s,d in optsA:
                good=0; rev=[]
                for m in MASKS:
                    w=V[state][m][j]; x=m>>j&1; h=s-c[j]+max(w-p+d,0)-max(w-p,0)
                    if (x and h>=0) or (not x and h<=0):good|=1<<m
                    q=p-d*x;rev.append((q if w>=q else 0)-s*x)
                td[s,d]=(good,rev)
            table.append(td)
        for (sa,da),(sb,db),sc in itertools.product(optsA,optsA,optsC):
            count+=1; ma,ra=table[0][sa,da];mb,rb=table[1][sb,db]; good=ma&mb&(0xf0 if sc>3 else 0x0f); assert good
            profits=[ra[m]+rb[m]-sc*(m>>2&1) for m in MASKS if good>>m&1]
            candidate=(min(profits),-p,-sa-sb-sc,-da-db)
            for scope in (['all','fixed15'] if p==15 else ['all']):
                if scope not in best or candidate>best[scope][0]:best[scope]=(candidate,p,(sa,sb,sc),(da,db))
    for scope, (score,p,s,d) in best.items():
        eq=equilibria(state,p,s,d);assert min(e[2] for e in eq)==score[0]
        optimized[state,mode,scope]={'price':p,'cash':s,'discount':d,'equilibria':eq,'worst_profit':score[0],'policies_checked':count}
multi={}
for state in V:
 for p in range(1,25):
  for da in range(p+1):
   for db in range(p+1):
    eq=equilibria(state,p,(0,0,0),(da,db))
    if len(eq)>1 and all(e[0] in ('-','AB') for e in eq) and len(eq)==2:
     multi[state]={'p':p,'discount':[da,db],'equilibria':eq};break
   if state in multi:break
  if state in multi:break
print('multiple equilibria',multi)
result={'multiple_equilibria':multi,'H':H,'fixed':fixed,'optimized':{'/'.join(k):v for k,v in optimized.items()},'theta_fixture':theta,'sql_checks':16,'own_value_checks':32}
(P/'results.json').write_text(json.dumps(result,indent=2,ensure_ascii=False))
print('H',H)
for state in V:
 print(state)
 for m in MASKS:print(label(m),T[state][m],*[round(float(v),5) for v in V[state][m]])
 print('G at empty', [round(float(sum(V[state][1<<i])-sum(V[state][0])),5) for i in range(3)])
 print('fixed',fixed[state]);print('opt',[(k[1:],v) for k,v in optimized.items() if k[0]==state])
