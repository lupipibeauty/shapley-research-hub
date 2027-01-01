"""Replay actual calls, then evaluate candidate economic policies. No remote calls."""
import csv, json, sys
from pathlib import Path
from itertools import product
from collections import Counter
from statistics import mean
from math import isclose

HERE=Path(__file__).resolve().parent
PILOT=HERE.parent
sys.path.insert(0,str(PILOT/"DeepSeek_5D02"))
from analyze import replay,adapter,preflight,market

def write(name,rows):
    with (HERE/name).open("w",encoding="utf8",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

def candidates(g):
    p=g.public["independent_probabilities"]
    w=g.f["weight"]
    price=g.rule["price"]
    cost=g.f["cost"]-g.rule["reward"]
    states=[]
    for x,y in product((0,1),repeat=2):
        prob=(p["X"] if x else 1-p["X"])*(p["Y"] if y else 1-p["Y"])
        values=[g.calc(f"{x}{b}{y}",g.f["target"]) for b in (0,1)]
        states.append((prob,*values))
    def increment(scale):
        return [max(0,scale*v1-price)-max(0,scale*v0-price) for _,v0,v1 in states]
    def weighted(entries):
        return sum(v*s[0] for v,s in zip(entries,states))
    diffs=increment(w)
    gains={"full":weighted(diffs)-cost,"omit_cost":weighted(diffs)+g.rule["reward"],
           "omit_net_cost":weighted(diffs),"ignore_prob_best":max(diffs)-cost,
           "uniform":mean(diffs)-cost,"omit_weight":weighted(increment(1))-cost,
           "gross_only":weighted([w*(v1-v0) for _,v0,v1 in states])-cost,
           "always_commit":1}
    return gains

def main():
    schedule,fp=preflight()
    first=adapter.HERE/"runs/first_connected/session.json"
    failed=json.loads((adapter.HERE/"runs/first/session.json").read_text(encoding="utf8"))
    assert failed["status"]=="request_or_protocol_error" and not failed["score"].get("commit")
    items=[("D01",first,adapter.CASE)]+[(f"{i:02}",PILOT/"DeepSeek_5D02/runs/D02"/f"{i:02}.json",c)
          for i,c in enumerate(schedule,1)]
    meta={int(r["case"]):r for r in csv.DictReader((adapter.DAY/"pilot_summary.csv").open())}
    rows=[];rules=[];counts=Counter()
    for label,path,case in items:
        raw=json.loads(path.read_text(encoding="utf8"))
        g,s,queries,usage,duration,err=replay(raw,case,fp)
        assert not err
        for call in raw["transport"]:
            msg=call["request"]["messages"]
            assert msg[0]["content"]==market.PROMPT
            assert json.loads(msg[1]["content"])==g.public
        quote=raw["calls"][-2]["return"]
        assert json.loads(raw["transport"][-1]["request"]["messages"][-1]["content"])==quote
        assert set(quote)=={"price","catalog","target_reduction"}
        assert all(k in market.PROMPT for k in ("方差下降乘需求权重","授权即获得奖励并支付成本","X与Y独立授权"))
        w=g.f["weight"];price=quote["price"];d=quote["target_reduction"]
        assert (w,g.f["cost"],g.rule["reward"],price)==(4,.25,.1,1)
        assert isclose(d*w,float(adapter.score.T[g.case,s["state"]]["gross_in" if s["commit"] else "gross_out"]))
        gain=candidates(g)
        assert isclose(gain["full"],s["expected_gain"],abs_tol=1e-10)
        p=g.public["independent_probabilities"]
        rows.append(dict(session=label,market=meta[g.case]["cell"],condition=f"E{1+g.swap+2*g.mirror}",
            calls=len(raw["calls"]),weight=w,cost=g.f["cost"],reward=g.rule["reward"],price=price,
            pX=p["X"],pY=p["Y"],reduction=d,value=w*d,margin=w*d-price,
            commit=s["commit"],buy=s["buy"],G=gain["full"],auth_loss=s["authorization_loss"],
            purchase_loss=s["purchase_loss"],B_net=s["B_net"]))
        for name,val in gain.items():
            pred=int(val>=-1e-12)
            buy=int((d if name=="omit_weight" else w*d)>=price)
            if name=="always_commit":
                buy=None
            rules.append(dict(session=label,rule=name,gain=val if name!="always_commit" else "",
                predicted_commit=pred,match_commit=int(pred==s["commit"]),predicted_buy=buy,
                match_buy="" if buy is None else int(buy==s["buy"])))
        if label!="D01":
            counts["positive"]+=w*d>price
            counts["missed"]+=w*d>price and not s["buy"]
            counts["raw_below_price"]+=d<price
    write("visibility.csv",rows)
    write("rules_by_session.csv",rules)
    result=[]
    for name in gain:
        sample=[r for r in rules if r["rule"]==name and r["session"]!="D01"]
        both=[r for r in sample if r["match_buy"]!=""]
        result.append(dict(rule=name,commit_matches=sum(r["match_commit"] for r in sample),
            buy_matches=sum(r["match_buy"] for r in both) if both else "",
            both_matches=sum(r["match_commit"]*r["match_buy"] for r in both) if both else ""))
    write("rule_summary.csv",result)
    print(counts, sum(r["calls"] for r in rows))
    print([(r["rule"],r["commit_matches"],r["buy_matches"],r["both_matches"]) for r in result])
    print("raw range",min(r["reduction"] for r in rows),max(r["reduction"] for r in rows))
if __name__=="__main__":
    main()
