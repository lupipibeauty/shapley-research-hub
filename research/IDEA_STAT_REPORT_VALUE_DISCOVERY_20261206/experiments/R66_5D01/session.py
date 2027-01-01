from market import coverage,scenario,draw
class Session:
 def __init__(self,total,seed=665):
  self.total=total
  self.a,self.c=draw(seed)
  self.vote=self.purchase=None
  self.log=[]
 def act(self,line):
  op,arg,*note=line.split(maxsplit=2)
  if self.purchase is not None: raise ValueError('closed')
  if self.vote is not None:
   if op!='buy' or arg not in ('0','1'):raise ValueError('buy only')
   self.purchase=int(arg);res='closed'
  elif op=='commit' and arg in ('0','1'):
   self.vote=int(arg)
   self.offer=scenario(f'{self.a}{arg}{self.c}',self.total)
   res=[*self.offer,1]
  elif len(self.log)>=12:raise ValueError('commit only')
  elif op=='coverage':res=coverage(int(arg))
  elif op=='scenario':res=scenario(arg,self.total)
  else:raise ValueError('illegal')
  self.log.append([line,res])
  return res
if __name__=='__main__':
 import sys,json
 assert sys.argv[1] in ('full','detail')
 m=Session(sys.argv[1]=='full')
 while m.purchase is None:
  print(json.dumps(m.act(input())),flush=True)
