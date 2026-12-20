from feedback import *
import feedback as fb
def prices():
 out=csv.writer(open('price.csv','w'),lineterminator='\n')
 out.writerow('k l q direct_p0 total_p0 direct_p1 total_p1 first_boundary'.split())
 for r in csv.DictReader(open('feedback.csv')):
  a,b,c=[F(r[p+'_same_net']) for p in ['count','identity_fixed','identity_eq']]
  if not b>a>c:continue
  k,l,q=int(r['k']),int(r['l']),F(r['q'])
  x,X=F(r['count_A']),F(r['identity_eq_A'])
  fb.P=W(4);fb.M.cache_clear();fb.profile.cache_clear()
  u,v=profile(k,l,q,x);w=profile(k,l,q,X)[1]
  slopes=[(b-a,v[4]-u[4]),(c-a,w[4]-u[4])]
  end=min([W(4)]+[P+(W(4)-P)*i/(i-j) for i,j in slopes if i*j<0])
  out.writerow([k,l,q,b-a,c-a,v[4]-u[4],w[4]-u[4],end])
  print(k,l,q,float(end))
 fb.P=P;fb.M.cache_clear();fb.profile.cache_clear()
def paths():
 out=csv.writer(open('paths.csv','w'),lineterminator='\n')
 out.writerow('k l q rule policy individual success C Bsame Bindependent max_root_gap Bsame_at_count_success'.split())
 stats=Counter()
 for r in csv.DictReader(open('feedback.csv')):
  k,l,q=int(r['k']),int(r['l']),F(r['q'])
  t=types(k,l)
  vals=Counter()
  for book,m in t.items():
   pairs=[(pos(v-q),pos(w-q)) for _,_,v,w in book]
   vals[0,avg([i for i,j in pairs]),avg([j for i,j in pairs])]+=m
   for i,j in pairs:vals[1,i,j]+=F(m,len(book))
  for rule in ['one','AND','OR']:
   results=[]
   for policy in (0,1):
    z=[(float(i),float(j-i),float(m/165)) for (s,i,j),m in vals.items() if s==policy]
    def evaluate(x):
     p={'one':x,'AND':x*x,'OR':x*(2-x)}[rule]
     y=sum(w*min(1,(i+p*d)/6) for i,d,w in z)
     return p,y,min(1,mix(y,float(pos(F(20,7)-q)),float(pos(F(20,3)-q)))/4)
    low,high=0.,1.
    for n in range(3000):
     low=evaluate(low)[2];high=evaluate(high)[2]
     if high-low<1e-13:break
    assert high-low<1e-10
    p,y,_=evaluate(low)
    if rule=='one':assert abs(low-float(F(r[['count_A','identity_eq_A'][policy]])))<1e-10
    if policy==0:p0=p
    def bval(prob):
     B=0.
     for book,m in t.items():
      gs=[mix(prob,float(pos(v-q)),float(pos(w-q))) for _,_,v,w in book]
      us=[mix(prob,float(pos(v-P)),float(pos(w-P))) for _,_,v,w in book]
      B+=m/165*sum(u*min(1,(g if policy else sum(gs)/len(gs))/6) for u,g in zip(us,gs))/len(gs)
     return B
    B=bval(p)
    i,j,s,h=next(iter(groups[k,l]))
    ind=y*mix(p,float(M(s)[0]),float(M(h)[0]))
    if rule=='one':assert abs(B-float(F(r[['count_same_net','identity_eq_same_net'][policy]])))<1e-10
    out.writerow([k,l,q,rule,policy,low,p,y,B,ind,high-low,bval(p0)])
    results.append((B,bval(p0),p))
   (b,_,p0),(B,d,p)=results
   assert p<=p0+1e-10 and B<=d+1e-10
   stats[rule,'flip']+=int(d>b+1e-10 and B<b-1e-10)
   stats[rule,'pfall']+=p<p0-1e-10
   stats[rule,'loss']+=B<b-1e-10
 print(stats)
if __name__=='__main__':prices();paths()
