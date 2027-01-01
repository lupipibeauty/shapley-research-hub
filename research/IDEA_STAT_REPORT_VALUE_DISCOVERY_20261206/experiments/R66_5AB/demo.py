"""One scripted transaction. No external calls or model behavior."""
import json
from market import *
w=next(generate())
m=Market(w,0)
print('仅给B的输入',json.dumps(packet(w,0,'B'),ensure_ascii=False))
print('B核验基础覆盖',m.request('B','coverage'))
for mask in ['000','010','100','110','101','111']:
    s=m.request('B','scenario',mask)
    value=w['types']['B']['weight']*s['reduction']
    print(mask,'报告毛价值',round(value,5),'扣价后购买剩余',round(max(0,value-w['price']),5))
for mask in ['100','110']:
    sim=Market(w,0)
    for k,v in zip(ABC,bits(mask)):sim.commit(k,v)
    for k in ABC:
        o=sim.offer(k)
        sim.buy(k,int(o['reduction']*w['types'][k]['weight']>=o['price']))
    print('脚本授权与按价值购买的算例',mask,sim.settle())
