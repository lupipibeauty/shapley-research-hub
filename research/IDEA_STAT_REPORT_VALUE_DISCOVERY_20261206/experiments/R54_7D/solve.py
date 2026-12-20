from run import *
def types(k,l,s,q):
 p=list(groups[k,l])
 if s=='id':p=p[:1]
 return Counter(tuple(avg(pos(W(len(z[j]-b))-q) for z in p) for j in (0,1)) for b in books)
def solve(k,l,s,q,a,c,N=1):
 t=types(k,l,s,q)
 low=pos(L-q);d=H-q-low
 def A(y):return max(0.,min(1.,(low+d*y-2+a/2)/a))
 def calc(x):
  x=1-(1-x)**N;u=y=0.
  for (v,w),m in t.items():
   g=float(v)+x*float(w-v);g=g-3+c/2;h=max(0.,min(1.,g/c))
   y+=h*m;u+=m*h*(g-h*c/2)
  return y/165,u/165
 x=0.;z=1.
 for i in range(1000):
  x,z=A(calc(x)[0]),A(calc(z)[0])
  if abs(z-x)<1e-13:break
 y,u=calc(x)
 rho=N*d/a*sum(float(w-v)*m for (v,w),m in t.items() if v<3+c/2)/165/c
 X=1-(1-x)**N;n=2+X+y*(2+k)+X*y*(l-k)
 return [x,y,X*y,n,u,rho,z-x],calc
if __name__=='__main__':
 w=csv.writer(open('results.csv','w'));w.writerow(['k','l','q','a','c']+[s+i for s in ['base','id'] for i in 'A C AC n U rho gap'.split()]+['direct','feedback','total'])
 cases={(int(r['k']),int(r['l']),F(r['midpoint'])) for r in csv.DictReader(open('cells.csv'))}|{(k,3,q) for k in (1,2) for q in [F(22,5),F(23,5)]}
 for k,l,q in sorted(cases):
  for a,c in [(4,6),(3,6),(4,5),(4,4)]:
   b,_=solve(k,l,'count',q,a,c);i,g=solve(k,l,'id',q,a,c)
   u=g(b[0])[1]
   assert u>=b[4]-1e-10
   w.writerow([k,l,str(q),a,c,*map(float,b+i),u-b[4],i[4]-u,i[4]-b[4]])
