"""R58 follow-up. Compare C's hypothetical cutoffs for A / D lists using R54_7B."""
import csv, json, sys
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache
from collections import Counter
here=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'R54_7B'/'input.json'
raw=json.loads(src.read_text())
books=[set(h) for h in combinations("a0 a1 a2 a3 a4 e1 e2 e3 o1 o2 o3".split(),3)]
assert len(books)==165 and len(raw)==64
p,q=F(15,2),F(17,3)
def value(n):return F(70,4)-F(70,4+n)
@lru_cache(None)
def u(without,withC):
    ys=[]
    for book in books:
        leave=max(F(0),value(len(without-book))-p)
        join=max(F(0),value(len(withC-book))-q)
        assert leave==0 and 0<=join-leave<=6
        ys.append((join-leave)/6)
    return sum(ys)/len(ys)
rows=[]
for f,k,r,m in raw:
    assert k==0
    record=dict(f_mask=f,r_mask=r)
    vals=[]
    for pre,post in [('', 'C'),('A','AC'),('D','CD'),('AD','ACD')]:
        a,z=map(frozenset,(m[pre],m[post]))
        assert a<=z
        assert len(z)=={'C':4+(f&r).bit_count(),'AC':5+r.bit_count(),'CD':4+f.bit_count(),'ACD':8}[post]
        record['n_'+(pre or 'empty')]=len(a)
        record['n_'+post]=len(z)
        v=u(a,z)
        vals.append(v)
        record['u_'+(pre or 'empty')]=str(v)
    record['distinct']=len(set(vals))
    rows.append(record)
with (here/'lists.csv').open('w',encoding='utf8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
print(Counter(r['distinct'] for r in rows))
print(rows[0])
print([float(F(rows[0]['u_'+s])) for s in ('empty','A','D','AD')])
