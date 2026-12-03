from pathlib import Path
import sqlite3,json,itertools,math
from fractions import Fraction as F
import numpy as np,pandas as pd
P=Path(__file__).parent;df=pd.read_csv(P/'estate_projection.csv').set_index('rid');df=df[df.price>0];df['group']=(df.state=='NSW').astype(int)*2+(df.type!='house').astype(int)
markets=json.loads((P/'markets.json').read_text());cert=pd.read_csv(P/'reversal_certificates.csv'); out=[]
for m in markets:
    conn=sqlite3.connect(':memory:');
    for i,ids in enumerate(m['source_ids']):
        col=['state','type','price'][i//4];df.loc[ids,[col]].reset_index().to_sql(f's{i}',conn,index=False)
    def query(mask):
        sels=[[f's{i}' for i in range(r*4,r*4+4) if mask>>i&1] for r in range(3)]
        if not all(sels):return set(),[0]*4
        sql='WITH '+','.join(f'r{r} AS ('+' UNION '.join(f'SELECT * FROM {s}' for s in sels[r])+')' for r in range(3))+' SELECT DISTINCT r0.rid,r0.state,r1.type,r2.price FROM r0 JOIN r1 USING(rid) JOIN r2 USING(rid) WHERE r2.price BETWEEN 1 AND 3000000'
        rr=conn.execute(sql).fetchall();ids={r[0] for r in rr};cnt=np.bincount([int(r[1]=='NSW')*2+int(r[2]!='house') for r in rr],minlength=4).tolist();return ids,cnt
    for row in cert[cert.seed==m['seed']].itertuples():
        s=row.background_mask;i=row.i;j=row.j;sets=[];counts=[]
        for mask in [s,s|1<<i,s|1<<j,s|1<<i|1<<j]:
            rr,c=query(mask);sets.append(rr);counts.append(c)
        n,x,y,d=map(lambda v:np.array(json.loads(v)),[row.n,row.x,row.y,row.joint_extra]);assert np.array_equal(np.array(counts),np.array([n,n+x,n+y,n+x+y+d]));assert sets[3]-(sets[1]|sets[2])==set(json.loads(row.joint_rids));assert not ((sets[1]&sets[2])-sets[0]);a=np.array(json.loads(row.a));K=np.array(json.loads(row.variance))/4;v=np.array([sum(K*(1/a-1/(a+c))) for c in np.array(counts)]);assert abs(v[3]-v[1]-v[2]+v[0]-row.stat_delta)<1e-12
        out.append(dict(seed=m['seed'],i=i,j=j,background_mask=s,sql_queries=4,pass_check=True))
    conn.close()
pd.DataFrame(out).to_csv(P/'sql_cert_validation.csv',index=False)
# Two attribute roles, A1/B1 focal and A2/B2 supporting; disjoint record types.
conn=sqlite3.connect(':memory:');conn.execute('CREATE TABLE A1(rid INTEGER PRIMARY KEY, x INT)');conn.execute('CREATE TABLE A2(rid INTEGER PRIMARY KEY, x INT)');conn.execute('CREATE TABLE B1(rid INTEGER PRIMARY KEY, y INT)');conn.execute('CREATE TABLE B2(rid INTEGER PRIMARY KEY, y INT)')
# x: A1+B2; y: A2+B1; z: A1+B1. No A2+B2 record.
for rid in range(61):
    A='A1' if rid<30 or rid==60 else 'A2'; B='B2' if rid<30 else 'B1';conn.execute(f'INSERT INTO {A} VALUES(?,?)',(rid,rid+1));conn.execute(f'INSERT INTO {B} VALUES(?,?)',(rid,rid+1))
names=['A1','B1','A2','B2'];rows=[];V={};C={}
for m in range(16):
    a=[x for i,x in enumerate(names) if m>>i&1 and x[0]=='A'];b=[x for i,x in enumerate(names) if m>>i&1 and x[0]=='B'];count=0
    if a and b:
        sql='WITH a AS ('+' UNION '.join('SELECT * FROM '+x for x in a)+'),b AS ('+' UNION '.join('SELECT * FROM '+x for x in b)+') SELECT COUNT(*) FROM a JOIN b USING(rid)';count=conn.execute(sql).fetchone()[0]
    exp=30*int(m&9==9)+30*int(m&6==6)+int(m&3==3);assert count==exp
    C[m]=count;V[m]=F(1,10)-F(1,10+count);rows.append(dict(mask=m,coalition=str([x for i,x in enumerate(names) if m>>i&1]),count=count,value_exact=str(V[m]),value=float(V[m])))
pd.DataFrame(rows).to_csv(P/'controlled_sql_coalitions.csv',index=False);ints=[]
for s in [0,4,8,12]:
    d=V[s|3]-V[s|1]-V[s|2]+V[s];w=F(1,3*math.comb(2,s.bit_count()));c=C[s|3]-C[s|1]-C[s|2]+C[s];assert c==1;ints.append(dict(background=s,weight=str(w),count_delta=c,stat_delta_exact=str(d),stat_delta=float(d),weighted_exact=str(w*d)))
I=sum(F(r['weighted_exact']) for r in ints);assert I<0
pd.DataFrame(ints).to_csv(P/'controlled_interactions.csv',index=False)
print('SQL certificate verification',len(out),'queries',4*len(out),'controlled SII',str(I),float(I),'normalized',float(I/V[15]))
