import csv,json,itertools as it
from collections import Counter
from statistics import mean
rows=[r for r in csv.DictReader(open('intervals.csv')) if r['task']=='local1' and r['fixed'] in ('A','D') and r['f']==r['r']=='2']
books=list(map(set,it.combinations('a0 a1 a2 a3 a4 e1 e2 e3 o1 o2 o3'.split(),3)))
states=[s for f,k,r,s in json.load(open('input.json')) if f.bit_count()==r.bit_count()==2]
for m in ('A','D'):
 s=[i for i in rows if i['fixed']==m]
 rev=lambda p,id: next(p*(float(i['base_buyers'])+id*float(i['idMinusCount_buyers'])) for i in s if float(i['lo'])<p<=float(i['hi'])+1e-10 and p>float(i['lo'])+1e-10)
 p0,p1=[max((rev(float(i['hi']),id),float(i['hi'])) for i in s)[1] for id in (0,1)]
 print(m,p0,p1,rev(p0,0),rev(p0,1),rev(p1,1))
 def val(k):return 70*(.25-1/(4+k))
 def sim(p):
  total=[0]*5
  for book in books:
   b=val(len(set(states[0][m])-book))
   v=[val(len(set(z[''.join(sorted(m+'C'))])-book)) for z in states]
   gain=[max(w-p,0)-max(b-p,0)-3 for w in v]
   pooled=mean(gain)>=-1e-9
   for x,w in zip(gain,v):
    informed=x>=-1e-9
    d=informed-pooled
    a=d*(int(p<=20/3)-int(p<=20/7))
    c=d*(int(w>=p)-int(b>=p))
    for j,y in enumerate([d,max(0,x)-pooled*x,a,c,p*(a+c)]):total[j]+=y
  return [x/(len(books)*len(states)) for x in total]
 for r in s:
  p=(float(r['lo'])+float(r['hi']))/2
  z=sim(p)
  assert all(abs(z[j]-float(r['idMinusCount_'+k]))<1e-8 for j,k in [(0,'join'),(1,'Cnet'),(4,'revenue')])
 print('join Cnet A_sales C_sales revenue',sim(p0),sim(p1))
