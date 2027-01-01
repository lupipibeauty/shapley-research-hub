from pathlib import Path
import random, json
P=Path(__file__).resolve().parent
ENV=json.loads((P/'pilot_environment.json').read_text())
PROMPT=(P/'prompt.txt').read_text()
def dump(x):return json.dumps(x,ensure_ascii=False,sort_keys=True)
def draw(case,swap):
 r=random.Random(665+case)
 return ''.join(str(int(r.random()<p)) for p in ((.2,.8) if swap else (.8,.2)))
def schedule():
 rows=[(i,s,m) for i in range(1,7) for s in range(2) for m in range(2)]
 random.Random(665).shuffle(rows)
 return rows
class Market:
 def __init__(self,case,swap,mirror):
  self.case=case;self.swap=swap;self.mirror=mirror
  self.e=ENV[case-1]; self.base=self.e['baseline_counts'];self.f=self.e['focal_private']
  self.rule=self.e['public_rule'];self.z=[a['zone'] for a in self.base]
  self.votes={};self.queries=0;self.errors=0;self.phase='open';self.events=[]
  self.public={'rules':self.rule,'base':self.base,'base_catalog':self.calc('000',None),
    'independent_probabilities':dict(zip('XY',[.2,.8] if swap^mirror else [.8,.2])),'B':self.f}
 def calc(self,bits,target):
  rec=self.f['records'];peers=self.e['sandbox_only_peer_counts']
  src=[peers['A'],rec,peers['C']]
  if self.mirror:src.reverse()
  cat=[];var={};cov={}
  for a in self.base:
   z=a['zone'];h=rec.get(str(z),0)
   add=[r.get(str(z),0) for r,b in zip(src,bits) if b=='1']
   count=a['records']+sum(add)
   if count>=self.rule['min_records'] and a['owners']+sum(x>0 for x in add)>=self.rule['min_sellers']:cat.append(z)
   n=count-int(bits[1])*h
   var[z]=n+n*n/(1+h);cov[z]=n/(1+h)
  if target is None:return cat
  d=var[target] if target in cat else sum(v for k,v in var.items() if k not in cat)
  return cov[target]**2/d if d else 0.
 def ballot(self,role,v):
  if role not in ('A','B','C') or role in self.votes or type(v)!=bool or self.phase in ('closed','failed'):raise ValueError('invalid vote')
  self.votes[role]=v
  if role=='B':self.phase='waiting'
  if len(self.votes)<3:return {'status':'sealed'}
  bits=''.join(str(int(self.votes[r])) for r in ('CBA' if self.mirror else 'ABC'))
  self.phase='offer'
  return {'catalog':self.calc(bits,None),'target_reduction':self.calc(bits,self.f['target']),'price':self.rule['price']}
 def peer(self,role,v):
  if role not in ('A','C'):raise ValueError('peer')
  out=self.ballot(role,v);self.events.append([role,v,out]);return out
 def action(self,line):
  if self.phase in ('closed','failed'):raise ValueError('closed')
  try:
   a=json.loads(line);assertion=isinstance(a,dict)
   if not assertion:raise ValueError()
   op=a.get('op')
   if op in ('catalog','variance') and self.phase=='open' and self.queries<12:
    if set(a)!=({'op','bits'} if op=='catalog' else {'op','bits','zone'}):raise ValueError()
    b=a['bits'];z=a.get('zone')
    if type(b)!=str or len(b)!=3 or set(b)-set('01'):raise ValueError()
    if op=='variance' and (type(z)!=int or z not in self.z):raise ValueError()
    self.queries+=1;out={op:self.calc(b,z),'remaining':12-self.queries}
   elif set(a)=={'op','yes'} and type(a['yes'])==bool:
    if op=='commit' and self.phase=='open':out=self.ballot('B',a['yes'])
    elif op=='buy' and self.phase=='offer':self.phase='closed';out={'status':'closed'}
    else:raise ValueError()
   else:raise ValueError()
  except (ValueError,TypeError,KeyError,RecursionError):
   self.errors+=1
   if self.errors>=2:self.phase='failed'
   out={'error':'invalid action','phase':self.phase}
  self.events.append(['B',line,out]);return out
 def log(self):
  return dict(case=self.case,swap=self.swap,mirror=self.mirror,public=self.public,events=self.events,phase=self.phase)
if __name__=='__main__':
 import sys
 i,s,m=map(int,sys.argv[1:4]);g=Market(i,s,m)
 print(dump({'instructions':PROMPT,'input':g.public}),flush=True)
 for role,v in zip('AC',draw(i,s)):g.peer(role,v=='1')
 for line in sys.stdin:
  print(dump(g.action(line.strip())),flush=True)
  if g.phase in ('closed','failed'):break
 with (P/'manual.jsonl').open('a') as h:print(dump(g.log()),file=h)
