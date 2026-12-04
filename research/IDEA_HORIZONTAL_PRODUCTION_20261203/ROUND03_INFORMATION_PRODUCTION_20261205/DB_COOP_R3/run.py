"""Reuse DB_COOP_R2 source (read only). Exact comparison of owner vs block games."""
from fractions import Fraction as F
from itertools import permutations,product
from pathlib import Path
from math import factorial
import csv,sqlite3,hashlib
P=Path(__file__).parent
source=P.parent/'DB_COOP_R2'/'run.py'
if not source.exists(): source=P/'R2_frozen_source.py'
src=source.read_text(); d={'__file__':str(source)}
exec(src[:src.index('parts=list(')],d)
part,output,g,phi,label=[d[x] for x in ['partitions','outputs','g','phi','label']]
def value(s,blocks,new,a,b,c,mode):
    q=output(s,new) if mode=='raw' else 0
    if mode=='stat':
        for z in blocks:q|=output(s&z,new)
    return a*bool(q&1)+b*bool(q&2)-c*(q==3)
def owen(v,blocks):
    out=[F(0)]*4;n=0
    for p in permutations(blocks):
        for q in product(*(list(permutations([i for i in range(4) if b>>i&1])) for b in p)):
            s=0;n+=1
            for i in sum(q,()):
                t=s|1<<i;out[i]+=v[t]-v[s];s=t
    return [x/n for x in out]
def subset_phi(v,n):
    return [sum(F(factorial(s.bit_count())*factorial(n-s.bit_count()-1),factorial(n))*(v[s|1<<i]-v[s]) for s in range(1<<n) if not s>>i&1) for i in range(n)]
def vec(a):return ';'.join(map(str,a))
# physical facts: X has roles A and B; Y requires A1 and B2. SQL checks owner coalition and production mode.
con=sqlite3.connect(':memory:');con.executescript('CREATE TABLE facts(t TEXT,role TEXT,owner INT); CREATE TABLE blocks(owner INT,grp INT);')
rows=[];detail=[];count=0
for new in (0,1):
    con.execute('DELETE FROM facts');con.executemany('INSERT INTO facts VALUES(?,?,?)',[('X','A',0),('X','A',1),('X','B',2)]+([('X','B',3)] if new else [])+[('Y','A',0),('Y','B',3)])
    for blocks in part(15):
        con.execute('DELETE FROM blocks');con.executemany('INSERT INTO blocks VALUES(?,?)',[(i,j) for j,b in enumerate(blocks) for i in range(4) if b>>i&1])
        for s in range(16):
            for mode in ('raw','stat'):
                query='SELECT DISTINCT a.t FROM facts a JOIN facts b ON a.t=b.t AND a.role=\'A\' AND b.role=\'B\' JOIN blocks ba ON a.owner=ba.owner JOIN blocks bb ON b.owner=bb.owner WHERE (? & (1<<a.owner))!=0 AND (? & (1<<b.owner))!=0'+(' AND ba.grp=bb.grp' if mode=='stat' else '')
                q=sum({'X':1,'Y':2}[x[0]] for x in con.execute(query,(s,s))); count+=1
                expected=output(s,new) if mode=='raw' else 0
                if mode=='stat':
                    for z in blocks:expected|=output(s&z,new)
                assert q==expected
        for c in (0,3):
            vr=[value(s,blocks,new,4,4,c,'raw') for s in range(16)];vs=[value(s,blocks,new,4,4,c,'stat') for s in range(16)]
            qb=[sum(x for i,x in enumerate(blocks) if s>>i&1) for s in range(1<<len(blocks))]
            r=[vr[s] for s in qb];t=[vs[s] for s in qb]
            pr,ps=phi(vr,4),phi(vs,4);orr,ors=owen(vr,blocks),owen(vs,blocks)
            assert pr==subset_phi(vr,4) and ps==subset_phi(vs,4)
            for z,o in [(r,orr),(t,ors)]:assert phi(z,len(blocks))==[sum(o[i] for i in range(4) if b>>i&1) for b in blocks]
            assert sum(pr)==sum(orr)==vr[-1] and sum(ps)==sum(ors)==vs[-1]
            rows.append(dict(new=new,overlap=c,partition=' | '.join(map(label,blocks)),full_equal=vr[-1]==vs[-1],quotient_equal=r==t,owner_game_equal=vr==vs,owner_shapley_equal=pr==ps,owner_owen_equal=orr==ors,changed_coalitions=sum(x!=y for x,y in zip(vr,vs)),raw_shapley=vec(pr),stat_shapley=vec(ps),raw_owen=vec(orr),stat_owen=vec(ors),raw_block_shapley=vec(phi(r,len(blocks))),stat_block_shapley=vec(phi(t,len(blocks))),owen_transfer_per_1000=str(1000*sum(abs(x-y) for x,y in zip(orr,ors))/(2*vr[-1])) if vr[-1]==vs[-1] else 'NA'))
            if tuple(blocks)==(9,6):
                for s in range(16):detail.append(dict(new=new,overlap=c,coalition=label(s),raw=vr[s],stat=vs[s],difference=vr[s]-vs[s]))
# Symbolic linear coefficient basis of a,b,c (basis values themselves need not be monotone).
for new in (0,1):
    b=(9,6);coeff=[]
    for a,bb,c in [(1,0,0),(0,1,0),(0,0,1)]:
        v=[value(s,b,new,a,bb,c,'raw') for s in range(16)];w=[value(s,b,new,a,bb,c,'stat') for s in range(16)];coeff.append([y-x for x,y in zip(owen(v,b),owen(w,b))])
    print('Owen stat-minus-raw coefficient vectors a,b,c',new,[vec(x) for x in coeff])
for name,r in [('partition_results.csv',rows),('two_block_coalitions.csv',detail)]:
    with open(P/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=r[0]);w.writeheader();w.writerows(r)
full=[r for r in rows if r['full_equal']];eq=[r for r in full if r['quotient_equal']];print('SQL checks',count,'paired cases',len(rows),'full equal',len(full),'quotient equal',len(eq),'owner game different',sum(not r['owner_game_equal'] for r in eq),'owner Shapley different',sum(not r['owner_shapley_equal'] for r in eq),'Owen different',sum(not r['owner_owen_equal'] for r in eq));
for r in eq:
    if r['overlap']==3: print(r)
print('PASS; frozen source sha256',hashlib.sha256(source.read_bytes()).hexdigest())
