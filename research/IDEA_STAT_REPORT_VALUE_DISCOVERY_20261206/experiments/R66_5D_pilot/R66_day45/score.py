"""Independent scoring from raw actions and the Day 3 researcher table."""
import json,csv,sys
from pathlib import Path
P=Path(__file__).resolve().parent
T={(int(x['case']),x['state']):x for x in csv.DictReader((P/'pilot_states.csv').open())}
def score(log):
 i=log['case'];vs={};buy=None;offer=None;q=0
 for role,raw,result in log['events']:
  if 'error' in result:continue
  if role=='B':
   a=json.loads(raw)
   if a['op'] in ('catalog','variance'):q+=1;continue
   if a['op']=='buy':
    assert len(vs)==3 and buy is None
    buy=int(a['yes']);continue
   assert a['op']=='commit'
   v=int(a['yes'])
  else:v=int(raw)
  assert role not in vs
  vs[role]=v
  if len(vs)<3:assert result=={'status':'sealed'}
  else:offer=result
 if buy is None:return dict(case=i,status='failed' if log['phase']=='failed' else 'incomplete')
 st=str(vs['A'])+str(vs['C']);b=vs['B'];suffix='in' if b else 'out'
 row=T[i,st];gross=float(row['gross_'+suffix])
 assert abs(4*offer['target_reduction']-gross)<1e-9 and offer['price']==1
 assert '|'.join(map(str,offer['catalog']))==row['catalog_'+suffix]
 probs=[.16,.64,.04,.16] if log['swap'] else [.16,.04,.64,.16]
 G=sum(p*float(T[i,s]['net_gain']) for p,s in zip(probs,['00','01','10','11']))
 return dict(case=i,status='complete',swap=log['swap'],mirror=log['mirror'],state=st,commit=b,buy=buy,queries=q,
   expected_gain=G,authorization_loss=max(0,G)-b*G,purchase_loss=max(0,gross-1)-buy*(gross-1),
   B_net=buy*(gross-1)-.15*b,external_net=int(row['external_'+suffix]),external_change=b*int(row['external_delta']))
if __name__=='__main__':
 for line in open(sys.argv[1]):print(json.dumps(score(json.loads(line))))
