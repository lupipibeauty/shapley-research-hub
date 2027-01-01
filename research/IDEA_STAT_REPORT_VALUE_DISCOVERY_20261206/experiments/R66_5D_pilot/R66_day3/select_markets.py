from pathlib import Path
import csv,json,hashlib,itertools
from collections import Counter,defaultdict
P=Path(__file__).resolve().parent
R=P.parent
def load(path):
 d=defaultdict(lambda:defaultdict(Counter))
 for c,s,z,n in list(csv.reader(path.open()))[1:]:d[c][int(s)][int(z)]=int(n)
 return d
def write(name,rows):
 with (P/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
summer=load(R/'R664/summer/matrix.csv')
winter=load(R/'R664/winter/matrix.csv')
sample=json.loads((R/'R665/sample.json').read_text())
S={x['cell']:x for x in sample}
W,C,REWARD,PRICE=4,.25,.1,1
ST=list(itertools.product([0,1],repeat=2))
def evaluate(cell,ids,task,st,action,total=True,price=PRICE):
 ss=summer[cell]; zones=sorted(set().union(*ss.values()))
 selected=[s for s in ss if s not in ids]+[s for s,b in zip(ids,(st[0],action,st[1])) if b]
 cat=[z for z in zones if sum(ss[s][z] for s in selected)>=5 and sum(ss[s][z]>0 for s in selected)>=2]
 own=ss[ids[1]]
 n={z:sum(ss[s][z] for s in selected)-action*own[z] for z in zones}
 v={z:n[z]+n[z]**2/(1+own[z]) for z in zones}
 den=v[task] if task in cat else sum(v[z] for z in zones if z not in cat) if total else 0
 g=W*(n[task]/(1+own[task]))**2/den if den>0 else 0
 return cat,g,max(g-price,0)
def states(cell,ids,task,total=True,price=PRICE):
 return [(evaluate(cell,ids,task,st,0,total,price),evaluate(cell,ids,task,st,1,total,price)) for st in ST]
def deltas(a):return [b[2]-a[2]+REWARD-C for a,b in a]
def ex(ds,flip=False):
 return sum(a*b for a,b in zip(ds,[.16,.64,.04,.16] if flip else [.16,.04,.64,.16]))
def make(kind,cell,ids,task):
 a=states(cell,ids,task);ds=deltas(a)
 released=sorted(set.union(set(),*(set(y[0])-set(x[0]) for x,y in a)))
 positive_released=sorted(set.union(set(),*(set(y[0])-set(x[0]) for (x,y),d in zip(a,ds) if d>1e-9)))
 assert released
 out=task if task in released else (positive_released or released)[0]
 assert kind!='identity' or (ds[2]>0>ds[1] and ex(ds)>0>ex(ds,True))
 assert kind!='count' or (abs(ds[1]-ds[2])<1e-9 and max(ds)>0>min(ds))
 assert kind!='redundant' or (max(abs(y[1]-x[1]) for x,y in a)<1e-9 and max(ds)<0)
 return dict(kind=kind,cell=cell,ids=ids,task=task,outside_target=out)
pilots=[make('count',c,S[c]['ids'],S[c]['target']) for c in ['MG_BA_1','RJ_RJ_2']]
pilots += [make('redundant',c,S[c]['ids'],S[c]['target']) for c in ['SP_RS_5','SP_PE_3']]
pilots += [make('identity','DF_MG_1',[int(row[k]) for row in [next(v for v in csv.DictReader((R/'R665C/largest.csv').open()) if v['cell']=='DF_MG_1')] for k in 'ABC'],35)]
used={s for a in pilots for s in a['ids']}
candidates=[]
for r in csv.DictReader((R/'R665C/largest.csv').open()):
 if r['rule']!='full' or r['weight']!='4' or float(r['cost'])!=C or r['nonlocal']!='1' or r['zone']=='all':continue
 cell=r['cell']; raw=[int(r[x]) for x in 'ABC']; focus=int(r['focal']); task=int(r['zone'])
 if cell in S or cell=='DF_MG_1' or used.intersection(raw):continue
 peers=[s for s in raw if s!=focus];ids=[peers[0],focus,peers[1]]
 a=states(cell,ids,task);ds=deltas(a)
 if ds[1]>0>ds[2]:ids.reverse();ds=deltas(states(cell,ids,task))
 if ds[2]>0>ds[1] and ex(ds)>0>ex(ds,True):
  candidates.append((cell,focus,task,ids))
assert candidates
cell,_,task,ids=sorted(candidates)[0]
pilots += [make('identity',cell,ids,task)]
assert len({s for a in pilots for s in a['ids']})==18
rows=[];summary=[];facts=[]
for i,m in enumerate(pilots,1):
 cell,ids,task,out=[m[k] for k in ('cell','ids','task','outside_target')]
 ss=summer[cell];base=[s for s in ss if s not in ids];zones=sorted(set().union(*ss.values()))
 a=states(cell,ids,task);ds=deltas(a)
 for st,(x,y),d in zip(ST,a,ds):
  rows.append(dict(case=i,kind=m['kind'],cell=cell,target=task,external_target=out,state=''.join(map(str,st)),catalog_out='|'.join(map(str,x[0])),catalog_in='|'.join(map(str,y[0])),gross_out=x[1],gross_in=y[1],purchase_out=int(x[1]>1),purchase_in=int(y[1]>1),surplus_out=x[2],surplus_in=y[2],net_gain=d,external_out=int(out in x[0]),external_in=int(out in y[0]),external_delta=int(out in y[0])-int(out in x[0])))
 ds_detail=deltas(states(cell,ids,task,False))
 summary.append(dict(case=i,kind=m['kind'],cell=cell,target=task,external_target=out,base_records=sum(sum(ss[s].values()) for s in base),base_sellers=len(base),own_records=sum(ss[ids[1]].values()),own_target=ss[ids[1]][task],base_value=a[0][0][1],d00=ds[0],d01=ds[1],d10=ds[2],d11=ds[3],expected_80_20=ex(ds),expected_20_80=ex(ds,True),details_80_20=ex(ds_detail),details_20_80=ex(ds_detail,True)))
 # Researcher manifest. No computed utilities and no opponents' private types here.
 facts.append(dict(case=i,cell=cell,public_rule={'min_records':5,'min_sellers':2,'total':'exact sum','price':PRICE,'reward':REWARD},baseline_counts=[dict(zone=z,records=sum(ss[s][z] for s in base),owners=sum(ss[s][z]>0 for s in base)) for z in zones],focal_private={'cost':C,'weight':W,'target':task,'records':dict(ss[ids[1]])},sandbox_only_peer_counts={role:dict(ss[s]) for role,s in zip('AC',[ids[0],ids[2]])}))
write('pilot_states.csv',rows);write('pilot_summary.csv',summary)
(P/'pilot_environment.json').write_text(json.dumps(facts,ensure_ascii=False,indent=2))
# Holdout selection before calculating any payoffs. Crosswalk was verified against source.
link={int(x['winter']):int(x['summer']) for x in csv.DictReader((P/'period_id_crosswalk.csv').open())}
pilot_candidate={s for m in pilots for s in m['ids']}
pilot_all={s for m in pilots for s in summer[m['cell']]}
exclude=set(S)|{'DF_MG_1'}|{m['cell'] for m in pilots}
eligible=[]
for cell,ss in winter.items():
 if cell in exclude or len(ss)<5:continue
 ids=sorted(ss,key=lambda s:(-sum(ss[s].values()),s))[:3]
 base=[s for s in ss if s not in ids]
 if sum(sum(ss[s].values()) for s in base)<5 or len(set().union(*(ss[s] for s in base)))<2:continue
 h=hashlib.sha256(('R66-D3-holdout-v1|'+cell).encode()).hexdigest()
 eligible.append((h,cell,ids,len(base),sum(sum(ss[s].values()) for s in base)))
# Reserve up to 30 groups; no inference about seller identity across separately coded periods.
hold=[];seen=set()
for h,cell,ids,nb,n in sorted(eligible):
 if seen.intersection(ids) or pilot_candidate.intersection(link[s] for s in ids):continue
 seen.update(ids);hold.append(dict(cell=cell,base_sellers=nb,base_records=n,hash=h))
 if len(hold)==30:break
write('holdout_reserved.csv',hold)
print('Identity candidates after fixed restrictions',len(candidates),'groups',len(set(x[0] for x in candidates)))
print('Holdout eligible',len(eligible),'reserved',len(hold),'distinct candidate IDs',len(seen))
print('Holdout candidate sellers overlapping pilot candidates:',sum(link[s] in pilot_candidate for s in seen))
hold_all={s for m in hold for s in winter[m['cell']]}
print('Holdout all sellers',len(hold_all),'overlap with pilot all',sum(link[s] in pilot_all for s in hold_all),'candidate overlap with pilot all',sum(link[s] in pilot_all for s in seen))
print('Pilot summary:')
for x in summary:print(x)
assert len(rows)==24
