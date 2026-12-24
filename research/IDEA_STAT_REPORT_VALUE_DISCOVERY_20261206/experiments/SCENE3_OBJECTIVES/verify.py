"""Exact checks of the bounds in README.md. No price grid, model calls or new valuations."""
from pathlib import Path
import sys
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'SCENE3_V1'))
from model import Q,con,reports,ledgers,own,S,F,values
L,H=F(20,7),F(20,3)
epsilon=F(1,10000)
def values_from_rows(raw,I):
    a=tuple(20-F(120,6+len(s-own[0])) for s in raw[0])
    c=tuple(70*(F(1,4)-F(1,4+len(s-I))) for s in raw[0])
    assert a==(L,L,H,H)
    return a,c
def evaluate(w,contract):
    p,qa,qc,ra,rc=contract
    assert min(qa,qc,ra,rc)>=0 and p>=max(qa,qc)
    utilities=[]; profits=[]; welfare=[]
    for j,s in enumerate(S):
        u=[]; rev=surplus=0
        for i,k,q,r,cost in [(0,'A',qa,ra,2),(1,'C',qc,rc,3)]:
            value=w[i][j]
            price=q if k in s else p
            reward=r if k in s else 0
            real_cost=cost if k in s else 0
            buy=value>=price
            u.append(max(0,value-price)+reward-real_cost)
            rev+=buy*price-reward
            surplus+=buy*value-real_cost
        assert sum(u)+rev==surplus
        utilities.append(u);profits.append(rev);welfare.append(surplus)
    eq=[j for j in range(4) if all(utilities[j][i]>=utilities[j^step][i] for i,step in enumerate((1,2)))]
    assert len(eq)==1
    j=eq[0]
    assert all(utilities[j][i]>utilities[j^step][i] for i,step in enumerate((1,2)))
    return S[j],profits[j],welfare[j]
def check(w):
    a,c=w
    v0,b,t,d=c
    assert v0<=F(35,6) and b<=F(21,2) and F(175,18)<=d<=F(35,3)
    assert t<=F(35,4) and b<=d
    ac=2*H-2
    assert max(L+v0,2*L+1,b-2,d-3-2)<ac
    f=evaluate(w,(15,H-epsilon,H-epsilon,2+epsilon,0))
    assert f==('AC',ac-3*epsilon,H+d-5)
    by_s=[a[j]+c[j]-cost for j,cost in enumerate([0,2,3,5])]
    assert max(by_s[:2])<by_s[3] and by_s[2]!=by_s[3]
    efficient=S[by_s.index(max(by_s))]
    best='AC';sup=ac
    if t==F(35,4):
        sup=H+t-3
        assert sup>ac
        best='C'
        p=H-epsilon
        f=evaluate(w,(p,p,p,0,3-t+p+epsilon))
        assert f==('C',sup-2*epsilon,H+t-3)
    else:
        assert t<=F(15,2) and H+t-3<ac
    sep=evaluate(w,(15,H-epsilon,d-epsilon,2+epsilon,3+epsilon))
    assert sep==('AC',by_s[3]-4*epsilon,by_s[3])
    return best,efficient,sup,by_s[2],by_s[3]
out=Counter()
for I in ledgers:
    per_mask=[]
    for mask in range(8):
        w=values_from_rows(Q[mask],I)
        assert w==values(mask,I)
        per_mask.append(check(w))
    assert len(set(per_mask))==1
    out[per_mask[0][:2]]+=1
print('F=0; all 8 K masks give same classification within each ledger.')
print('Counts over 165 ledgers (profit choice, efficiency choice)',sorted(out.items()))
# Reuse the historical F-copy operation for a2. K=0.
con.execute("insert into cost_obs select 'copy',shipment_token,cost from cost_obs where source='A' and shipment_token='invoice_a2'")
r=reports(0)
for j in (0,1,3):
    assert Q[0][0][j]==r[0][j]
    for a,b in zip(Q[0][1][j],r[1][j]):
        assert all(abs(x-y)<1e-9 for x,y in zip(a,b))
assert r[0][2]==Q[0][0][2]|{'a2'}
I={'e2','o1','o2'}
for tag,state in [('original',Q[0]),('a2 copy',r)]:
    w=values_from_rows(state,I)
    best,eff,pi,sc,sac=check(w)
    print(tag,'region 1 n',*(len(x) for x in state[0]),'C values',*map(str,w[1]))
    print('best common price scheme',best,'profit sup',pi,'efficient',eff,'surplus C, AC',sc,sac,'loss',max(0,sac-sc) if best=='C' else 0)
    print('individual prices, AC profit with epsilon=1/10000',evaluate(w,(15,H-epsilon,w[1][3]-epsilon,2+epsilon,3+epsilon))[1])
print('All bounds, strict deviations, settlement and SQL controls passed.')
