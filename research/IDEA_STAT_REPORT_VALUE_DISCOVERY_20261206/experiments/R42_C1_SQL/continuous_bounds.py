import run as r
from fractions import Fraction as F
import json
out={}
for state,V in r.V.items():
    modes={}
    for mode in ('cash','discount','mixed'):
        rows=[]
        for m,(wa,wb) in V.items():
            if mode=='discount' and m&4:continue
            costs=sum(r.c[i] for i in range(3) if m>>i&1)
            if mode=='cash':
                upper=max(wa+wa if wa<=wb else wb+wb,wa,wb)-costs
            else:
                upper=max(sum(min(p,w) if m>>i&1 else (p if w>=p else 0) for i,w in enumerate((wa,wb)))-costs for p in (F(0),wa,wb))
            rows.append((r.label(m),upper))
        modes[mode]={'upper':str(max(x[1] for x in rows)),'by_coalition':{x:str(y) for x,y in rows}}
    e=F(1,1000)
    if state=='missing':
        p=V[5][1]; q=V[5][0]-2-e
        mix=r.equilibria(state,p,(0,0,3+e),(p-q,0))
        p2=V[1][1];q2=V[1][0]-2-e
        disc=r.equilibria(state,p2,(0,0,0),(p2-q2,0))
        multi=r.equilibria(state,16,(0,0,0),(14,3))
    else:
        p=V[1][1]; q=V[1][0]-2-e
        mix=r.equilibria(state,p,(0,0,0),(p-q,0));disc=mix
        multi=r.equilibria(state,20,(0,0,0),(15,5))
    modes['feasible_near_bounds']={'mixed':mix,'discount':disc,'strict_multiple_NE':multi}
    out[state]=modes
print(json.dumps(out,default=str,indent=2)); (r.P/'continuous_bounds.json').write_text(json.dumps(out,default=str,indent=2))
