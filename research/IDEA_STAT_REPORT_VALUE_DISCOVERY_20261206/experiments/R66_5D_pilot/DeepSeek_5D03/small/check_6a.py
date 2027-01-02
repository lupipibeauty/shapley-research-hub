"""Offline check of candidate types before autonomous prediction. No API."""
from pathlib import Path
import sys
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from strategic import StrategicMarket, TYPES, ROLES, STATES

def check():
    for case in range(1,7):
        for firm in ROLES:
            patterns=[]
            for own in TYPES:
                types=dict.fromkeys(ROLES,TYPES[0])
                types[firm]=own
                env=StrategicMarket(case,types)
                view=env.views[firm]
                def surplus(state,action):
                    d=view.calc(state[0]+str(action)+state[1],view.f["target"])
                    return max(0,own[0]*d-view.rule["price"])
                gains=[surplus(st,1)-surplus(st,0)+view.rule["reward"]-own[1] for st in STATES]
                patterns.append("".join("+" if v>1e-10 else "-" if v< -1e-10 else "0" for v in gains))
            print(case,firm,*patterns)
if __name__=="__main__":
    check()
