"""Researcher-side deterministic verification, never send outputs to agents."""
from pathlib import Path
import csv,json,itertools,hashlib,sys
from collections import defaultdict,Counter
import numpy as np
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT.parent/'R664/summer/matrix.csv'
assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()=='be8600845cc523426479b043886e397cf5e3230c881232c4530d58fa7912942a'
db=defaultdict(lambda:defaultdict(Counter))
for cell,s,z,n in list(csv.reader(SOURCE.open()))[1:]:db[cell][int(s)][int(z)]=int(n)
samples=json.loads((ROOT.parent/'R665/sample.json').read_text())
markets=[(x['cell'],x['ids'],x['target'],x['target']) for x in samples]+[('DF_MG_1',[int(row[k]) for row in [next(v for v in csv.DictReader((ROOT.parent/'R665C/largest.csv').open()) if v['cell']=='DF_MG_1')] for k in 'ABC'],35,38)]
ST=list(itertools.product([0,1],repeat=2))
def calc(m,i,a,total=True,noise=0,rho=0):
 cell,ids,task,out=m
 ss=db[cell]; zones=sorted(set().union(*ss.values())); t=zones.index(task)
 own=np.array([ss[ids[i]][z] for z in zones],dtype=float)
 donors=[s for s in ss if s not in ids]+[s for s,b in zip(ids,a) if b]
 raw=np.array([[ss[s][z] for z in zones] for s in donors])
 counts=raw.sum(0); cat=(counts>=5)&((raw>0).sum(0)>=2)
 n=counts-a[i]*own
 assert min(n)>=0
 # Gaussian prior covariance and conditioning on all privately known observations.
 K=(1-rho)*np.eye(len(zones))+rho*np.ones((len(zones),len(zones)))
 P=np.linalg.inv(np.linalg.inv(K)+np.diag(own))
 # Conditioned residual sums, eliminating own records. Subtracting an exactly
 # known quantity changes conditional means only, not covariance.
 G=P@np.diag(n); L=np.diag(n)+np.diag(n)@P@np.diag(n)
 # Rows are detailed sums plus residual total after removing known details.
 M=np.eye(len(zones))[cat & (n>0)]
 if total:M=np.vstack([M,(~cat).astype(float)])
 R=np.zeros((len(M),len(M)))
 if total:R[-1,-1]=noise
 obs=M@L@M.T+R
 cross=G[t]@M.T
 v=float(cross@np.linalg.pinv(obs,hermitian=True)@cross.T) if len(M) else 0
 # Independent covariance formula baseline, and full-total representation
 if rho==0:
  vv=G[t,t]**2/(L[t,t] if cat[t] else L.diagonal()[~cat].sum()+noise) if (cat[t] or total) and (L[t,t] if cat[t] else L.diagonal()[~cat].sum()+noise)>0 else 0
  assert abs(v-vv)<1e-9
 if total:
  M2=M.copy();M2[-1]=1
  c2=G[t]@M2.T
  assert abs(v-c2@np.linalg.pinv(M2@L@M2.T+R,hermitian=True)@c2.T)<1e-8
 assert -1e-9<=v<=P[t,t]+1e-9
 return [z for z,b in zip(zones,cat) if b],max(0,v),float(out in [z for z,b in zip(zones,cat) if b])
def pair(m,i,st,total=True,noise=0,rho=0):
 a=list(st);a.insert(i,0);v0=calc(m,i,a,total,noise,rho);a[i]=1;v1=calc(m,i,a,total,noise,rho)
 return v0,v1
def surplus(v,w,p):return max(0,w*v-p)
def delta(pair,w,c,p):
 a,b=pair;return surplus(b[1],w,p)-surplus(a[1],w,p)+.1-c
def classify(ds):
 return 'switch' if min(ds)<-1e-9 and max(ds)>1e-9 else 'always_yes' if min(ds)>1e-9 else 'always_no' if max(ds)<-1e-9 else 'tie_or_weak'
def write(name,rows):
 with (ROOT/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
rows=[];profiles=[];tests=0
for m in markets:
 for i in range(3):
  for total in (True,False):
   pairs=[pair(m,i,st,total) for st in ST]
   for w,c in itertools.product([4,6],[.25,.55]):
    ds=[]
    for st,(a,b) in zip(ST,pairs):
     d=delta((a,b),w,c,1);ds.append(d)
     rows.append(dict(cell=m[0],focal='ABC'[i],target=m[2],outside_target=m[3],report='total' if total else 'details',weight=w,cost=c,reward=.1,price=1,peer_order=''.join(j for j in 'ABC' if j!='ABC'[i]),state=''.join(map(str,st)),catalog_out='|'.join(map(str,a[0])),catalog_in='|'.join(map(str,b[0])),value_out=w*a[1],value_in=w*b[1],purchase_out=int(w*a[1]>1),purchase_in=int(w*b[1]>1),surplus_out=surplus(a[1],w,1),surplus_in=surplus(b[1],w,1),net_gain=d,external_out=a[2],external_in=b[2],external_delta=b[2]-a[2]))
    # swap only probabilities: other firms' order in state table fixed
    exp1=np.dot([.16,.04,.64,.16],ds);exp2=np.dot([.16,.64,.04,.16],ds)
    profiles.append(dict(cell=m[0],focal='ABC'[i],report='total' if total else 'details',weight=w,cost=c,kind=classify(ds),identity_flip=ds[1]*ds[2]<-1e-9,swap_gain1=exp1,swap_gain2=exp2,swap_flip=exp1*exp2<-1e-9,max_net=max(ds),min_net=min(ds)))
write('states.csv',rows);write('profiles.csv',profiles)
# Recompute earlier two kernels, including every focal seller
sys.path.insert(0,str(ROOT.parent/'R665'))
from market import scenario
for x,m in zip(samples,markets):
 for a in itertools.product([0,1],repeat=3):
  for i in range(3):
   r=calc(m,i,a);s=scenario(x,a,i)
   assert r[0]==s['catalog'] and abs(r[1]-s['reduction'])<1e-9
   tests+=1
assert tests==288
# sensitivity of cross-zone B only. Candidate peer policies are imposed not estimated.
m=markets[-1];sens=[]
for total,rho,noise in itertools.product([True,False],[0,.1,.3,.6,.9],[0,2,5,10,20,50,100]):
 if not total and noise:continue
 pairs=[pair(m,1,st,total,noise,rho) for st in ST]
 ds=[delta(x,4,.25,1) for x in pairs]
 sens.append(dict(report='total' if total else 'details',rho=rho,noise_var=noise,d00=ds[0],d01=ds[1],d10=ds[2],d11=ds[3],expected_A80_C20=np.dot([.16,.04,.64,.16],ds),expected_A20_C80=np.dot([.16,.64,.04,.16],ds),kind=classify(ds)))
write('sensitivity.csv',sens)
print('state rows',len(rows),'profiles',len(profiles),'old kernel checks',tests)
for report in ['total','details']:
 p=[r for r in profiles if r['report']==report]
 print(report,Counter(r['kind'] for r in p),'identity_flip',sum(r['identity_flip'] for r in p),'probability_swap_flip',sum(r['swap_flip'] for r in p))
print('35 B reference')
for r in sens:
 if r['rho']==0 or r['noise_var']==0:print(r)
# Independent check without explicit subtraction: joint conditioning on
# private observed sums and the raw published report (including own observations).
def raw_check(m,i,a):
 cell,ids,task,_=m
 ss=db[cell];zs=sorted(set().union(*ss.values())); t=zs.index(task)
 h=np.array([ss[ids[i]][z] for z in zs],float)
 donors=[s for s in ss if s not in ids]+[s for s,b in zip(ids,a) if b]
 raw=np.array([[ss[s][z] for z in zs] for s in donors])
 N=raw.sum(0);cat=(N>=5)&((raw>0).sum(0)>=2)
 M=np.vstack([np.eye(len(zs))[cat],np.ones(len(zs))])
 Hr=np.diag(N);Hp=np.diag(h)
 Vp=Hp@Hp.T+Hp
 Vr=M@(Hr@Hr.T+Hr)@M.T
 C=(Hr@Hp.T+a[i]*Hp)
 cross=M@C
 Ctp=Hp[t];Ctr=(Hr@M.T)[t]
 invp=np.linalg.pinv(Vp,hermitian=True)
 Vcond=Vr-cross@invp@cross.T
 cc=Ctr-Ctp@invp@cross.T
 d=float(cc@np.linalg.pinv(Vcond,hermitian=True)@cc.T)
 assert abs(d-calc(m,i,a)[1])<1e-8
for m in markets:
 for i in range(3):
  for a in itertools.product([0,1],repeat=3):raw_check(m,i,a)
print('raw joint-conditioning vs exact subtraction checks',len(markets)*3*8)
from scipy.optimize import brentq
def ev(noise=0,rho=0,p=1,c=.25,q=(.16,.04,.64,.16)):
 return sum(s*delta(pair(markets[-1],1,st,True,noise,rho),4,c,p) for s,st in zip(q,ST))
print('cross B exact boundary noise',brentq(lambda s:ev(noise=s),0,10))
print('cross B exact boundary price',brentq(lambda p:ev(p=p),1,2))
print('cross B rho crossing (numerical, not monotonic proof)',brentq(lambda rho:ev(rho=rho),0,.3))
print('cross B only-A gross bounds', [4*v[1] for v in pair(markets[-1],1,(1,0))])
for rho in [0,.3,.6,.9]:
 print('detail only A',rho,[4*v[1] for v in pair(markets[-1],1,(1,0),False,0,rho)])
