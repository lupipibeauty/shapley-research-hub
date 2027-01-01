"""Smoke tests for transport faults and the largest permitted dialogue."""
from run_agent import session, LUNA, LEGACY, dump
def fake(actions):
 def send(req):
  return {'model':'offline','choices':[{'finish_reason':'stop','message':{'content':next(actions)}}]}
 return send
def fail(req): raise TimeoutError()
for model in [LEGACY,LUNA]:
 for i in range(1,7):
  body=['{"op":"catalog","bits":"111"}']*12+['{"op":"commit","yes":false}','{"op":"buy","yes":true}']
  result=session((i,0,0),model,fake(iter(body)),lambda _:None)
  assert result['status']=='closed', (i,result['status'])
  assert session((i,0,0),model,fail,lambda _:None)['status']=='request_or_protocol_error'
  assert session((i,0,0),model,fake(iter(['bad','bad'])),lambda _:None)['status']=='failed'
print('Offline long conversations, invalid responses and timeout checks passed.')
