"""R66-6A offline environment. No API or strategic policy is embedded."""
import copy
from itertools import product
from design import Market,STATES,finite,vector
from market import dump
import json

ROLES="ABC"
# Same opportunity and same type law for every firm. Type draws are external.
TYPES=tuple(product((2,4),(.25,.4)))

class StrategicMarket:
    def __init__(self,case,types):
        if case not in range(1,7) or set(types)!=set(ROLES) or any(v not in TYPES for v in types.values()):
            raise ValueError("Unknown market or type")
        self.views={}
        self.orders={}
        self.forecasts={}
        self.votes={}
        self.offers={}
        self.buys={}
        base=Market(case,0,0)
        data=dict(base.e["sandbox_only_peer_counts"],B=base.f["records"])
        for firm in ROLES:
            others=[r for r in ROLES if r!=firm]
            self.orders[firm]=others[0]+firm+others[1]
            g=Market(case,0,0)
            g.e=copy.deepcopy(g.e)
            g.e["sandbox_only_peer_counts"]={"A":data[others[0]],"C":data[others[1]]}
            weight,cost=types[firm]
            g.f=dict(records=copy.deepcopy(data[firm]),target=base.f["target"],weight=weight,cost=cost)
            g.public=dict(rules=g.rule,base=g.base,base_catalog=g.calc("000",None),B=g.f,
                type_law=dict(common_target=g.f["target"],weights=[2,4],costs=[.25,.4],
                              independent=True,probability_per_type=.25),
                role="B",peers=["X","Y"])
            self.views[firm]=g
    def inspect(self,firm,raw):
        if firm in self.votes:
            raise ValueError("Closed inspection")
        a=json.loads(raw)
        if not isinstance(a,dict) or a.get("op") not in ("variance","catalog"):
            raise ValueError("Inspection only")
        return self.views[firm].action(raw)
    def forecast(self,firm,prob):
        if firm in self.forecasts or firm in self.votes or not vector(prob) or min(prob)<0 or abs(sum(prob)-1)>1e-5:
            raise ValueError("Invalid forecast")
        self.forecasts[firm]=tuple(prob)
        return {"status":"sealed"}
    def commit(self,firm,yes):
        if firm in self.votes or type(yes)!=bool or self.views[firm].phase!="open":
            raise ValueError("Invalid commitment")
        self.votes[firm]=yes
        if len(self.votes)==3:
            for role,g in self.views.items():
                bits="".join(str(int(self.votes[r])) for r in self.orders[role])
                self.offers[role]=dict(catalog=g.calc(bits,None),target_reduction=g.calc(bits,g.f["target"]),price=g.rule["price"])
        return {"status":"sealed"}
    def offer(self,firm):
        if len(self.votes)!=3:
            raise ValueError("Await all votes")
        return copy.deepcopy(self.offers[firm])
    def buy(self,firm,yes):
        if len(self.votes)!=3 or firm in self.buys or type(yes)!=bool:
            raise ValueError("Invalid purchase")
        self.buys[firm]=yes
        return {"status":"sealed"}
    def score(self):
        if len(self.buys)!=3:
            raise ValueError("Incomplete")
        output={}
        for role,g in self.views.items():
            w=g.f["weight"];p=g.rule["price"];cost=g.f["cost"];reward=g.rule["reward"]
            a=self.votes[role];b=self.buys[role]
            value=w*self.offers[role]["target_reduction"]
            result=dict(net=b*(value-p)+a*(reward-cost),purchase_loss=max(0,value-p)-b*(value-p))
            if role in self.forecasts:
                other=self.orders[role]
                event=str(int(self.votes[other[0]]))+str(int(self.votes[other[2]]))
                probs=self.forecasts[role]
                result["brier"]=sum((pr-int(event==s))**2 for s,pr in zip(STATES,probs))
                def surplus(s,action):
                    bits=s[0]+str(action)+s[1]
                    return max(0,w*g.calc(bits,g.f["target"])-p)
                gain=sum(pr*(surplus(s,1)-surplus(s,0)) for s,pr in zip(STATES,probs))+reward-cost
                result.update(given_forecast_gain=gain,decision_loss=max(0,gain)-a*gain)
            output[role]=result
        profit=sum(self.buys.values())-sum(self.votes.values())*.1
        welfare=sum(self.offers[r]["target_reduction"]*self.views[r].f["weight"]*self.buys[r]
                    -self.views[r].f["cost"]*self.votes[r] for r in ROLES)
        assert abs(welfare-profit-sum(x["net"] for x in output.values()))<1e-9
        return dict(firms=output,profit=profit,welfare=welfare)
