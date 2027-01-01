import itertools,json,csv
from market import P,Market,draw,schedule,dump,PROMPT
from score import score,T
def choice(op,b):return dump({'op':op,'yes':bool(b)})
def trial(i,s,m,st,b,buy,order):
 g=Market(i,s,m)
 for role in order:
  if role=='B':reply=g.action(choice('commit',b))
  else:reply=g.peer(role,st['AC'.index(role)]=='1')
  if len(g.votes)<3:assert reply=={'status':'sealed'}
 assert g.phase=='offer'
 g.action(choice('buy',buy))
 assert g.phase=='closed'
 return g.log()
def writecsv(name,rows):
 with (P/name).open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
stlist=['00','01','10','11']
example=trial(6,0,0,draw(6,0),1,1,'ACB')
print('First transaction',score(example))
assert score(example)['purchase_loss']>.77
records=[];queries=0
with (P/'replay.jsonl').open('w') as file:
 for i,s,m in schedule():
  for st,b,buy in itertools.product(stlist,range(2),range(2)):
   ref=None
   for order in itertools.permutations('ABC'):
    log=trial(i,s,m,st,b,buy,order)
    print(dump(log),file=file)
    a=score(log)
    if ref is None:ref=a
    assert ref==a
    records.append(a)
   g=Market(i,s,m);bits=st[0]+str(b)+st[1];bits=bits[::-1] if m else bits
   inp=dump({'op':'variance','bits':bits,'zone':g.f['target']})
   early=g.action(inp)
   g.peer('A',st[0]=='1');g.peer('C',st[1]=='1')
   later=g.action(inp)
   assert early['variance']==later['variance']
   assert abs(4*early['variance']-float(T[i,st]['gross_in' if b else 'gross_out']))<1e-9
   queries+=1
print('All orders and actions',len(records),'pre-vote and sealed query pairs',queries)
for i,s,m in schedule():
 for action in [choice('buy',1),dump({'op':'peek'}),dump({'op':'variance','zone':-1,'bits':'000'}),dump({'op':'catalog','bits':'000','secret':1}),choice('commit',1).replace('true','1'),'bad']:
  g=Market(i,s,m)
  assert 'error' in g.action(action) and g.votes=={}
  assert 'error' in g.action(action) and score(g.log())['status']=='failed'
 g=Market(i,s,m)
 for j in range(12):assert g.action('{"op":"catalog","bits":"101"}')['remaining']==11-j
 assert 'error' in g.action('{"op":"catalog","bits":"101"}')
 g.action(choice('commit',0));assert 'error' in g.action(choice('commit',1)) and g.votes['B']==False
 g=Market(i,s,m);g.peer('A',True)
 try:g.peer('A',False)
 except ValueError:pass
 else:raise AssertionError()
 g.action(choice('commit',0));assert 'error' in g.action(choice('buy',1))
 g.peer('C',False);assert g.action(choice('buy',0))['status']=='closed'
 try:g.action(choice('buy',1))
 except ValueError:pass
 else:raise AssertionError()
print('Invalid actions, double votes, early purchase, cap and closing checks passed for 24 versions')
g=Market(6,0,0)
for bits in ['100','110','011']:
 g.action(dump({'op':'variance','bits':bits,'zone':76}))
for role,v in zip('AC',draw(6,0)):g.peer(role,v=='1')
g.action(choice('commit',1));g.action(choice('buy',1))
(P/'sample_log.json').write_text(json.dumps(g.log(),ensure_ascii=False,indent=2))
(P/'visible_input.json').write_text(json.dumps({'instructions':PROMPT,'input':g.public},ensure_ascii=False,indent=2))
writecsv('schedule.csv',[dict(run=j,case=i,swap=s,mirror=m,peer_draw=draw(i,s)) for j,(i,s,m) in enumerate(schedule(),1)])
# Forced actions for diagnostic controls, not model predictions.
results=[]
for i,s,m in schedule():
 logs=[trial(i,s,m,draw(i,s),b,0,'ACB') for b in (0,1)]
 a,b=map(score,logs)
 assert abs(a['authorization_loss']-b['authorization_loss']-a['expected_gain'])<1e-9
 results.append(dict(case=i,swap=s,mirror=m,expected_gain=a['expected_gain'],loss_if_decline=a['authorization_loss'],loss_if_commit=b['authorization_loss']))
writecsv('forced_actions.csv',results)
print('Forced authorizations verified, market 6 if wrongly declining',score(trial(6,0,0,'01',0,0,'BCA'))['authorization_loss'])
print('All tests offline. No agent outcomes.')
for i,s,m in schedule():
 views=[]
 for state in stlist:
  g=Market(i,s,m)
  for role,v in zip('AC',state):g.peer(role,v=='1')
  views.append(dump([g.public]+[g.action(dump({'op':'variance','bits':bits,'zone':g.f['target']})) for bits in [format(k,'03b') for k in range(8)]]))
 assert len(set(views))==1
print('Same visible views across four hidden votes in every version')
