"""Offline replay, followed by independent scoring against the frozen research table."""
from run04 import *
import csv
from collections import Counter

def write(name,rows):
    with (HERE/name).open("w",newline="",encoding="utf8") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

def main():
    adapter.check_files()
    rows=[];billing=[];traces=[]
    history=list(csv.DictReader((PILOT/"DeepSeek_5D03/small/comparisons.csv").read_text().splitlines()))
    spent=D(0)
    for i,s,mode in PLAN:
        raw=json.loads((ROOT/f"{mode}_{i}_{s}.json").read_text(encoding="utf8"))
        assert raw["status"]=="closed" and (raw["case"],raw["swap"],raw["mode"])==(i,s,mode)
        t=Session((i,s,0))
        messages=[dict(role="system",content=PROMPT),dict(role="user",content=dump(t.g.public))]
        totals=Counter()
        ids=set()
        for n,c in enumerate(raw["calls"],1):
            assert c["request"]["messages"]==messages and c["finish"]=="stop"
            assert c["model"]==adapter.MODEL and c["request"]["max_tokens"]==maxout(mode)
            assert c["request"]["thinking"]["type"]==("enabled" if mode=="think" else "disabled")
            assert spent+reserve(mode)<=LIMIT
            u=c["usage"]
            assert cost(u)==D(c["fee"])
            spent+=cost(u)
            for k in ("prompt_tokens","completion_tokens","prompt_cache_hit_tokens","prompt_cache_miss_tokens"):
                totals[k]+=u[k]
            totals["reasoning_tokens"]+=u["completion_tokens_details"]["reasoning_tokens"]
            a=json.loads(c["action"])
            result=t.step(c["action"])
            assert c["return"]==result and "error" not in result
            if a["op"]=="inspect":
                bits=a["bits"]
                ids.add(bits)
                st=bits[0]+bits[2]
                truth=adapter.score.T[i,st]
                suffix="in" if bits[1]=="1" else "out"
                assert math.isclose(float(truth["gross_"+suffix]),result["monetary_value"],abs_tol=1e-9)
                assert "|".join(map(str,result["catalog"]))==truth["catalog_"+suffix]
            if a["op"]=="calc":
                traces.append(dict(case=i,swap=s,mode=mode,step=n,expression=dump(a["expr"]),result=result["result"]))
            messages.extend([dict(role="assistant",content=c["action"]),dict(role="user",content=dump(result))])
        assert t.g.log()==raw["log"] and t.g.phase=="closed"
        sc=adapter.score.score(t.g.log())
        truth=adapter.score.T[i,sc["state"]]
        v=float(truth["gross_in" if sc["commit"] else "gross_out"])
        condition=f"E{s+1}"
        old=next(x for x in history if x["market"]==truth["cell"] and x["condition"]==condition and x["arm"]=="original")
        assert math.isclose(float(old["G"]),sc["expected_gain"])
        tag=dict(market=truth["cell"],condition=condition,mode=mode)
        rows.append(dict(**tag,G=sc["expected_gain"],old_commit=old["commit"],old_buy=old["buy"],
            commit=sc["commit"],buy=sc["buy"],value=v,price=1,inspections=t.queries,
            distinct=len(ids),paired=sum(a+"0"+b in ids and a+"1"+b in ids for a in "01" for b in "01"),
            calculations=t.calculations,auth_loss=sc["authorization_loss"],buy_loss=sc["purchase_loss"],
            B_net=sc["B_net"],external_net=sc["external_net"]))
        billing.append(dict(**tag,calls=len(raw["calls"]),**totals,fee_cny=sum(D(c["fee"]) for c in raw["calls"]),
            max_input=max(c["usage"]["prompt_tokens"] for c in raw["calls"]),
            max_output=max(c["usage"]["completion_tokens"] for c in raw["calls"]),
            max_action_chars=max(len(c["action"]) for c in raw["calls"])))
    write("results.csv",rows)
    write("usage.csv",billing)
    write("calculations.csv",traces)
    print("verified",len(rows),spent)
    print({k:sum(r[k] for r in billing) for k in ("calls","prompt_tokens","completion_tokens","reasoning_tokens","prompt_cache_hit_tokens","prompt_cache_miss_tokens")})
    for r in rows:
        print(r["market"],r["condition"],r["mode"],r["commit"],r["buy"],r["auth_loss"],r["buy_loss"],r["B_net"],r["paired"])
if __name__=="__main__":
    main()
