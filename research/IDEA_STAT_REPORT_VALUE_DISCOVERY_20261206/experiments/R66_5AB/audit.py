"""Researcher-only diagnostic. No prediction or action data are generated."""
from collections import Counter
from market import *
import csv
def gains(w,i):
    x=SAMPLE[w['sample']]
    t=w['types'][ABC[i]]
    for pair in ('00','01','10','11'):
        def surplus(v):
            mask=bits(pair[:i]+v+pair[i:])
            return max(0,t['weight']*scenario(x,mask,i)['reduction']-w['price'])
        yield surplus('1')-surplus('0')
def run():
    out=csv.writer(open('audit.csv','w',newline=''),lineterminator='\n')
    out.writerow('cell zone need hidden_zones pivotal_peer_states gross_increment_at_weight6 switch fixed_no_value fixed_net_cost'.split())
    for j,x in enumerate(SAMPLE):
        n=x['need'];target=x['target']
        hidden=sum(k<2 or r<5 for _,r,k in x['base'])
        z='1'*(n-1)+'0'*(3-n)
        gross=6*(scenario(x,bits('1'+z),0)['reduction']-scenario(x,bits('0'+z),0)['reduction'])
        assert abs(gross)<1e-9 if hidden==1 else gross>0
        counts=Counter()
        for w in generate():
            if w['sample']!=j:continue
            for i in range(3):
                g=list(gains(w,i));cost=w['types'][ABC[i]]['cost']-w['reward']
                assert min(g)==0 and cost>0
                assert all(abs(v)<1e-12 for v,m in zip(g,[0,1,1,2]) if m!=n-1)
                counts['switch' if max(g)>cost else ('zero' if max(g)==0 else 'cost')]+=1
        out.writerow([x['cell'],target,n,hidden,['00','01/10','11'][n-1],round(gross,6),counts['switch'],counts['zero'],counts['cost']])
if __name__=='__main__':run()
