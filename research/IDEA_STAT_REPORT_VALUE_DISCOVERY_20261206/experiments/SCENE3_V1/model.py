"""Exact participation game. Run next to the repository's R54_4_PARTICIPATION."""
from fractions import Fraction as F
from itertools import combinations,product
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"R54_4_PARTICIPATION"))
from seed import con, P, own
sql=(P/'report.sql').read_text()
S=('','A','C','AC')
J=('a2','a3','a4')
ledgers=list(map(set,combinations(['a0','a1',*J,'e1','e2','e3','o1','o2','o3'],3)))
demo={'a0','a1','e1'}
def reports(mask):
    con.execute("delete from crosswalk where source='copy'")
    for j,x in enumerate(J):
        if mask>>j&1:
            con.execute("insert into crosswalk select 'copy',shipment_token,shipment_id from crosswalk where source='C' and shipment_token=?",('invoice_'+x,))
    ids=[]; rows=[]
    for s in S:
        con.execute('delete from active_sources')
        con.executemany('insert into active_sources values (?)',[(x,) for x in ['D0','K0','copy',*s]])
        rows.append(con.execute(sql).fetchall())
        q=sql.split('group_stats AS')[0].rstrip(', \n')+' SELECT shipment_id FROM linked JOIN shipment USING(shipment_id) WHERE region=0'
        ids.append(set(x[0] for x in con.execute(q)))
        assert len(ids[-1])==rows[-1][0][1]
    return ids,rows
Q=[reports(m) for m in range(8)]
for ids,rows in Q:
    for j in (0,2,3):
        assert ids[j]==Q[0][0][j]
        for a,b in zip(rows[j],Q[0][1][j]):
            assert all(abs(x-y)<1e-9 for x,y in zip(a,b))
def values(mask,I):
    ids=Q[mask][0]
    a=tuple(20-F(120,6+len(s-own[0])) for s in ids)
    c=tuple(70*(F(1,4)-F(1,4+len(s-I))) for s in ids)
    assert a==(F(20,7),)*2+(F(20,3),)*2
    return a,c
# common ordinary and contributor prices, then two flat cash rewards
contracts={'old':(15,5,0,0),'flat':(5,5,3,0),'discount':(15,4,0,0),
           'bound':(15,F(666,100),F(201,100),0)}
def cases(mask,I,policy):
    p,q,ra,rc=contracts[policy]
    for name,w,step,cost,r in zip('AC',values(mask,I),(1,2),(2,3),(ra,rc)):
        for b in (0,1):
            j=b*(3-step)
            yield (name,b,w[j],w[j+step],p,q,cost,r)
def utility(x):
    i,b,v0,v1,p,q,c,r=x
    return max(v0-p,0),max(v1-q,0)+r-c
def diff(x):
    a,b=utility(x)
    return b-a
def ne(d):
    return [s or '-' for s in S if all(d[i,int(j in s)]*(1 if i in s else -1)>=0 for i,j in ('AC','CA'))]
def game(m,I,k):
    return {(x[0],x[1]):diff(x) for x in cases(m,I,k)}
if __name__=='__main__':
    print('masks',len(Q),'ledgers',len(ledgers),'profiles per policy',len(Q)*len(ledgers))
    for m in (0,1,3,7):
        print('k',m.bit_count(),'region 1 counts',[len(i) for i in Q[m][0]],'C values',*map(str,values(m,demo)[1]))
        for k in contracts:
            d=game(m,demo,k)
            print(' ',k,'dA0 dA1 dC0 dC1',*map(str,d.values()),'NE',*ne(d))
    for k in contracts:
        ct=Counter(); paired=Counter()
        for I in ledgers:
            G=[game(m,I,k) for m in range(8)]
            for d in G:
                ct[','.join(ne(d)) or 'no pure']+=1
                if k=='bound':assert ne(d)==['AC'] and d['C',1]>0 and d['A',0]>0 and d['A',1]>0
            for m,j in product(range(8),range(3)):
                if m>>j&1: continue
                a,b=G[m],G[m|1<<j]
                assert all(a[t]==b[t] for t in [('A',0),('A',1),('C',0)])
                x,y=a['C',1],b['C',1]
                assert x>=y
                paired['drop' if x>y else 'same']+=1
                paired['strict switch']+=int(x>0>y)
        print(k,dict(ct),dict(paired))

if __name__=='__main__':
    ds=[game(m,demo,'flat')['C',1] for m in (0,1,3,7)]
    pooled=sum(ds)/4
    informed=sum(max(0,x) for x in ds)/4
    print('flat, k equally likely. pooled dC',pooled,'gain from information',informed-max(0,pooled))
    assert pooled==F(8,9) and informed-pooled==F(7,36)
    assert min(values(0,i)[1][3] for i in ledgers)==F(175,18)
    assert max(values(0,i)[1][3] for i in ledgers)==F(35,3)
    for k in contracts:
        seq=[]
        for m in (0,1,3,7):
            a0,a1,c0,c1=cases(m,demo,k)
            y0,y1=int(diff(c0)>0),int(diff(c1)>0)
            da=utility((a0,a1)[y1])[1]-utility((a0,a1)[y0])[0]
            assert da!=0 and diff(c0)!=0 and diff(c1)!=0
            seq.append(S[int(da>0)+2*(y1 if da>0 else y0)] or '-')
        print('A first',k,*seq)
