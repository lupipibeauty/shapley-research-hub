import study as st
from study import *
def outcomes(rule,task,model,k,p,q,r,M):
 a,b,c0,c1,b0,b1=design(rule,task)
 g=np.maximum(c1-q,0)-np.maximum(c0-p,0) if model>1 else np.zeros(N)
 assert np.max(abs(M.sum(0)-1))<1e-8 and M.min()>=0
 y=(M@g/M.sum(1)+r)/L
 assert y.min()>=-1e-12 and y.max()<=1+1e-10
 h=M.T@y
 def calc(c,b,price):
  return (c>=price)*price+(b>=p)*p,c*(c>=price)+b*(b>=p),(c>=price)*1.+(b>=p)
 z0,z1=calc(c0,b0,p),calc(c1,b1,q)
 sales,use,num=[np.mean(x+h*(z-x)) for x,z in zip(z0,z1)]
 spend=r*h.mean();real=L/2*np.mean(M.T@(y*y))
 rows=np.mean(a.sum(1)+h*(b-a).sum(1))
 gross=np.mean(c0+b0+h*(c1+b1-c0-b0))
 foregone=np.mean(h*((c1>=p)*p-(c1>=q)*q))
 assert abs(sales-spend+spend-real+(use-sales)-(use-real))<1e-9
 return [p,q,r,h.mean(),rows,gross,use,num,sales,spend,foregone,sales-spend,real,use-real]
fields='p q cash_if_join join rows report_value used_value buyers sales cash_paid C_sale_gap profit real_cost welfare'.split()
def run():
 with open('markets.csv','w') as o,open('signals.csv','w') as s,open('targets.csv','w') as f:
  w=csv.writer(o);sm=csv.writer(s);tw=csv.writer(f)
  w.writerow(['task','rule','model','policy']+fields)
  sm.writerow(['task','rule','model','policy','message']+['n'+str(x)+str(y) for x,y in S])
  tw.writerow(['rule','model','goal','price_rule','target_rate','max_mean_g','min_cash_bonus','min_cash_cost','expected_rows','no_join_prob'])
  for task,rule,model in it.product(['different','same'],['AND','mix','ind','OR'],[1,2,3]):
   best,ev=solve(rule,task,model)
   for k,(v,p,q,r) in best.items():
    M=ev(p,q)[2][k] if k not in Ms else Ms[k]
    res=outcomes(rule,task,model,k,p,q,r,M)
    assert abs(res[-3]-v)<1e-9
    w.writerow([task,rule,model,k]+res)
    if k not in Ms:
     for i,m in enumerate(M):sm.writerow([task,rule,model,k,i,*m])
   print(task,rule,model,*(round(b[0],7) for b in best.values()),flush=True)
   if task=='different':
    a,b,c0,c1,b0,b1=design(rule,task)
    for mode in ['any','p=0.5']:
     g=[np.zeros(N),c1-c0 if mode=='any' else np.maximum(0,c1-.5)-np.maximum(0,c0-.5),c1 if mode=='any' else c1-np.maximum(0,c0-.5)][model-1]
     r=1-g.mean()
     tw.writerow([rule,model,'late_half',mode,.5,g.mean(),r,r/2,(a.sum(1)+.5*(b-a).sum(1)).mean(),.5])
   ev.cache_clear()
if __name__=='__main__':run()
