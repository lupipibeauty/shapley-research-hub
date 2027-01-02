"""Researcher-only frozen profile design and reference rule. No model requests."""
from market6a import *
import random

def profile_plan():
    # Independent draws within each firm, then independently permute each balanced column.
    for case in range(1,7):
        cols=[]
        for role in ROLES:
            col=list(TYPES)*2
            random.Random(66000+case*10+ROLES.index(role)).shuffle(col)
            cols.append(col)
        for j,profile in enumerate(zip(*cols),1):
            yield case,j,dict(zip(ROLES,profile))

def reference_distribution(case):
    """An exogenous policy benchmark, not an estimate of the models' actual beliefs."""
    # Firms use a uniform joint prior on peers, and act on positive expected net gain.
    decisions={}
    for role in ROLES:
        decisions[role]=[]
        for typ in TYPES:
            m=Market6A(case,dict.fromkeys(ROLES,typ))
            v=m.views[role]
            decisions[role].append(sum(gain(v,s) for s in STATES)>0)
    ref={}
    for role in ROLES:
        order=[r for r in ROLES if r!=role]
        states=[str(int(x))+str(int(y)) for x,y in itertools.product(*(decisions[r] for r in order))]
        ref[role]=[states.count(s)/16 for s in STATES]
    return ref

def main():
    profiles=list(profile_plan())
    assert len(profiles)==48
    for i in range(1,7):
        for role in ROLES:
            assert all(sum(p[role]==typ for c,j,p in profiles if c==i)==2 for typ in TYPES)
    data=[dict(case=i,profile=j,types=p) for i,j,p in profiles]
    (HERE/"profiles.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf8",newline=chr(10))
    print("48 profile assignments, no paid sessions")
    for i in range(1,7):
        print(i,reference_distribution(i))
if __name__=="__main__":
    main()
