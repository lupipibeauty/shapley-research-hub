"""R54 conditional access demo. Monetary amounts use exact fractions."""
from fractions import Fraction as F
import json, itertools
from pathlib import Path
from baseline import sim, BulletinBoard, BuyerPrincipal, Author, Query
DATA=json.loads((Path(__file__).resolve().parents[1]/'R54_7B'/'input.json').read_text())
ROLES={'A':'both','C':'both','D':'supplier','B':'buyer'}
KNOWN={'A':set('a1 a2 a3 a4'.split()),'C':{'a0','o1','o2'},'B':set()}
PRICE=F(15,2)
DISCOUNTED=F(17,3)
COST={'A':1,'C':1,'D':F(1,2)}
REWARD={'A':0,'C':0,'D':1}
def key(names): return ''.join(sorted(names))
def value(i,rows):
    # R60 C's normalized loss reduction, extended here to all buyers.
    return F(70,4)-F(70,4+len(set(rows)-KNOWN[i]))
def payoff(i,names,table):
    active=i in names
    use=0
    if i in KNOWN:
        use=max(0,value(i,table[key(names)])-(DISCOUNTED if active else PRICE))
    return use+(REWARD[i]-COST[i] if active else 0)
def delta(i,others,table):
    return payoff(i,others|{i},table)-payoff(i,others,table)
def equilibria(table):
    # Diagnostic for complete information, no equilibrium selection imposed.
    return [s for s in table if all((1 if i in s else -1)*delta(i,set(s)-{i},table)>=0 for i in COST)]
def mean(vals): return sum(vals,F(0))/len(vals)
def settle(names,table):
    # Only executed authorization enters production. Reuse original account transfers.
    rows=table[key(names)]
    m=sim.BazaarSimulator(BulletinBoard(),[BuyerPrincipal(i,Query('report',20,0,urgency=1))
                    for i in ROLES],[Author('platform','P','')],seed=42)
    P=m.vendor_agents[0]
    P.credit_to_account(20)
    buyers=[]; ledger=[]
    for a in m.buyer_agents:
        i=a.principal.name
        a.credit_to_account(20)
        if i in names and REWARD[i]:
            P.transfer_to_agent(REWARD[i],a)
            ledger.append(['platform',i,str(REWARD[i])])
        price=DISCOUNTED if i in names else PRICE
        if i in KNOWN and value(i,rows)>=price:
            a.transfer_to_agent(price,P)
            buyers.append(i)
            ledger.append([i,'platform',str(price)])
    profit=P.credit-20
    assert P.credit+sum(a.credit for a in m.buyer_agents)==100
    welfare=sum(value(i,rows) for i in buyers)-sum(COST[i] for i in names)
    assert profit+sum(payoff(i,names,table) for i in ROLES)==welfare
    return dict(authorized=key(names),coverage=len(rows),buyers=buyers,ledger=ledger,
                profit=str(profit),welfare=str(welfare))
def market(index,mode,join_ties=False):
    assert mode in ("M0","M1","M2")
    f,_,r,table=DATA[index]
    # D posts a binding offer first. A and C then decide simultaneously.
    fixed={'D'} if REWARD['D']>=COST['D'] else set()
    k=(f&r).bit_count()
    possible=[t for a,_,b,t in DATA if (a&b).bit_count()==k] if mode=='M0' else [table]
    messages={}
    willing=set()
    for i,j in [('A','C'),('C','A')]:
        def gain(s):return mean([delta(i,s,t) for t in possible])
        alone=gain(fixed)
        both=gain(fixed|{j})
        # Under joint authorization, refusal means neither joins.
        joint=mean([payoff(i,fixed|{'A','C'},t)-payoff(i,fixed,t) for t in possible])
        threshold=joint if mode=='M2' else (alone+both)/2
        messages[i]=dict(alone=str(alone),with_other=str(both),joint=str(joint),net=str(threshold))
        if threshold>0 or (join_ties and threshold==0): willing.add(i)
    active=fixed|(set() if mode=='M2' and len(willing)<2 else willing)
    return dict(state=index,mode=mode,k=k,private_audit=messages,consent=key(willing),
                **settle(active,table))
if __name__=='__main__':
    report=[]
    for i,row in enumerate(DATA):
        report.append(dict(state=i,join_if_tied={m:market(i,m,True)["authorized"] for m in ("M0","M1","M2")},full_information_pure_NE=equilibria(row[3]),
                      cases=[market(i,m) for m in ('M0','M1','M2')]))
    Path('joint_results.json').write_text(json.dumps(report,indent=2))
    for mode in ('M0','M1','M2'):
        from collections import Counter
        print(mode,Counter(c['authorized'] for r in report for c in r['cases'] if c['mode']==mode))
