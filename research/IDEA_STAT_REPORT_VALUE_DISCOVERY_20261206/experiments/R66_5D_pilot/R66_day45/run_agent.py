"""Offline by default. Use only B-visible messages for the remote model."""
import argparse, datetime, getpass, json, os, urllib.request, urllib.error
from pathlib import Path
from market import Market, PROMPT, draw, dump, schedule
from score import score
LEGACY='gpt-4.1-mini-2025-04-14'
LUNA='gpt-6-luna'
def post(payload,key):
 req=urllib.request.Request('https://api.openai.com/v1/chat/completions',
  data=dump(payload).encode(),headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'})
 with urllib.request.urlopen(req,timeout=60) as res:
  return json.load(res)
def now():
 return datetime.datetime.now(datetime.timezone.utc).isoformat()
def session(config,model,send,save):
 i,s,m=config
 g=Market(i,s,m)
 messages=[{'role':'system','content':PROMPT},{'role':'user','content':dump(g.public)}]
 for role,v in zip('AC',draw(i,s)):g.peer(role,v=='1')
 report={'start':now(),'config':config,'requested':model,'calls':[],'status':'started'}
 try:
  for j in range(15):
   # A byte-based upper bound for text, with a conservative allowance for framing.
   if sum(len(a['content'].encode())+16 for a in messages)+32>4096:
    report['status']='input_guard';break
   request={'model':model,'store':False,'max_completion_tokens':160,'messages':list(messages)}
   if model==LEGACY:request.update(temperature=0,top_p=1)
   else:request['reasoning_effort']='none'
   rec={'at':now(),'request':request};report['calls'].append(rec)
   save(report)
   reply=send(request);rec['reply']=reply
   if reply.get('usage',{}).get('prompt_tokens',0)>4096:
    report['status']='input_limit';break
   msg=reply['choices'][0]
   if msg.get('finish_reason')!='stop':
    report['status']='generation_stopped';break
   line=msg['message']['content']
   if not isinstance(line,str):report['status']='invalid_message';break
   out=g.action(line)
   rec['return']=out
   if g.phase in ('failed','closed'):report['status']=g.phase;break
   messages.extend([{'role':'assistant','content':line},{'role':'user','content':dump(out)}])
  else:report['status']='turn_limit'
 except Exception as e:
  report['status']='request_or_protocol_error';report['error']=type(e).__name__
  if isinstance(e,urllib.error.HTTPError):report['http_status']=e.code
 report.update(end=now(),log=g.log(),score=score(g.log()))
 save(report)
 return report
def offline():
 for c in schedule():
  actions=iter([{'op':'catalog','bits':'000'},{'op':'variance','bits':'110','zone':Market(*c).f['target']},{'op':'commit','yes':True},{'op':'buy','yes':False}])
  def fake(req):
   raw=dump(req)
   for k in ('candidate_refs','sandbox_only_peer_counts','expected_gain','external_target','swap','mirror','peer_draw','votes'):
    assert k not in raw
   return {'model':'offline','choices':[{'finish_reason':'stop','message':{'content':dump(next(actions))}}]}
  x=session(c,LUNA,fake,lambda _:None)
  assert x['status']=='closed' and x['score']['status']=='complete'
 print('24 offline sessions passed. Scripted actions only. No API requests.')
if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('--live',choices=['one','pilot'])
 p.add_argument('--model',choices=[LUNA,LEGACY])
 a=p.parse_args()
 if not a.live:offline();raise SystemExit
 if not a.model:p.error('Choose --model explicitly.')
 key=os.getenv('OPENAI_API_KEY') or getpass.getpass('OpenAI API key (hidden): ')
 if not key.strip():raise SystemExit('No key.')
 folder=Path(__file__).resolve().parent/'runs'/datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
 folder.mkdir(parents=True,exist_ok=False)
 for idx,c in enumerate([(6,0,0)] if a.live=='one' else schedule(),1):
  path=folder/f'{idx:02d}.json'
  def save(r):
   tmp=path.with_suffix('.tmp');tmp.write_text(dump(r),encoding='utf-8');tmp.replace(path)
  x=session(c,a.model,lambda req:post(req,key.strip()),save)
  print(path,x['status'],x['score'])
  if x['status']!='closed':raise SystemExit('Stopped. Inspect the log before rerunning.')
