"""Run from this directory. Python 3.10+, standard library. No prices fitted."""
import csv, json, math, hashlib, itertools
from pathlib import Path
from collections import defaultdict,Counter
from fractions import Fraction as F
def mean(xs):return sum(xs,F())/len(xs)
def variance(xs):return mean([x*x for x in xs])-mean(xs)**2
def save(file, header, rows):
    with open(file+'.csv','w',newline='') as out:
        w=csv.writer(out,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)
# Fixed complete product, common quantities, C's ledger stays private.
src=Path('../R54_7C/input.json')
data=src.read_bytes()
print('input SHA256',hashlib.sha256(data).hexdigest())
pool=defaultdict(set)
for f,k,r,s in json.loads(data):
    assert k==0
    assert set(s['D'])=={'a0','e1'} and set(s['AD'])=={'a0','e1','a1'}
    assert set(s['ACD'])==set('a0 a1 a2 a3 a4 e1 e2 e3'.split())
    sub=frozenset(s['CD'])
    assert sub==set('a0 e1 e2 e3'.split())|{'a'+str(i+2) for i in range(3) if f>>i&1}
    pool[len(sub)-4].add(sub)
ledgers=list(map(set,itertools.combinations('a0 a1 a2 a3 a4 e1 e2 e3 o1 o2 o3'.split(),3)))
def old(n):return 70*(F(1,4)-F(1,4+n))
raw=[];summary=[]
for k,subsets in sorted(pool.items()):
    assert len(subsets)==math.comb(3,k)
    vals=[]
    for book in ledgers:
        W=[old(len(s-book)) for s in subsets]
        j=len(book&{'a2','a3','a4'})
        assert (variance(W)>0)==(0<k<3 and 0<j<3)
        assert variance(W)/2==sum((a-b)**2 for a in W for b in W)/(4*len(W)**2)
        vals.append(variance(W)/2)
        raw.append([k,'+'.join(sorted(book)),j,min(W),max(W),mean(W),vals[-1]])
    summary.append([k,len(subsets),len(vals),sum(v>0 for v in vals),mean(vals),float(mean(vals))])
save('ledger','k known h minW maxW meanW area',raw)
save('history','k states ledgers positive_area mean_area mean_area_decimal',summary)
print('historical areas',summary)
# Analytical controls. m potential records per group, k=m, known group sizes.
# No private overlap with candidates. All precisions are pre-candidate.
def value(t,u,m,j):
    return (F(1,t)-F(1,t+j)+F(1,u)-F(1,u+m-j))/4
def moments(m,t,u):
    den=math.comb(2*m,m)
    # avoid giant common denominators at large m by using compensated sums
    P=[math.comb(m,j)**2/den for j in range(m+1)]
    V=[float(value(t,u,m,j)) for j in range(m+1)]
    assert abs(math.fsum(P)-1)<1e-13
    avg=math.fsum(p*v for p,v in zip(P,V))
    fine=math.fsum(p*(v-avg)**2 for p,v in zip(P,V))
    gap=F(m,4)*(F(1,t*(t+m))-F(1,u*(u+m)))
    assert gap==value(t,u,m,m)-value(t,u,m,0)
    block=float(gap**2/4)
    assert (block==0)==(t==u)
    if m<=10:
        xs=[(F(math.comb(m,j)**2,den),value(t,u,m,j)) for j in range(m+1)]
        assert abs(float(sum(p*v*v for p,v in xs)-sum(p*v for p,v in xs)**2)-fine)<1e-14
    return avg,fine,(V[0]+V[-1])/2,block
rows=[]
for t,u in [(1,1),(1,4)]:
    for m in [1,2,3,10,100,1000]:
        avg,var,ab,vb=moments(m,t,u)
        # one common mean, same national target. Common prior precision one, same private counts.
        T=t+u-1
        single=float(F(1,T)-F(1,T+m))
        for name,a,v in [('M0',single,0),('M1',avg,var),('M2',single,0),('M3',ab,vb)]:
            rows.append([name,t,u,m,a,v,v/2])
        print(t,u,m,'M1 M3',var/2,vb/2)
save('controls','model t1 t2 m meanW varW area',rows)
# Same M3 production and marginal inclusion chances, different within-block composition.
mix=[]
for t,u in [(1,1),(1,4)]:
    m=10
    for j in range(m//2+1):
        a,b=value(t,u,m,j),value(t,u,m,m-j)
        assert (a==b)==(j*2==m or t==u)
        mix.append([t,u,m,j,m-j,a,b,(a-b)**2/8])
save('mix','t1 t2 m group1_in_batch1 group1_in_batch2 W1 W2 area',mix)
# Test the minimum-coverage boundary, including sublinear growth.
scale=[]
for m in (10,100,1000,10000):
    for j in sorted({0,1,math.isqrt(m),m//10,m//2}):
        t,u=1,4
        gap=value(t,u,m,m-j)-value(t,u,m,j)
        assert gap==F(m-2*j,4)*(F(1,(t+j)*(t+m-j))-F(1,(u+j)*(u+m-j)))
        scale.append([m,j,float(gap),float(gap**2/8)])
save('floor','m j Wgap area',scale)
# Independent check via integration of piecewise linear participation payoffs.
def check_area(values):
    mu=mean(values)
    knots=sorted(set([F(0),mu,*values]))
    def D(c):return mean([max(w-c,0) for w in values])-max(mu-c,0)
    return sum((r-l)*(D(r)+D(l))/2 for l,r in zip(knots,knots[1:]))
for k,ss in pool.items():
    for book in ledgers:
        values=[old(len(s-book)) for s in ss]
        assert check_area(values)==variance(values)/2
print("660 integrated ledgers exact; floor identity passed")
# Old autonomous-join contrast in the A-absent branch, keeping refusals and optional purchase.
# No prices chosen: threshold surfaces summarized by the whole range of q.
rows=[]
for k,ss in sorted(pool.items()):
    ranges=Counter()
    for book in ledgers:
        values=[old(len(s-book)) for s in ss]
        ranges[min(values),max(values)]+=1
    for (lo,hi),freq in sorted(ranges.items()):
        rows.append([k,lo,hi,freq,int(hi>lo)])
save('option','k minW maxW ledger_count identity_can_matter',rows)
