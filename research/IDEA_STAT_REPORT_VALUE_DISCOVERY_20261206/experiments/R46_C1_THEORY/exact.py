"""Finite Bayesian and incentive checks using rational arithmetic, no external packages."""
from fractions import Fraction as F
from itertools import product, combinations, combinations_with_replacement
from collections import defaultdict
from pathlib import Path
import csv,json
root=Path(__file__).resolve().parent
def save(name,rows):
    with (root/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def variance_explained(observations):
    # All targets have prior mean zero. Observation key, target, probability.
    d=defaultdict(lambda:[0,0])
    for y,x,p in observations:
        d[y][0]+=p;d[y][1]+=p*x
    assert sum(p for p,_ in d.values())==1 and sum(m for _,m in d.values())==0
    return sum(m*m/p for p,m in d.values() if p)
def law(edge,channel):
    # A knows its vector. J is the only record selected by the join.
    for theta,j in product((-1,1),range(3)):
        x=int(j==edge[0])-int(j==edge[1])
        for tag,p in enumerate(channel[j]):
            yield theta+x,tag,theta,x,p/6
def A(edge,channel):
    return variance_explained(((y,z),theta,p) for y,z,theta,x,p in law(edge,channel))
def B(edge,channel):
    return F(12,5)*variance_explained((y,x,p) for y,z,theta,x,p in law(edge,channel))
def risk(a,b):
    return sum(2*x*y/(x+y) for x,y in ((a,b),(1-a,1-b)) if x+y)/3
edges=list(combinations(range(3),2))
price=F(4,5);cost=F(2,25);margin=price-cost
g=[]
for probs in combinations_with_replacement([F(i,20) for i in range(21)],3):
    channel=[(x,1-x) for x in probs]
    losses=[1-A(e,channel) for e in edges]
    assert losses==[risk(probs[i],probs[j]) for i,j in edges]
    assert all(B(e,channel)==price for e in edges)
    assert max(losses)>=F(2,9)
    best,d,share=max(((margin-L)*sum(x<=L for x in losses)/3,cost+L,F(sum(x<=L for x in losses),3)) for L in set(losses))
    g.append(dict(a=probs[0],b=probs[1],c=probs[2],L01=losses[0],L02=losses[1],L12=losses[2],
                  deterministic=int(set(probs)<={0,1}),discount=d,share=share,gain=best))
save('channels.csv',g)
opt=[max(r['gain'] for r in g if not det or r['deterministic']) for det in (True,False)]
assert opt==[F(12,25),F(112,225)]
# Public price and private type-independent transfers. Compare all one-step utilities including deviations.
tests=0
for p,d,s,c,w0,w1,e,b in product(range(5),range(5),range(3),range(3),range(5),range(5),range(2),range(2)):
    if d>p:continue
    w=w1 if e else w0
    assert b*(w-p+e*d)+e*(s-c)==b*(w-(p-e*d))+e*(s-c)
    assert b*p+e*(-s-b*d)==b*(p-e*d)-e*s
    tests+=1
# A fully informative late validity announcement, or an uncertain paid label.
# Given quality H tag=J, given L tag uniform. Same production for a fixed e.
mu=F(2,5);p=price;q=F(2,5);c=F(7,30)
early=[]
grid=[F(i,60) for i in range(61)]
for x in grid:
    channel=[[x*int(j==z)+(1-x)/3 for z in range(3)] for j in range(3)]
    blind=A(edges[0],channel)
    late=x*A(edges[0],[[F(int(i==j)) for i in range(3)] for j in range(3)])+(1-x)*A(edges[0],[[F(1,3)]*3]*3)
    assert blind==F(2,3)+x*x/(2+x) and late==F(2,3)+x/3
    assert (blind-q-c>=1-p)==(x>=F(2,3)) and (late-q-c>=1-p)==(x>=F(1,2))
    early.append(dict(x=x,blind=blind,late=late,delta_blind=blind-q-c-(1-p),delta_late=late-q-c-(1-p)))
save('posteriors.csv',early)
pol=[]
for late in (0,1):
    w={r['x']:r['late' if late else 'blind'] for r in early}
    for lo,hi in combinations(grid,2):
        if not lo<=mu<=hi:continue
        ph=(mu-lo)/(hi-lo)
        for mode in ('fixed','opt'):
            ds=[p-q] if mode=='fixed' else [c+1-w[x] for x in (lo,hi)]
            def policy(d):
                join=[(x,mass) for x,mass in [(lo,1-ph),(hi,ph)] if d>=c+1-w[x]]
                rate=sum(m for _,m in join)
                # B purchases exactly when A joins, A buys either way.
                return p+rate*(p-d),rate,d
            val,rate,d=max(map(policy,ds))
            pol.append(dict(late=late,mode=mode,lo=lo,hi=hi,ph=ph,discount=d,share=rate,profit=val))
save('policies.csv',pol)
v=[max(r['profit'] for r in pol if r['late']==l and r['mode']==m) for m in ('fixed','opt') for l in (0,1)]
assert v==[F(26,25),F(28,25),F(11,10),F(7,6)]
# Liquidity frontier: price=4, minimum cash=1 + extra participation loss.
cap=[]
for budget in [F(i,100) for i in range(31)]+[F(2,7)]:
    f=min(1,budget*F(7,2))
    prob=F(3,4)+f/4
    cash=1+f*F(2,7)
    buyer_surplus=F(7,6)-f*F(2,7)
    assert buyer_surplus+cash-1==F(7,6)
    assert (F(25,6)+F(5,7)*f)/prob>=4
    cap.append(dict(extra_budget=budget,fraction_low=f,buy=prob,cash=cash,net_A=4*prob-cash))
save('budget.csv',cap)
summary=dict(binary_channels=len(g),best_increment=opt,payment_deviations=tests,posterior_policies=len(pol),
             max_profit_fixed_blind_late_then_optimized_blind_late=v,liquidity_cases=len(cap))
(root/'checks.json').write_text(json.dumps(summary,default=str,indent=2)+'\n')
print(summary)
