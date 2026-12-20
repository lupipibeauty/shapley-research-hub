from fractions import Fraction as F
from itertools import product
from csv import writer
def avg(a):return sum(a,F())/len(a)
S=list(product(range(3),repeat=2))
V=lambda x:F(x,1+x)
p=F(1,2)
def calc(key):
 def cond(i,fn):return avg([fn(s) for s in S if key(i)==key(s)])
 e=[cond(i,lambda s:int(s[0]>0)) for i in S]
 h=[cond(i,lambda s:p*((s[0]>0)+(s[1]>0))) for i in S]
 g=[cond(i,lambda s:max(F(),V(s[0])-p)) for i in S]
 cov=lambda a,b:avg([(x-avg(a))*(y-avg(b)) for x,y in zip(a,b)])
 v=cov(e,e);A=cov(e,[x-y for x,y in zip(h,g)])
 d=A/(2*v) if v else F()
 r=(avg(h)-avg(g))/2-d*avg(e)
 assert r>=0 and 0<=d<=p
 y=[(r+gi+d*ei)/2 for gi,ei in zip(g,e)]
 profit=avg([a*(hi-d*ei-r) for a,hi,ei in zip(y,h,e)])
 prior=(avg(h)+avg(g))**2/8+cov(h,g)/2
 assert profit-prior==(d*A-d*d*v)/2
 return v,A,d,p-d,r,avg(y),prior,profit
with open('mechanism.csv','w') as f:
 w=writer(f);w.writerow('policy var_e cov_e_h_minus_g discount q r join M2 M3'.split())
 for k,fn in [('late',lambda s:0),('count',sum),('hist',sorted),('full',lambda s:s)]:w.writerow([k,*calc(fn)])
# AND, no sale on refusal. Full state cash can attain Jensen upper.
with open('contingent.csv','w') as f:
 w=writer(f);w.writerow('task p upper_M1 upper_M23 min_r_M2 max_r_M2'.split())
 for name,j in [('different',1),('same',0)]:
  for z in [F(0),p,F(2,3)]:
   arr=[(V(s[0]),z*(V(s[j])>=z)) for s in S]
   u=avg([(v+b)**2/8 for v,b in arr])
   m=avg([(z*(v>=z)+b)**2/8 for v,b in arr])
   cash=[(z*(v>=z)+b-max(v-z,0))/2 for v,b in arr]
   if z==p:
    assert min(cash)>=0
    assert u==avg([((max(v-z,0)+r)/2)*(z*(v>=z)+b-r) for (v,b),r in zip(arr,cash)])
   w.writerow([name,z,m,u,min(cash),max(cash)])
