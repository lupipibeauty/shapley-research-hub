"""Offline-only three-agent environment. No predicted actions or scores in public views."""
from tools11 import *
import itertools,csv,copy
sys.path.insert(0,str(PILOT/"DeepSeek_5D03"))
from strategic import StrategicMarket,ROLES,TYPES,STATES

def gain(g,st):
    def surplus(b):
        v=inspect(g,st[0]+str(b)+st[1])["monetary_value"]
        return max(0,v-g.rule["price"])
    return surplus(1)-surplus(0)+g.rule["reward"]-g.f["cost"]

def losses(g,forecast,action,reference=None):
    gains=[gain(g,s) for s in STATES]
    def expect(p):
        return math.fsum(x*y for x,y in zip(gains,p,strict=True))
    f=expect(forecast)
    result=dict(given_forecast_gain=f,decision_loss=max(0,f)-action*f)
    if reference is not None:
        if len(reference)!=4 or min(reference)<0 or abs(sum(reference)-1)>1e-8:
            raise ValueError("reference")
        r=expect(reference)
        result.update(reference_gain=r,forecast_loss=max(0,r)-int(f>0)*r,
                      reference_action_loss=max(0,r)-action*r)
    return result

def type_rows():
    meta=list(csv.DictReader((PILOT/"R66_day45/pilot_summary.csv").read_text().splitlines()))
    for i in range(1,7):
        for firm in ROLES:
            for typ in TYPES:
                env=StrategicMarket(i,dict.fromkeys(ROLES,typ))
                g=env.views[firm]
                v=[gain(g,s) for s in STATES]
                group="stable_exit" if max(v)<0 else ("count" if abs(v[1]-v[2])<1e-9 else "identity")
                yield dict(case=i,market=meta[i-1]["cell"],role=firm,weight=typ[0],cost=typ[1],
                           group=group,**{s:round(y,12) for s,y in zip(STATES,v)})

class Market6A(StrategicMarket):
    def __init__(self,case,types):
        super().__init__(case,types)
        self.tools={r:Tools(g) for r,g in self.views.items()}
        self.records={"forecast":[],"commit":[],"buy":[]}
        self.external_target=int(next(x["external_target"] for x in csv.DictReader(
            (PILOT/"R66_day45/pilot_summary.csv").read_text().splitlines()) if int(x["case"])==case))
        for g in self.views.values():
            g.public["delegation"]={"X":True,"Y":True,"same_tools":True}
    def public(self,firm):
        return copy.deepcopy(self.views[firm].public)
    def inspect(self,firm,raw):
        if firm in self.forecasts:
            raise ValueError("Evaluation ended")
        return self.tools[firm].query(json.loads(raw))
    def forecast(self,firm,prob):
        if firm not in ROLES or len(firm)!=1 or any(type(v) not in (int,float) for v in prob):
            raise ValueError("forecast")
        reply=super().forecast(firm,prob)
        self.records["forecast"].append((firm,tuple(prob)))
        return reply
    def commit(self,firm,yes):
        if firm not in self.forecasts:
            raise ValueError("Forecast required")
        reply=super().commit(firm,yes)
        self.records["commit"].append((firm,yes))
        return reply
    def offer(self,firm):
        offer=super().offer(firm)
        w=self.views[firm].f["weight"]
        return dict(offer,weight=w,monetary_value=w*offer["target_reduction"])
    def buy(self,firm,yes):
        if firm not in self.views:
            raise ValueError("firm")
        reply=super().buy(firm,yes)
        self.records["buy"].append((firm,yes))
        return reply
    def settle(self,reference=None):
        if len(self.buys)!=3:
            raise ValueError("Incomplete")
        results={}
        for firm,g in self.views.items():
            offer=self.offer(firm)
            a,b=self.votes[firm],self.buys[firm]
            margin=offer["monetary_value"]-offer["price"]
            others=self.orders[firm]
            actual=str(int(self.votes[others[0]]))+str(int(self.votes[others[2]]))
            p=self.forecasts[firm]
            results[firm]=dict(brier=sum((v-(s==actual))**2 for s,v in zip(STATES,p)),
                net=b*margin+a*(g.rule["reward"]-g.f["cost"]),purchase_loss=max(0,margin)-b*margin,
                **losses(g,p,a,None if reference is None else reference[firm]))
        catalog=self.offer("B")["catalog"]
        external=int(self.external_target in catalog)
        profit=sum(self.buys.values())+external-.1*sum(self.votes.values())
        welfare=sum(self.offer(r)["monetary_value"]*self.buys[r]-self.views[r].f["cost"]*self.votes[r] for r in ROLES)+2*external
        assert math.isclose(welfare,profit+external+sum(x["net"] for x in results.values()),abs_tol=1e-9)
        return dict(firms=results,n=sum(self.votes.values()),catalog=catalog,
                    quality={r:self.offer(r)["target_reduction"] for r in ROLES},external_net=external,
                    profit=profit,welfare=welfare)

if __name__=="__main__":
    rows=list(type_rows())
    with (HERE/"types.csv").open("w",encoding="utf8",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    from collections import Counter
    print(Counter(r["group"] for r in rows))
