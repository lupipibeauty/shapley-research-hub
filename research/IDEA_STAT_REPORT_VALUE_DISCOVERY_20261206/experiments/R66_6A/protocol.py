"""Three isolated conversations, with a shared production barrier."""
import os
import sys
import json
import math
from pathlib import Path
from collections import Counter

HERE = Path(__file__).resolve().parent
PILOT = Path(os.getenv("R66_PILOT", str(HERE.parent / "R66_5D_pilot")))
for folder in ("DeepSeek_5D05","DeepSeek_5D01"):
    sys.path.insert(0, str(PILOT / folder))
from tools12 import Session12, STATES, dump, check_record
from tools11 import Tools
from plan6a import Market6A, ROLES, profile_plan, TYPES, type_rows
import deepseek_one as adapter

PROMPT = (HERE / "AGENT_PROMPT.txt").read_text(encoding="utf-8-sig").strip()
DESIGN = {(i,j):p for i,j,p in profile_plan()}
FIRST = [(6,1)] + [(i,1) for i in range(1,6)]
ORDER = FIRST + [(i,j) for j in range(2,9) for i in range(1,7)]
KIND = {1:"count",2:"count",3:"repeat",4:"repeat",5:"identity",6:"identity"}
NAMES = {1:"MG_BA_1",2:"RJ_RJ_2",3:"SP_RS_5",4:"SP_PE_3",5:"DF_MG_1",6:"MG_GO_1"}


def verify_design():
    adapter.check_files()
    source = json.loads((PILOT/"DeepSeek_5D04/profiles.json").read_text(encoding="utf8"))
    assert len(ORDER)==len(set(ORDER))==48
    assert set(ORDER)==set(DESIGN)
    assert source==[dict(case=i,profile=j,types={r:list(t) for r,t in p.items()})
                    for (i,j),p in DESIGN.items()]
    assert Counter(r["group"] for r in type_rows())==dict(count=12,identity=4,stable_exit=56)


def payload(messages):
    return dict(model=adapter.MODEL, messages=list(messages), max_tokens=6144,
                stream=False, thinking={"type":"enabled"}, reasoning_effort="low")


class Agent(Session12):
    def __init__(self, market, firm):
        Tools.__init__(self,market.views[firm])
        self.market = market
        self.firm = firm
        self.record = None
        self.basis = None
        self.phase = "forecast"
        self.invalid = 0
        view = market.public(firm)
        view["role_map"] = dict(zip("XBY",market.orders[firm]))
        view["delegation"]["same_model"] = "deepseek-flash low"
        assert set(view)==set("rules base base_catalog B type_law role peers delegation role_map".split())
        assert set(view["B"])==set("records target weight cost".split())
        self.messages = [dict(role="system",content=PROMPT),dict(role="user",content=dump(view))]

    def _action(self,line):
        if len(line)>1600:
            raise ValueError("length")
        a=json.loads(line)
        op=a["op"]
        if self.phase in ("forecast","evaluate") and op in ("calc","inspect_pair"):
            out=super().step(line)
            if "error" in out:
                raise ValueError("tool")
            return out
        if self.phase=="forecast" and op=="forecast" and set(a)=={"op","values","basis"}:
            text=a["basis"]
            if not isinstance(text,str) or not text.strip() or len(text)>100:
                raise ValueError("basis")
            out=self.market.forecast(self.firm,a["values"])
            self.basis=text
            self.phase="evaluate"
            return out
        if self.phase=="evaluate" and op=="evaluate":
            check_record(a)
            self.record=a
            self.phase="commit"
            return {"status":"recorded"}
        if self.phase=="commit" and op=="commit" and set(a)=={"op","yes"}:
            out=self.market.commit(self.firm,a["yes"])
            self.phase="waiting"
            return out
        if self.phase=="buy" and op=="buy" and set(a)=={"op","yes"}:
            out=self.market.buy(self.firm,a["yes"])
            self.phase="done"
            return out
        raise ValueError("phase")

    def step(self,line):
        try:
            out=self._action(line)
        except (ValueError,TypeError,KeyError,ArithmeticError,RecursionError):
            self.invalid+=1
            out={"error":"invalid action","expected_phase":self.phase}
            if self.invalid>=2:
                self.phase="failed"
        self.messages.extend([dict(role="assistant",content=line),dict(role="user",content=dump(out))])
        return out

    def publish(self):
        if self.phase!="waiting":
            raise ValueError("not sealed")
        offer=self.market.offer(self.firm)
        self.messages.append(dict(role="user",content=dump(offer)))
        self.phase="buy"


class Round:
    def __init__(self,key):
        self.key=key
        self.market=Market6A(key[0],DESIGN[key])
        self.agents={f:Agent(self.market,f) for f in ROLES}

    def publish(self):
        if not all(a.phase=="waiting" for a in self.agents.values()):
            raise ValueError("missing votes")
        for a in self.agents.values():
            a.publish()

    def settled(self):
        assert all(a.phase=="done" for a in self.agents.values())
        return self.market.settle()
