import csv
from study import *
# Direct replay: take each prior state and conditional message probability,
# integrate submission costs, compute purchases at posted prices.
def audit():
 mat={}
 for r in csv.DictReader(open('signals.csv')):
  key=tuple(r[k] for k in ['task','rule','model','policy'])
  mat.setdefault(key,[]).append([float(r['n%d%d'%tuple(n)]) for n in S])
 results={}
 for r in csv.DictReader(open('markets.csv')):
  task,rule,model,k=key=tuple(r[n] for n in ['task','rule','model','policy'])
  d={j:float(r[j]) for j in list(r)[4:]}
  p,q,R=d['p'],d['q'],d['cash_if_join']
  a,b,c0,c1,b0,b1=design(rule,task)
  M=Ms[k] if k in Ms else np.array(mat[key])
  assert np.allclose(M.sum(0),1,atol=1e-8,rtol=0) and np.min(M)>=0
  if k=='within':
   for row in M:assert len(set(S[row>1e-9].sum(1)))<=1
  acc=np.zeros(7)
  for m in M:
   if m.sum()<1e-10:continue
   threshold=R+sum(m[i]*(max(c1[i]-q,0)-max(c0[i]-p,0)) for i in range(N))/m.sum()*(model!='1')
   y=np.clip(threshold/L,0,1)
   for i in range(N):
    for prob,x,z,fee,rows,paid,cost in [(1-y,c0[i],b0[i],p,a[i].sum(),0,0),(y,c1[i],b1[i],q,b[i].sum(),R,y*L/2)]:
     sales=fee*(x>=fee)+p*(z>=p)
     use=x*(x>=fee)+z*(z>=p)
     acc+=m[i]/N*prob*np.array([y,rows,x+z,sales,paid,sales-paid,use-cost])
  assert np.max(abs(acc-[d[v] for v in 'join rows report_value sales cash_paid profit welfare'.split()]))<1e-8
  results[key]=d['profit']
 assert len(results)==144
 for t,r,m,k in results:
  val=lambda j:results[t,r,m,j]
  assert val('free')+eps>=max(val('late'),val('within'))
  assert val('within')+eps>=max(val('count'),val('hist'),val('full'))
  if m=='1':assert abs(val(k)-val('late'))<1e-8
  if m=='3':assert val(k)+eps>=results[t,r,'2',k]
 print('144 policies replayed; sales, cash, report value, participation, rows, profit, welfare and feasible-set order OK')
def target():
 out=csv.writer(open('cost.csv','w'),lineterminator='\n')
 out.writerow('rule model p q target r cash revenue_gap_at_fixed_output net_procurement sales profit'.split())
 # Match production state-by-state, before any signal. p=0.5 also common optimum.
 # q=0 minimizes cash and net cost for fixed p and target 1/2; r stays positive.
 for rule in ['AND','OR','mix','ind']:
  a,b,c0,c1,b0,b1=design(rule,'different')
  for model in (1,2,3):
   p=.5;q=0 if model==3 else p
   def costs(q):
    G=(np.maximum(0,c1-q)-np.maximum(0,c0-p)).mean()*(model!=1)
    r=1-G
    gap=.5*(p*(c1>=p)-q*(c1>=q)).mean()
    return r,gap
   r,gap=costs(q)
   for z in np.unique(np.r_[0,p,c1[c1<=p]]):
    if model!=3:continue
    R,D=costs(z)
    assert R>=r-1e-9 and .5*R+D>=.5*r+gap-1e-9
   sales=.5*np.mean(p*(c0>=p)+p*(b0>=p)+q*(c1>=q)+p*(b1>=p))
   out.writerow([rule,model,p,q,.5,r,r/2,gap,r/2+gap,sales,sales-r/2])
def isolate():
 # C completes both records in each region. Only fallback availability varies.
 out=csv.writer(open('fallback.csv','w'),lineterminator='\n')
 out.writerow('backup mean_exit_value mean_exit_surplus M2_cash M3_cash M3_net_cost'.split())
 for j in (0,1,2):
  n=np.minimum(S[:,0],j)
  v=V(n);p=.5;w=V(2)
  u=np.maximum(v-p,0).mean()
  out.writerow([j,v.mean(),u,.5*(1-(w-p)+u),.5*(1-w+u),.5*(1-w+u+p)])
if __name__=='__main__':audit();target();isolate()
