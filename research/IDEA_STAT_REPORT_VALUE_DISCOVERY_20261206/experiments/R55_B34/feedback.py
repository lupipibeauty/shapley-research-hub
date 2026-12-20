"""Run in R55_B34. Uses unmodified archived inputs. Python 3.10+."""
from fractions import Fraction as F
from itertools import combinations,product
from collections import defaultdict,Counter
from functools import cache
import csv,json
P=F(15,2)
def pos(x):return max(F(),x)
def avg(v):return sum(v,F())/len(v)
def mix(x,a,b):return a+x*(b-a)
@cache
def W(n):return F(70,4)-F(70,4+n)
H=list(map(set,combinations('a0 a1 a2 a3 a4 e1 e2 e3 o1 o2 o3'.split(),3)))
groups=defaultdict(set)
for f,k,r,s in json.load(open('../R54_7C/input.json')):
 for d in ('','D'):
  a,b,c,e=[frozenset(s[i+d]) for i in ('','A','C','AC')]
  assert a<=c<=e and a<=b<=e
  groups[len(c)-4,len(e)-5].add((a,b,c,e))
@cache
def types(k,l):
 states=sorted(groups[k,l],key=lambda v:tuple(sorted(s) for s in v))
 books=[tuple(tuple(W(len(s-h)) for s in v) for v in states) for h in H]
 assert all(Counter(b[i] for b in books)==Counter(b[0] for b in books) for i in range(len(states)))
 assert all((a[2]-b[2])*(a[3]-b[3])>=0 for book in books for a,b in combinations(book,2))
 return Counter(tuple(sorted(b)) for b in books)
@cache
def M(n):
 vals=[W(len(n-h)) for h in H]
 return avg([pos(v-P) for v in vals]),P*F(sum(v>=P for v in vals),165)
@cache
def profile(k,l,q,x):
 t=types(k,l)
 a,b,c,e=next(iter(groups[k,l]))
 for v in (a,b):assert M(v)[0]==0
 independent=[mix(x,m,n) for m,n in zip(M(c),M(e))]
 out=[F() for i in range(8)]
 for book,freq in t.items():
  row=[]
  for a0,b0,w,z in book:
   assert max(a0,b0)<=P
   g=mix(x,pos(w-q),pos(z-q));u=mix(x,pos(w-P),pos(z-P))
   exitpay=P*mix(x,int(a0>=P),int(b0>=P))
   row.append((g,u,P*mix(x,int(w>=P),int(z>=P)),q*mix(x,int(w>=q),int(z>=q)),exitpay))
  def prob(g):return min(F(1),g/6)
  m=avg([r[0] for r in row])
  for i,(g,u,pay,sale,exitpay) in enumerate(row):
   for j in range(2):
    h=prob(g if j else m)
    for a1,w in enumerate([h,h*u,h*pay+(1-h)*exitpay,h*sale+(1-h)*exitpay]):out[4*j+a1]+=freq*w
 out=[v/(165*len(row)) for v in out]
 result=[]
 for j in range(2):
  y,u,pay,sale=out[4*j:4*j+4]
  a_sale=x*q*mix(y,int(q<=F(20,7)),1)
  ipay=independent[1]*y+(1-y)*mix(x,M(a)[1],M(b)[1])
  result.append([x,y,x*y,2+x+y*(2+k)+x*y*(l-k),u,pay,independent[0]*y,ipay,a_sale+sale+pay,a_sale+sale+ipay])
 assert result[1][1]<=result[0][1]
 return result
names='A C both rows same_net same_pay independent_net independent_pay receipts_same receipts_independent'.split()
if __name__=='__main__':
 out=csv.writer(open('feedback.csv','w'),lineterminator='\n')
 out.writerow(['k','l','q']+[s+'_'+m for s in ['count','identity_fixed','identity_eq'] for m in names])
 stats=Counter()
 for r in csv.DictReader(open('../R54_7D/exact.csv')):
  if (r['a'],r['c'])!=('4','6'):continue
  k,l,q=int(r['k']),int(r['l']),F(r['q'])
  x,X=F(r['X0']),F(r['X1'])
  base,direct=profile(k,l,q,x);eq=profile(k,l,q,X)[1]
  for v,key in [(base,'Y0'),(eq,'Y1')]:
   assert v[1]==F(r[key]) and v[0]==min(1,mix(v[1],pos(F(20,7)-q),pos(F(20,3)-q))/4)
  assert X<=x
  out.writerow([k,l,q,*base,*direct,*eq])
  for i,n in enumerate(names):
   for tag,z in [('direct',direct[i]-base[i]),('feedback',eq[i]-direct[i]),('total',eq[i]-base[i])]:
    stats[n,tag,(z>0)-(z<0)]+=1
   if direct[i]>base[i]>eq[i]:stats[n,'flip']+=1
 for n in names:print(n,*[tuple(stats[n,t,j] for j in (1,0,-1)) for t in ('direct','feedback','total')],stats[n,'flip'])
