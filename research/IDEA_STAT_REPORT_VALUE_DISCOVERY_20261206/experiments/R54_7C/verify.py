from run import *
# Test all cells against the payoff directly. Test all identity realizations by symmetry in run.get.
rows=list(csv.DictReader(open('cells.csv')))
for row in rows:
 k,l=int(row['k']),int(row['l'])
 a,b=map(F,(row['start'],row['stop']))
 for q in (a+(b-a)/4,(a+b)/2,b-(b-a)/4):
  for s in ('id','count'):
   for j in (0,1):
    count=0
    for v,w in get(k,l,s,j).items():
     p=avg(max(t-q,0) for t in v)
     assert p!=3
     assert (p>3)==(response(v)>q)
     count+=w*(p>3)
    assert F(count,165)==F(row[s+'F'+str(j)])
   assert br(k,l,s,q)[0]==row[s+'Eq']
print('Checked',len(rows),'open intervals; midpoint and two interior points per interval.')
def frontier(k,s,l=3):
 return max(F(r['stop']) for r in rows if int(r['k'])==k and int(r['l'])==l and r[s+'Eq']=='in')
with open('frontier.csv','w') as f:
 w=csv.writer(f);w.writerow('k l qCount qId qAnyPublic revCount revId revAnyPublic optimistic'.split())
 for l in [2,3]:
  for k in [1,2]:
   cap=H-F(330,161)
   g=(H-F(330,143),F(9,2)) if k==1 else (cap,F(9,2))
   assert (frontier(k,'count',l),frontier(k,'id',l))==g
   assert W(5+l-3)-3>H-2 and W(4+k)-3+B(4+k)<2*min(g)+B(5+l)
   w.writerow([k,l,*g,max(g),*[B(5+l)+2*q for q in (*g,max(g),H-2)]])
print(open('frontier.csv').read())
# Closed form in the two neighboring regions. Vary only combinatorial inputs, exact rational.
def bytypes(b,M,o,h,k,base=1):
 N=b+M+o;total=binom(N,h)
 t=b+base+1-h
 q=W(t)-3
 assert q>0
 bad=[0]*4
 eps=min(W(t)-W(t-1),W(t+1)-W(t),F(1))/ (2*binom(M,k))
 for i in range(h+1):
  for j in range(h+1-i):
   num=binom(b,i)*binom(M,j)*binom(o,h-i-j)
   if not num:continue
   z=[(hg(M,j,k,x),W(b-i+k-x)) for x in range(k+1) if hg(M,j,k,x)]
   for side,p in enumerate([q-eps,q+eps]):
    bad[2*side]+=num*(sum(pr*pos(v-p) for pr,v in z)<3)
    bad[2*side+1]+=num*sum(pr*(pos(v-p)<3) for pr,v in z)
 return [F(total-m,total) for m in bad]
# h>=2, h<=b+1. At k=1 below q, count excludes books that can have all h inside b+1;
# at k=2 above q, count excludes books that always have all h inside b+2.
for b,M,o,h in [(4,3,4,3),(5,4,8,4),(9,8,6,6),(20,14,12,10),(7,5,5,2)]:
 tot=binom(b+M+o,h)
 z1=bytypes(b,M,o,h,1);z2=bytypes(b,M,o,h,2)
 test=[1-F(x,tot) for x in (binom(b,h)+M*binom(b,h-1),binom(b+1,h),binom(b,h),binom(b+2,h))]
 assert test==[z1[0],z1[1],z2[2],z2[3]]
 print('b M o h',b,M,o,h,' f1-, f2+ (count,id)',*test)
# Failed shortcut retained: one possible all-overlap realization is NOT enough to make a book decline.
for b,M,o,h,k in [(4,5,5,3,2),(6,8,7,5,3),(12,12,10,9,5),(20,25,30,14,10)]:
 tot=binom(b+M+o,h)
 z1=bytypes(b,M,o,h,k,k);z2=bytypes(b,M,o,h,k+1,k)
 naive=sum(binom(b,h-j)*binom(M,j) for j in range(k+1))
 t=b+k+1-h;q=W(t)-3
 deficits=[]
 for j in range(min(k,h)+1):
  if not binom(b,h-j):continue
  gain=sum(hg(M,j,k,x)*pos(W(t-1+j-x)-q) for x in range(j+1))-3
  if gain<0:deficits.append(j)
 bad=sum(binom(b,h-j)*binom(M,j) for j in deficits)
 test=[1-F(x,tot) for x in (bad,binom(b+k,h),binom(b,h),binom(b+k+1,h))]
 assert test==[z1[0],z1[1],z2[2],z2[3]]
 print('b M o h k',b,M,o,h,k,'failed shortcut',1-F(naive,tot),'j failing',deficits,'exact k count/id',*test[:2])
print('all corrected identities passed')
# Distinguish C's own value of information, a forced A, and changes in strategic coordination.
for k in [1,2]:
 for q in [F(22,5),F(23,5)]:
  print('k,q',k,q)
  for s in ['count','id']:
   eq,f,g=br(k,3,s,q)
   print(s,eq,f,g,'low A,C,AC,Cnet,Anet,n,B,extra',*outcomes(k,3,s,q,int(eq=='in')))
   print('fixed A absent Cnet',at(k,3,s,0,q)[2],'fixed A present Cnet',at(k,3,s,1,q)[2])
