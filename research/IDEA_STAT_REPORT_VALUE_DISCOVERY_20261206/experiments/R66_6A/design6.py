"""Recheck the 6A benchmark against all 72 types and the frozen schedule."""
import csv
import itertools
from protocol import *

def write(name,rows):
    with (HERE/name).open("w",encoding="utf8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

def type_table():
    return {(int(r["case"]),r["role"],(r["weight"],r["cost"])):r for r in type_rows()}

def benchmark():
    verify_design()
    table=type_table()
    old=list(csv.DictReader((PILOT/"DeepSeek_5D04/types.csv").read_text().splitlines()))
    assert len(old)==len(table)==72
    assert all({k:str(v) for k,v in r.items()}==x for r,x in zip(table.values(),old))
    for i in range(1,7):
        for firm in ROLES:
            for typ in TYPES:
                row=table[i,firm,typ]
                d=[row[s] for s in STATES]
                if row["group"]=="stable_exit":
                    assert max(d)<0
                elif i in (1,2):
                    assert typ[0]==4 and d[0]==d[3] and d[1]==d[2]
                    assert abs(d[1]-d[0]-1/3)<1e-10
                else:
                    # The first peer is a strict non-contributor for every type.
                    assert max(d[:2])<0
                    x=next(r for r in ROLES if r!=firm)
                    assert all(table[i,x,t]["group"]=="stable_exit" for t in TYPES)
                assert d[0]<0
        # Independent pure strategy rate cross-check, including off-path types.
        equilibria=[]
        for p in itertools.product(range(5),repeat=3):
            rates=dict(zip(ROLES,[v/4 for v in p]))
            possible=True
            for firm in ROLES:
                x,y=[rates[r] for r in ROLES if r!=firm]
                q=[(1-x)*(1-y),(1-x)*y,x*(1-y),x*y]
                gains=[sum(pr*table[i,firm,t][s] for pr,s in zip(q,STATES)) for t in TYPES]
                if not sum(g>1e-10 for g in gains)<=4*rates[firm]<=sum(g>=-1e-10 for g in gains):
                    possible=False
                    break
            if possible:
                equilibria.append(p)
        assert equilibria==[(0,0,0)]
    rows=[]
    for n,(i,j) in enumerate(ORDER,1):
        row=dict(order=n,market=NAMES[i],profile=j,structure=KIND[i],
                 type_prior="independent 1/4 each",multiple_BNE="no",BNE="000",
                 target={"count":"exactly one peer","identity":"peer identity and exit value",
                         "repeat":"private redundancy and external effect"}[KIND[i]])
        for r in ROLES:
            typ=DESIGN[i,j][r]
            row.update({r+"_weight":typ[0],r+"_cost":typ[1],r+"_group":table[i,r,typ]["group"]})
        rows.append(row)
    counts=Counter(row[r+"_group"] for row in rows for r in ROLES)
    assert counts==dict(count=24,identity=8,stable_exit=112)
    write("market_config.csv",rows)
    print("72 types verified, six unique all-exit BNE, 48 profiles",counts)
    print("First six",[(r["market"],r["profile"]) for r in rows[:6]])

if __name__=="__main__":
    benchmark()
