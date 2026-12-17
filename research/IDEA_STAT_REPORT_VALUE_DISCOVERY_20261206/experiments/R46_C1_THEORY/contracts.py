"""Check all integer prices and relevant transfer breakpoints, in units of 1/225.
Two channels are the analytic witnesses. The grid does not prove global optimality."""
from pathlib import Path
import csv
D=225
c=18
def best(p,ext,losses,kind):
    # q is the price paid when contributing. For a given q all thresholds
    # for the cash component follow directly from the participation condition.
    base=max(D-p,0)
    result=(3*(p if p<=D else 0),-1,-1,0,0)
    for q in ([p] if kind=='cash' else range(p+1)):
        z=[c+base-max(D-loss-q,0) for loss in losses]
        for s in ({0} if kind=='discount' else {0,*z}):
            if s<0:continue
            enter=sum(s>=a for a in z)
            both=sum(s>=a and D-loss>=q for a,loss in zip(z,losses))
            revenue=(3-enter)*(p if p<=D else 0)+enter*(ext-s)+q*both
            result=max(result,(revenue,q,s,enter,both))
    return result
rows=[]
for mode in ['common','identity']:
    for tag,L in [('partition',[0,0,75]),('random',[0,50,50])]:
        for kind in ['cash','discount','mixed']:
            for p in range(D+1):
                ext=180 if mode=='identity' else p if p<=180 else 0
                r,q,s,e,b=best(p,ext,L,kind)
                rows.append([mode,tag,kind,p,r,q,s,e,b])
with Path(__file__).with_name('contracts.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['mode','tag','reward','p225','profit675','q225','s225','join_types','join_and_buy'])
    w.writerows(rows)
for mode in ('common','identity'):
    for kind in ('cash','discount','mixed'):
        r=max(x[4] for x in rows if x[0]==mode and x[2]==kind)
        print(mode,kind,r,'/675')
        assert r==({'cash':864,'discount':876,'mixed':876} if mode=='common' else {'cash':996,'discount':1011,'mixed':1011})[kind]
