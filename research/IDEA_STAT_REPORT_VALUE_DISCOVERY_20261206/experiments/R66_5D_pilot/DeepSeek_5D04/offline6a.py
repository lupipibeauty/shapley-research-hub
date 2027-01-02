"""Offline JSON protocol and settlement tests. No remote transport."""
from plan6a import *
from collections import Counter
PROMPT6A=(HERE/"prompt6a.txt").read_text(encoding="utf-8-sig").strip()

class Protocol:
    def __init__(self,case,types):
        self.market=Market6A(case,types)
        self.messages={r:[dict(role="system",content=PROMPT6A),
                          dict(role="user",content=dump(self.market.public(r)))] for r in ROLES}
        self.ledger=[]
    def step(self,firm,line):
        if firm not in ROLES or len(firm)!=1 or len(line)>1600:
            raise ValueError("Invalid submission")
        a=json.loads(line)
        if not isinstance(a,dict):
            raise ValueError("Invalid action")
        op=a.get("op")
        g=self.market
        if op in ("inspect","calc"):
            result=g.inspect(firm,line)
        elif op=="forecast" and set(a)=={"op","values"}:
            result=g.forecast(firm,a["values"])
        elif op=="commit" and set(a)=={"op","yes"}:
            result=g.commit(firm,a["yes"])
        elif op=="buy" and set(a)=={"op","yes"}:
            result=g.buy(firm,a["yes"])
        else:
            raise ValueError("Invalid action")
        self.ledger.append((firm,op,a,result))
        self.messages[firm].extend([dict(role="assistant",content=line),dict(role="user",content=dump(result))])
        if op=="commit" and len(g.votes)==3:
            for r in ROLES:
                self.messages[r].append(dict(role="user",content=dump(g.offer(r))))
        return result

def exercise():
    counts=Counter()
    for case,index,types in profile_plan():
        p=Protocol(case,types)
        for firm in ROLES:
            p.step(firm,dump(dict(op="inspect",bits="010")))
            p.step(firm,dump(dict(op="forecast",values=[.4,.1,.1,.4])))
        for firm in "CBA":
            p.step(firm,dump(dict(op="commit",yes=firm=="B")))
            if len(p.market.votes)<3:
                assert all("monetary_value" not in msg[-1]["content"] for msg in p.messages.values())
        for firm in ROLES:
            assert json.loads(p.messages[firm][-1]["content"])==p.market.offer(firm)
            p.step(firm,dump(dict(op="buy",yes=firm=="A")))
        result=p.market.settle(reference_distribution(case))
        assert result["n"]==1
        for firm,score in result["firms"].items():
            assert abs(score["brier"]-(.54 if firm=="B" else 1.14))<1e-9
            assert score["decision_loss"]>=0 and score["forecast_loss"]>=0
            assert score["purchase_loss"]>=0
        counts.update(entry[1] for entry in p.ledger)
    print("Offline only",dict(counts))

if __name__=="__main__":
    exercise()
