from solve import SAMPLE,scenario,product,run,csv
from collections import Counter
with open('outcomes.csv','w') as f:
 out=csv.writer(f);out.writerow('cell rates publish mean_contributions platform outside firms welfare'.split())
 for s in SAMPLE:
  for rates in run(s)[-1].split():
   r=list(map(float,rates.split('/')))
   m=Counter()
   for types in product(list(product((4,6),(.25,.55))),repeat=3):
    a=[]
    for i,(w,c) in enumerate(types):
     b,d=r[i-1],r[i-2]
     delta=0
     for j,k in product((0,1),repeat=2):
      mask=[0]*3;mask[i-1]=j;mask[i-2]=k
      def surplus(v):
       mask[i]=v
       return max(0,w*scenario(s,mask,i)['reduction']-1)
      delta+=(b if j else 1-b)*(d if k else 1-d)*(surplus(1)-surplus(0))
     assert abs(delta-c+.1)>1e-9
     a.append(int(delta>c-.1))
    ext=int(sum(a)>=s['need'])
    gross=[w*scenario(s,a,i)['reduction'] for i,(w,c) in enumerate(types)]
    buy=[int(v>=1) for v in gross];cost=sum(v*t[1] for v,t in zip(a,types))
    for i,v in enumerate(a):m[i]+=v/64
    profit=sum(buy)+ext-.1*sum(a)
    u=sum(max(v-1,0) for v in gross)+.1*sum(a)-cost
    sw=sum(v*b for v,b in zip(gross,buy))+2*ext-cost
    assert abs(sw-u-profit-ext)<1e-8
    for i,v in enumerate([ext,sum(a),profit,ext,u,sw]):m[str(i)]+=v/64
   assert r==[m[i] for i in range(3)]
   out.writerow([s['cell'],rates]+[round(m[str(i)],6) for i in range(6)])
