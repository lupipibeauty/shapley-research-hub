import csv, sqlite3, json, itertools
from fractions import Fraction as F
from pathlib import Path
D=json.loads(Path('inputs.json').read_text())
con=sqlite3.connect(':memory:')
con.executescript('CREATE TABLE region(region INTEGER PRIMARY KEY,population_weight REAL); CREATE TABLE shipment(shipment_id TEXT PRIMARY KEY,region INTEGER,units REAL); CREATE TABLE cost_obs(source TEXT,shipment_token TEXT,cost REAL); CREATE TABLE crosswalk(source TEXT,shipment_token TEXT,shipment_id TEXT); CREATE TABLE active_sources(source TEXT PRIMARY KEY); CREATE TABLE eligible(state TEXT, token TEXT);')
for name in ('cost_obs','crosswalk','shipment','region'):
 rows=list(csv.reader(D[name].splitlines()))[1:]
 con.executemany(f'INSERT INTO {name} VALUES('+','.join('?' for _ in rows[0])+')', rows)
base_sql=D['sql']
id_sql=base_sql.split(', group_stats AS')[0]+' SELECT shipment_id,region,cost FROM linked JOIN shipment USING(shipment_id) ORDER BY shipment_id'
def run(sources):
 con.execute('DELETE FROM active_sources')
 con.executemany('INSERT INTO active_sources VALUES (?)',[(s,) for s in sources])
 assert not con.execute('SELECT shipment_token FROM crosswalk WHERE source IN (SELECT source FROM active_sources) GROUP BY shipment_token HAVING COUNT(DISTINCT shipment_id)>1').fetchall()
 assert not con.execute('SELECT shipment_token FROM cost_obs WHERE source IN (SELECT source FROM active_sources) GROUP BY shipment_token HAVING COUNT(DISTINCT cost)>1').fetchall()
 rows=con.execute(id_sql).fetchall()
 report=con.execute(base_sql).fetchall()
 for region,n,tot,units,avg,_ in report[:2]:
  cv=[c for _,g,c in rows if g==region]
  assert len(cv)==n and units==n and abs(sum(cv)-tot)<1e-9 and abs(sum(cv)/n-avg)<1e-9
 assert abs(sum(report[i][4]*report[i][5] for i in range(2))-report[2][4])<1e-9
 return rows,report
def first(rows):return {x for x,g,_ in rows if g==0}
old={}
for n,s in [('R42缺键',{'D0','K0'}),('R42完整',{'D0','K0','K1'})]:
 old[n]=sorted(first(run(s)[0]))
for z,ids in {'N0':{'e1','e2','e3'},'N1a':{'a3','e1','e2'},'N1b':{'a4','e1','e2'},'N2':{'a3','a4','e1'}}.items():
 con.execute("INSERT INTO crosswalk SELECT ?,shipment_token,shipment_id FROM crosswalk WHERE source IN ('K0','C') AND (shipment_id IN (?,?,?) OR shipment_id LIKE 'f%')",(z,*ids))
 old['R43 '+z+' 有A']=sorted(first(run({'D0','A',z})[0]))
 old['R43 '+z+' 无A']=sorted(first(run({'D0',z})[0]))
packets={'P1':{'e2','a3'},'P2':{'e3','a4'}}
avail={'new':{'e2','e3'},'overlap':{'a3','a4'}}
for p,items in packets.items():
 con.execute("INSERT INTO crosswalk SELECT ?,shipment_token,shipment_id FROM crosswalk WHERE source='C' AND shipment_id IN (?,?)",(p,*items))
for z,ids in avail.items():
 con.executemany('INSERT INTO eligible VALUES (?,?)',[(z,'invoice_'+i) for i in ids])
 con.execute("INSERT INTO cost_obs SELECT ?,shipment_token,cost FROM cost_obs WHERE ((source='D0' AND shipment_token IN ('invoice_e2','invoice_e3')) OR (source='A' AND shipment_token IN ('invoice_a3','invoice_a4'))) AND shipment_token IN (SELECT token FROM eligible WHERE state=?)",('F_'+z,z))
con.execute("INSERT INTO cost_obs SELECT 'Base',shipment_token,cost FROM cost_obs WHERE source='D0' AND shipment_token NOT IN ('invoice_e2','invoice_e3')")
# Pre-submission notice queries platform eligibility/cost availability only, never crosswalk packets or cost values.
notices={z:[row[0] for row in con.execute("SELECT DISTINCT token FROM eligible e JOIN (SELECT shipment_token FROM cost_obs WHERE source=?) AS q ON e.token=q.shipment_token WHERE state=? ORDER BY token",('F_'+z,z))] for z in avail}
A=set('a0 a1 a2 a3 a4'.split()); B={'b1','b2','b3'}
def worth(rows,own,h,k):
 return sum(F(k[g])*(F(1,1+h[g])-F(1,1+h[g]+sum(g==gg and name not in own for name,gg,c in rows))) for g in (0,1))
acts=[tuple(a) for n in (0,1,2) for a in itertools.combinations(packets,n)]
data={}
for z in avail:
 data[z]={}
 for action in acts:
  rows,rep=run({'Base','F_'+z,'K0'}|set(action))
  extra=first(rows)-{'a0','e1'}
  expected=avail[z].intersection(set.union(set(),*[packets[p] for p in action]))
  assert extra==expected and rep[1][1]==6
  va,vb=worth(rows,A,[5,0],[120,0]),worth(rows,B,[1,2],[30,30])
  assert va>2 and vb>2
  data[z][action]=(sorted(extra),va,vb)
assert run({'Base','F_new','K0'})==run({'Base','F_overlap','K0'})
assert notices['new']!=notices['overlap'] and len(notices['new'])==len(notices['overlap'])
def avg(it): return sum(it,F(0))/2
def metric(cost, early):
 choices={}
 for z in data:
  def inc(zz,a):
   return data[zz][a][1]-data[zz][()][1]-cost*len(a)
  def benefit(a):return inc(z,a) if early else avg(inc(zz,a) for zz in data)
  choices[z]=[a for a in acts if benefit(a)==max(map(benefit,acts))]
 feasible=[(choices['new'][0],choices['overlap'][0])]
 m=feasible[0]
 return {'choices':choices,'Epack':avg(map(len,m)),'E_B':avg(data[z][a][2] for z,a in zip(data,m)),'E_A_increment_net':avg(data[z][a][1]-data[z][()][1]-cost*len(a) for z,a in zip(data,m))}
out={'old':old,'notices_no_costs':notices,'fixtures':{z:{'+'.join(a) or '-':v for a,v in d.items()} for z,d in data.items()},'delayed_or_count_only':metric(F(1),False),'early_coverage':metric(F(1),True)}
print(json.dumps(out,ensure_ascii=False,default=str,indent=2))

