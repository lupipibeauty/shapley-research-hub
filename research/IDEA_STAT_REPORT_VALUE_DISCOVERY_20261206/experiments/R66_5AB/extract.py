"""Rebuild the compact sample from R66-4A's original summer matrix."""
from collections import defaultdict,Counter
from pathlib import Path
import hashlib,csv,sys,json
path=Path(sys.argv[1] if len(sys.argv)>1 else '../R664/summer/matrix.csv')
digest=hashlib.sha256(path.read_bytes()).hexdigest()
assert digest=='be8600845cc523426479b043886e397cf5e3230c881232c4530d58fa7912942a'
cells=defaultdict(lambda:defaultdict(dict))
for c,s,r,n in list(csv.reader(path.open()))[1:]:
    assert int(r) not in cells[c][int(s)] and int(n)>0
    cells[c][int(s)][int(r)]=int(n)
candidates=[]
for c,ss in sorted(cells.items()):
    for r in sorted({r for d in ss.values() for r in d}):
        ids=sorted(s for s,d in ss.items() if d=={r:1})
        if len(ids)<3: continue
        ids=ids[:3]
        base=[d for s,d in ss.items() if s not in ids]
        totals=Counter();sources=Counter()
        for d in base:
            totals.update(d);sources.update(d.keys())
        if sum(totals.values())<5 or sources[r]<2 or totals[r] not in [2,3,4]: continue
        candidates.append(dict(cell=c,target=r,ids=ids,base_sellers=len(base),
             base=[[z,totals[z],sources[z]] for z in sorted(totals)],need=5-totals[r]))
print('eligible cell-zone pairs',sorted(Counter(x['need'] for x in candidates).items()))
def key(x):
    return (x['cell']!='MG_BA_1' or x['target']!=44,
            hashlib.sha256(('R665|%s|%s'%(x['cell'],x['target'])).encode()).hexdigest())
selected=[];seen=set();used=set()
for d in (2,3,1):
    for x in sorted(candidates,key=key):
        if x['need']!=d or x['cell'] in seen or used.intersection(x['ids']):continue
        selected.append(x);seen.add(x['cell']);used.update(x['ids'])
        if sum(y['need']==d for y in selected)==4:break
assert len(selected)==12 and len(used)==36
Path('sample.json').write_text('[\n'+',\n'.join(json.dumps(x,separators=(',',':')) for x in selected)+'\n]\n')
print('selected',[(x['cell'],x['target'],x['need']) for x in selected])
