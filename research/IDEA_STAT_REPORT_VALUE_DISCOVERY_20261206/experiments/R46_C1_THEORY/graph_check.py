"""Independent finite check of B3 extension over all labeled graphs on five vertices."""
import csv
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path

n=5
edges=list(combinations(range(n),2))
points=[F(i,4) for i in range(5)]
def loss(a,b):
    # Conditional variance at zero total. Equal priors on the two endpoints.
    return sum(2*x*y/(x+y) for x,y in ((a,b),(1-a,1-b)) if x+y)/n
def edge_mask(predicate):
    return sum(1<<k for k,(i,j) in enumerate(edges) if predicate(i,j))
def undominated(masks):
    return [m for m in masks if not any(m!=u and m|u==u for u in masks)]
def best(E,masks):
    return max((E&m).bit_count() for m in masks)
rows=[]
for t in sorted({loss(a,b) for a,b in combinations(points,2)}):
    r=max(k for k in range(1,6) if any(all(loss(a,b)<=t for a,b in combinations(S,2)) for S in combinations(points,k)))
    numerical=undominated({edge_mask(lambda i,j: loss(v[i],v[j])<=t) for v in product(points,repeat=n)})
    cuts=undominated({edge_mask(lambda i,j: v[i]!=v[j]) for v in product(range(r),repeat=n)})
    assert sorted(numerical)==sorted(cuts)
    for E in range(1<<len(edges)):
        a,b=best(E,numerical),best(E,cuts)
        assert a==b
        rows.append((str(t),r,E,a,b))
with Path(__file__).with_name('graphs.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['t','levels_grid','edges_mask','best_channel','best_cut'])
    w.writerows(rows)
print(len(rows),'graph-threshold comparisons passed')
