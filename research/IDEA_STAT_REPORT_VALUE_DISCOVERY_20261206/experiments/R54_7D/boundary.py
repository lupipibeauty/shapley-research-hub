"""R54-7D: cap crossing, using exact equilibria from audit.py."""
from solve import *
out=csv.writer(open("boundary.csv","w"))
out.writerow("k l q cap_gap_at_base dropC dropA direct feedback total".split())
summary=Counter()
for row in csv.DictReader(open('exact.csv')):
 if (row['a'],row['c'])!=('4','6'):continue
 k,l=map(int,(row['k'],row['l']))
 q,x,y,X,Y,D,R,T=[F(row[j]) for j in 'q X0 Y0 X1 Y1 direct feedback net'.split()]
 def cap(s):
  return sum(m*pos(v+x*(w-v)-6) for (v,w),m in types(k,l,s,q).items())/165
 gap=(cap('id')-cap('count'))/6
 assert gap>=0 and (gap>0)==(Y<y)
 d=pos(H-q)-pos(L-q)
 assert (X<x)==(gap>0 and d>0 and pos(L-q)+d*y>0 and pos(L-q)+d*(y-gap)<4)
 assert D>=0 and R<=0 and D+R==T
 summary[gap>0,X<x,T<0]+=1
 out.writerow([k,l,q,gap,y-Y,x-X,D,R,T])
print(summary)
