"""Offline verification and anonymized outputs. No API requests."""
import small as s
from small import design,adapter
import csv,json
from pathlib import Path
from decimal import Decimal as D
from collections import Counter
from statistics import mean

def write(name,rows):
    with (s.HERE/name).open("w",encoding="utf8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

def verify(raw,fp):
    arm=raw["arm"]
    case=tuple(raw["case"])
    t=design.Treatment(case,"original" if arm=="thinking" else arm)
    messages=[dict(role="system",content=design.instructions(t.arm)),
              dict(role="user",content=design.dump(t.game.public))]
    inp,out,cap=s.config(arm)
    assert len(raw["calls"])<=cap and raw["retries"]==0
    charge=D(0)
    for c in raw["calls"]:
        req=c["request"]
        assert req["messages"]==messages and req["model"]==adapter.MODEL and req["max_tokens"]==out
        assert req["thinking"]["type"]==("enabled" if arm=="thinking" else "disabled")
        if "usage" not in c:
            assert raw["status"]=="IncompleteRead" and c is raw["calls"][-1]
            break
        assert c["fingerprint"]==fp and c["model"]==adapter.MODEL
        assert c["usage"]["prompt_tokens"]<=inp and c["usage"]["completion_tokens"]<=out
        if c["finish"]=="length":
            assert raw["status"]=="generation_stopped" and c is raw["calls"][-1]
            assert c["usage"]["completion_tokens"]==out and "action" not in c
            charge+=D(c["fee"])
            break
        assert c["finish"]=="stop"
        assert D(c["fee"])==s.cost(c["usage"],c["peak"])
        charge+=D(c["fee"])
        action=c["action"]
        response=t.step(action)
        assert response==c["return"]
        messages.extend([dict(role="assistant",content=action),dict(role="user",content=design.dump(response))])
    assert t.game.log()==raw["log"]
    if raw["status"]!="closed":
        assert t.game.phase=="open" and "B" not in t.game.votes
        return t,None,charge
    scored=design.assess(t)
    assert scored==raw["score"]
    return t,scored,charge

def detail(case,arm,score):
    i,swap,_=case
    truth=adapter.score.T[i,score["state"]]
    v=float(truth["gross_in" if score["commit"] else "gross_out"])
    return dict(market=truth["cell"],condition=f"E{1+swap}",arm=arm,G=score["expected_gain"],
                commit=score["commit"],buy=score["buy"],value=v,margin=v-1,queries=score["queries"],
                authorization_loss=score["authorization_loss"],purchase_loss=score["purchase_loss"],
                B_net=score["B_net"],external_net=score["external_net"])

def main():
    schedule,fp=s.preflight()
    rows=[];usage=[];stages=[]
    for case in s.CASES:
        ref=s.HERE.parents[1]/"DeepSeek_5D02/runs/D02"/f"{schedule.index(case)+1:02}.json"
        raw=json.loads(ref.read_text(encoding="utf8"))
        _,score,*_=s.replay(raw,case,fp)
        rows.append(detail(case,"original",score))
        for arm in s.ARMS:
            path=s.ROOT/f"{arm}_{case[0]}_{case[1]}.json"
            if not path.exists():
                continue
            raw=json.loads(path.read_text(encoding="utf8"))
            assert raw["arm"]==arm and tuple(raw["case"])==case
            if raw["status"]!="closed":
                print(arm,case,raw["status"])
            t,score,charge=verify(raw,fp)
            row=detail(case,arm,score) if score else dict(rows[-1],arm=arm,queries=t.game.queries)
            if not score:
                for k in ("commit","buy","value","margin","authorization_loss","purchase_loss","B_net","external_net"):
                    row[k]=""
            rows.append(row)
            totals=Counter()
            for call in raw["calls"]:
                if "usage" not in call:
                    continue
                u=call["usage"]
                for k in ("prompt_tokens","completion_tokens","prompt_cache_hit_tokens","prompt_cache_miss_tokens"):
                    totals[k]+=u[k]
                totals["reasoning_tokens"]+=u.get("completion_tokens_details",{}).get("reasoning_tokens",0)
            usage.append(dict(market=row["market"],condition=row["condition"],arm=arm,status=raw["status"],calls=len(raw["calls"]),
                              **totals,missing_usage=sum("usage" not in c for c in raw["calls"]),fee_cny=charge,invalid=t.game.errors))
            if arm=="staged" and score:
                p,v,g=t.reports
                stages.append(dict(market=row["market"],condition=row["condition"],probabilities=design.dump(p["values"]),
                    out=design.dump(v["out"]),in_surplus=design.dump(v["in"]),expected_out=v["expected_out"],
                    expected_in=v["expected_in"],reported_gain=g["value"],true_gain=row["G"],
                    probability_error=score["prob_error"],max_state_error=max(abs(x) for a in score["state_errors"].values() for x in a),
                    gain_error=score["gain_error"],commit=row["commit"]))
    write("comparisons.csv",rows)
    write("usage.csv",usage)
    write("stages.csv",stages)
    for arm in ("original",*s.ARMS):
        sample=[r for r in rows if r["arm"]==arm and r["commit"]!=""]
        positive=[r for r in sample if r["margin"]>0]
        print(arm,len(sample),sum(r["commit"] for r in sample),sum(r["buy"] for r in positive),len(positive),
              [round(mean(r[k] for r in sample),5) for k in ("authorization_loss","purchase_loss","B_net")])
    print("Total",len(usage),sum(r["fee_cny"] for r in usage),sum(r["calls"] for r in usage))
    assert sum(r["fee_cny"] for r in usage)<=s.LIMIT
if __name__=="__main__":
    main()
