from solve import *
cases=[]
w=csv.writer(open('exact.csv','w'));w.writerow('k l q a c X0 Y0 U0 X1 Y1 U1 direct feedback net'.split())
stats=defaultdict(Counter)
for r in csv.DictReader(open('results.csv')):
 k,l,a,c=[int(r[m]) for m in ('k','l','a','c')];q=F(r['q']);d=pos(H-q)-pos(L-q)
 if (a,c)==(4,6):cases.append((k,l,q))
 def exact(s,key):
  x=F(r[key+'A']);t=types(k,l,s,q);lo=3-F(c,2)
  def fun(x):
   y=u=sl=0
   for (v,z),m in t.items():
    g=v+x*(z-v)-lo
    h=min(1,pos(g)/c)
    y+=m*h;u+=m*h*(g-h*F(c,2))
    if 0<g<c:sl+=m*(z-v)/c
   return F(y,165),F(u,165),F(sl,165)
  def best(y):return (pos(L-q)+d*y-2+F(a,2))/a
  y,u,sl=fun(x)
  X=min(1,pos((best(y)-d*sl*x/a)/(1-d*sl/a)))
  Y,U,_=fun(X)
  assert min(1,pos(best(Y)))==X and abs(float(U)-float(r[key+'U']))<1e-10 and float(r[key+'rho'])<1
  return X,Y,U,fun
 x,y,u,_=exact('count','base');X,Y,U,g=exact('id','id')
 v=g(x)[1]
 assert v>=u
 if c==6:assert Y<=y and X<=x
 w.writerow([k,l,q,a,c,x,y,u,X,Y,U,v-u,U-v,U-u])
 stats[a,c]['loss' if U<u else 'gain' if U>u else 'same']+=1
 stats[a,c]['fall' if Y<y else 'rise' if Y>y else 'steady']+=1
for e,t in stats.items():print(e,t)
out=csv.writer(open('scale.csv','w'));out.writerow(['k','l','q','N']+[p+i for p in ['base','id'] for i in 'A C AC n U rho gap'.split()]+['total'])
for N in [1,2,5,10,30,100]:
 stats=Counter()
 for k,l,q in cases:
  b,_=solve(k,l,'count',q,4,6,N);i,_=solve(k,l,'id',q,4,6,N)
  assert max(b[-1],i[-1])<1e-11
  diff=i[4]-b[4];out.writerow([k,l,q,N,*map(float,b+i),diff])
  stats['loss' if diff<-1e-9 else 'gain' if diff>1e-9 else 'same']+=1
  if (k,l,q)==(0,2,F(239,84)):print(N,1-(1-b[0])**N,1-(1-i[0])**N,diff)
 print(N,stats)
