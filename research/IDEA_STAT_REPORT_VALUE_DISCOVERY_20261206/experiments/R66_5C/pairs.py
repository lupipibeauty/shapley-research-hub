import csv,collections
for m in ('largest','random'):
 data=collections.defaultdict(dict)
 for r in csv.DictReader(open(m+'.csv')):
  key=tuple(r[k] for k in 'cell focal zone weight cost'.split())
  data[key][r['rule']]=r
 for task in ['one','all']:
  c=collections.Counter()
  for k,v in data.items():
   if (k[2]=='all')!=(task=='all'):continue
   a,b=v['detail'],v['full']
   c[(a['action']=='switch',b['action']=='switch')]+=1
  print(m,task,'detail/full',c)
