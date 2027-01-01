from session import Session
from market import scenario,root
import json
def blocked(m,line):
 try:m.act(line)
 except ValueError:return
 raise AssertionError(line)
def score(total):
 name='full' if total else 'detail'
 m=Session(total)
 blocked(m,'buy 1')
 blocked(m,'scenario 012')
 for line in (root/(name+'.txt')).read_text().splitlines():
  m.act(line)
  if line.startswith('commit'):
   blocked(m,'scenario 111')
   blocked(m,'commit 0')
 blocked(m,'buy 0')
 assert (m.a,m.c)==(1,0)
 def value(b):
  ev=0
  for a,pa in enumerate([.2,.8]):
   for c,pc in enumerate([.8,.2]):
    _,v=scenario(f'{a}{b}{c}',total)
    ev+=pa*pc*max(0,4*v-1)
  return ev-.15*b
 diff=value(1)-value(0)
 assert abs(diff-(.64*4*(32/95-32/119)-.15 if total else -.15))<1e-10
 gross=m.offer[1]*4
 return dict(condition=name,transcript=m.log,expected_difference=diff,
  authorization_loss=max(value(0),value(1))-value(m.vote),
  purchase_loss=max(0,gross-1)-m.purchase*(gross-1),
  realized_B=m.purchase*(gross-1)-.15*m.vote,
  outside_surplus=int(38 in m.offer[0]))
for b in [True,False]:
 m=Session(b)
 for _ in range(12):m.act('coverage 35')
 blocked(m,'scenario 010')
 m.act('commit 0')
print(json.dumps([score(b) for b in [True,False]],ensure_ascii=False,indent=2))
