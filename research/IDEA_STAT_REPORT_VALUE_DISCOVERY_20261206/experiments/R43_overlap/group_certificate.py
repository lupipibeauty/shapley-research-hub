"""Two R42-derived historical-coverage counterfactuals for B; no new data values."""
import csv, pathlib, sqlite3, sys, json
from fractions import Fraction as F
P=pathlib.Path(__file__).resolve().parent
D=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else P/'fixture'
con=sqlite3.connect(':memory:')
con.executescript('CREATE TABLE cost_obs(source TEXT,shipment_token TEXT,cost REAL); CREATE TABLE crosswalk(source TEXT,shipment_token TEXT,shipment_id TEXT); CREATE TABLE shipment(shipment_id TEXT,region INT,units REAL); CREATE TABLE selected(shipment_id TEXT PRIMARY KEY);')
for name,cols in [('cost_obs','source shipment_token cost'),('crosswalk','source shipment_token shipment_id'),('shipment','shipment_id region units')]:
    cols=cols.split()
    with (D/(name+'.csv')).open() as f:con.executemany('INSERT INTO '+name+' VALUES ('+','.join('?' for _ in cols)+')',[[r[c] for c in cols] for r in csv.DictReader(f)])
SQL='''WITH linked AS (SELECT DISTINCT m.shipment_id,s.region,c.cost FROM cost_obs c JOIN crosswalk m USING(shipment_token) JOIN shipment s USING(shipment_id)), own AS (SELECT DISTINCT m.shipment_id FROM cost_obs c JOIN crosswalk m USING(shipment_token) WHERE c.source='B') SELECT l.region,COUNT(*) n,SUM(l.cost) report_sum,SUM(CASE WHEN o.shipment_id IS NOT NULL THEN 1 ELSE 0 END) overlap_count,SUM(CASE WHEN o.shipment_id IS NOT NULL THEN l.cost ELSE 0 END) overlap_sum FROM linked l JOIN selected s USING(shipment_id) LEFT JOIN own o USING(shipment_id) GROUP BY l.region ORDER BY l.region'''
result=[]
for name,ids in [('overlap_region1',['e1','e2','b1']+[f'f{i}' for i in range(6)]),('overlap_region2',['e1','e2','a1']+[f'f{i}' for i in range(5)]+['b2'])]:
    con.execute('DELETE FROM selected');con.executemany('INSERT INTO selected VALUES (?)',[(i,) for i in ids]);rows=con.execute(SQL).fetchall();h=(1,2)
    value=sum(30*(F(1,1+h[g])-F(1,1+h[g]+n-o)) for g,n,s,o,z in rows)
    result.append(dict(name=name,ids=ids,rows=rows,global_overlap=sum(r[3] for r in rows),W_B=str(value)))
assert result[0]['global_overlap']==result[1]['global_overlap']==1
assert [r[1] for r in result[0]['rows']]==[r[1] for r in result[1]['rows']]==[3,6]
assert result[0]['W_B']!=result[1]['W_B']
(P/'group_certificate.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
