import csv,math
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
def data(name):
 return list(csv.DictReader((Path(__file__).parent/(name+'.csv')).open()))
P=data('policy')
assert len(P)==95
for v in P:
 assert abs(float(v['sales'])-float(v['cash'])-float(v['profit']))<1e-10
 if v['prior']=='uniform' and v['tier']=='late':
  i=F(v['rho']); exact={'full':F(169,2592)+(7+6*i)**2/5184,'late':F(169,2592),'hist':F(845,10368),'count':F(3113,38880)}
  if v['signal'] in exact: assert abs(float(v['profit'])-exact[v['signal']])<2e-7
D=defaultdict(dict)
for v in data('feedback'):D[v['rho'],v['gate'],v['q'],v['t']][v['mode'],v['signal']]=float(v['profit'])
def delta(z,k):return z[k,'hist']-z[k,'full']
print('feedback pairs',len(D))
print('smaller hist minus full gap',sum(delta(z,'respond')<delta(z,'freeze') for z in D.values()))
for i,z in D.items():
 if delta(z,'freeze')>1e-10 and delta(z,'respond')< -1e-10:print('sign change',i,delta(z,'freeze'),delta(z,'respond'))
for i in [0,1]:
 old=[v for v in data('../R55_B5/markets') if v['model']=='3' and v['rule']=='AND' and v['task']==('same' if i else 'different')]
 print('legacy comparisons',i,len(old))
 assert len(old)==6
 for v in old:
  ref=next(float(z['profit']) for z in P if z['prior']=='uniform' and float(z['rho'])==i and z['signal']==v['policy'] and z['tier']=='late')
  assert abs(ref-float(v['profit']))<4e-7
print('passed')
