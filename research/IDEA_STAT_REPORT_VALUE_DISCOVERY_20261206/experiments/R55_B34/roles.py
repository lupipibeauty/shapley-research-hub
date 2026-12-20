from feedback import *
from itertools import combinations_with_replacement
# Enumerate all feasible nested count pairs with <=8 records as a structural envelope.
# Purchase regions divided by breakpoints. Deterministic theorem covers all real prices.
def roles():
 f=csv.writer(open('roles.csv','w'),lineterminator='\n')
 f.writerow('p q state_pairs exit_positive_pairs opposite tiedB_differentC fixed_exit_opposite'.split())
 vals=[W(i) for i in range(9)]
 for p in vals:
  for q in vals:
   if q>p:continue
   n=ex=opp=tied=fix=0
   for (a,b),(c,d) in combinations(combinations_with_replacement(vals,2),2):
    B=pos(b-p)-pos(a-p);D=pos(d-p)-pos(c-p)
    C=pos(b-q)-pos(a-p);E=pos(d-q)-pos(c-p)
    assert (B-D)*(C-E)>=0
    if q==p:assert B==C and D==E
    n+=1;ex+=max(a,c)>p;opp+=(B-D)*(C-E)<0
    tied+=B==D and C!=E;fix+=(a==c and (B-D)*(C-E)<0)
   f.writerow([p,q,n,ex,opp,tied,fix])
 # Arbitrary two branches: smallest candidate set allowing crossed unknown counts.
 out=csv.writer(open('nested.csv','w'),lineterminator='\n')
 out.writerow('M k l h possible_profiles crossing'.split())
 for m in range(1,9):
  for k,l in combinations_with_replacement(range(m+1),2):
   for h in range(m+1):
    # h known; choose unknown counts x in k, y in l-k, z in remainder.
    v={(x,x+y) for x in range(k+1) for y in range(l-k+1) if 0<=m-h-x-y<=m-l}
    cross=any((x-u)*(y-w)<0 for (x,y),(u,w) in combinations(v,2))
    assert cross==(k>=1 and l-k>=2 and m-l>=1 and 2<=h<=m-2)
    out.writerow([m,k,l,h,len(v),int(cross)])
 print('B3: 45 price pairs, 990 report pairs each; nested profile iff checked through M=8')
if __name__=='__main__':roles()
def crossing():
 out=csv.writer(open('crossing.csv','w'),lineterminator='\n')
 out.writerow('q p x_lower_open x_upper_open midpoint delta_C delta_B'.split())
 # Stylized M=4, H has two candidates and one fixed record.
 # Two nested source states from set operations. Values, not prices, determine boundaries.
 h={0,1,'b'}
 base={'b','c','d','e'}
 states=[({0},{0,2,3}),({2},{0,1,2})]
 ns=[(len((base|s)-h),len((base|t|{'a'})-h)) for s,t in states]
 assert ns==[(3,6),(4,5)]
 a=W(4)-W(3);b=W(6)-W(5)
 for q in (F(22,5),F(23,5)):
  for p in (W(3),(W(3)+W(4))/2,W(4)):
   lo=(W(4)-p)/(W(4)-p+b);hi=a/(a+b)
   x=(lo+hi)/2
   def payoff(q,i,j):return mix(x,pos(W(i)-q),pos(W(j)-q))
   g=[payoff(q,*s) for s in ns];u=[payoff(p,*s) for s in ns]
   assert max(g)<6 and (p==W(3) or (g[0]<g[1] and u[0]>u[1]))
   out.writerow([q,p,lo,hi,x,g[0]-g[1],u[0]-u[1]])
if __name__=='__main__':crossing()
