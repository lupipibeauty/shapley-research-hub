from fractions import Fraction as F
from itertools import product
from collections import Counter
import csv,math
def W(t,u,m,j):return (F(1,t)-F(1,t+j)+F(1,u)-F(1,u+m-j))/4
def sign(a):return (a>0)-(a<0)
out=csv.writer(open('mirror.csv','w',newline=''),lineterminator='\n')
out.writerow('m j tC1 tC2 tB1 tB2 count_B detailed_B difference'.split())
cnt=Counter()
for m in [1,2,3,10,100,1000,10000]:
 for j in sorted({i for i in [0,1,math.isqrt(m),m//10,m//2] if i<=m//2}):
  for (t,u),(v,w) in product([(1,1),(1,4),(4,1)],repeat=2):
   c,d=[W(t,u,m,a) for a in [j,m-j]]
   b,e=[W(v,w,m,a) for a in [j,m-j]]
   base=(c+d)*(b+e)/4
   full=(c*b+d*e)/2
   assert full-base==(c-d)*(b-e)/4
   assert sign(full-base)==sign((u-t)*(w-v)*(m-2*j))
   out.writerow([m,j,t,u,v,w,base,full,full-base])
   cnt[sign(full-base)]+=1
print(cnt)
