from itertools import permutations
from fractions import Fraction as F
for mode in ('base','duplicate','complete'):
 def v(s):return int(bool(s&(3 if mode=='duplicate' else 2)) and bool(s&28)) + int(mode=='complete' and s==31)
 phi=[F(0)]*5
 for p in permutations(range(5)):
  s=0
  for i in p:
   phi[i]+=F(v(s|(1<<i))-v(s),120);s|=1<<i
 assert sum(phi)==v(31)
 print(mode,v(31),list(map(str,phi)))
