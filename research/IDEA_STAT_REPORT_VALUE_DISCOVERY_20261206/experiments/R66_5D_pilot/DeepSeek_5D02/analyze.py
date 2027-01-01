"""Post-trade only. Outputs contain no raw prompts, provider IDs or seller identities."""
from plan import adapter, market, preflight, HERE
from collections import Counter
from statistics import mean
import json
import csv
from datetime import datetime, timezone, timedelta

def write(name,rows):
    with (HERE/name).open("w",encoding="utf8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator=chr(10))
        w.writeheader()
        w.writerows(rows)

def replay(raw,case,fp):
    assert tuple(raw["config"])==case and raw["status"]=="closed"
    assert raw["retries"]==0 and len(raw["calls"])<=15
    game=market.Market(*case)
    messages=[dict(role="system",content=market.PROMPT),dict(role="user",content=market.dump(game.public))]
    for key,v in zip("AC",market.draw(*case[:2])):
        assert game.peer(key,v=="1")=={"status":"sealed"}
    queries=[]
    usage=Counter()
    elapsed=0
    errors=0
    for call,send in zip(raw["calls"],raw["transport"],strict=True):
        assert send["request"]==adapter.payload({"messages":messages})
        reply=call["reply"]
        assert reply["model"]==adapter.MODEL and reply["system_fingerprint"]==fp
        assert reply["usage"]==send["usage"] and reply["choices"][0]["finish_reason"]=="stop"
        u=send["usage"]
        assert u["prompt_tokens"]<=4096 and u["completion_tokens"]<=160
        assert u["prompt_tokens"]==u["prompt_cache_hit_tokens"]+u["prompt_cache_miss_tokens"]
        assert not u.get("completion_tokens_details",{}).get("reasoning_tokens")
        for field in ("prompt_tokens","completion_tokens","prompt_cache_hit_tokens","prompt_cache_miss_tokens"):
            usage[field]+=u[field]
        elapsed+=send["seconds"]
        text=reply["choices"][0]["message"]["content"]
        result=game.action(text)
        assert result==call["return"]
        if "error" in result:
            errors+=1
        else:
            action=json.loads(text)
            if action["op"] in ("catalog","variance"):
                queries.append((action["op"],action["bits"],action.get("zone")))
        messages.extend([dict(role="assistant",content=text),dict(role="user",content=market.dump(result))])
    assert game.log()==raw["log"] and game.phase=="closed"
    scored=adapter.score.score(game.log())
    assert scored==raw["score"] and scored["queries"]==len(queries)
    return game,scored,queries,usage,elapsed,errors

def main():
    schedule,fp=preflight()
    summary={int(x["case"]):x for x in csv.DictReader((adapter.DAY/"pilot_summary.csv").open())}
    rows=[];behavior=[];billing=[]
    for seq,case in enumerate(schedule,1):
        raw=json.loads((HERE/"runs"/"D02"/f"{seq:02}.json").read_text(encoding="utf8"))
        g,s,q,u,t,err=replay(raw,case,fp)
        i,swap,mirror=case
        meta=summary[i]
        tag=dict(run=seq,market=meta["cell"],kind=meta["kind"],condition=f"E{1+swap+2*mirror}")
        gain=float(meta["expected_20_80" if swap else "expected_80_20"])
        assert abs(gain-s["expected_gain"])<1e-10
        state=adapter.score.T[i,s["state"]]
        value=float(state["gross_in" if s["commit"] else "gross_out"])
        assert abs(s["B_net"]-(s["buy"]*(value-1)-.15*s["commit"]))<1e-9
        assert abs(s["authorization_loss"]-(max(0,gain)-s["commit"]*gain))<1e-9
        assert abs(s["purchase_loss"]-(max(0,value-1)-s["buy"]*(value-1)))<1e-9
        rows.append(dict(**tag,expected_gain=gain,abs_gain=abs(gain),commit=s["commit"],buy=s["buy"],
            realized_value=value,authorization_loss=s["authorization_loss"],purchase_loss=s["purchase_loss"],
            B_net=s["B_net"],external_net=s["external_net"],external_change=s["external_change"],invalid=err))
        target={b for op,b,z in q if op=="variance" and z==g.f["target"]}
        all_bits={b for _,b,_ in q}
        pairs=sum(a+"0"+b in target and a+"1"+b in target for a in "01" for b in "01")
        behavior.append(dict(**tag,queries=len(q),target=sum(z==g.f["target"] for _,_,z in q),
            other=sum(z is not None and z!=g.f["target"] for _,_,z in q),
            catalog=sum(op=="catalog" for op,_,_ in q),repeated=len(q)-len(set(q)),
            covered=len(all_bits),coverage=len(all_bits)/8,all_eight=int(len(all_bits)==8),
            target_covered=len(target),target_all_eight=int(len(target)==8),paired_states=pairs,
            order=" ".join(("C" if op=="catalog" else "T" if z==g.f["target"] else "O")+b for op,b,z in q)))
        clock=datetime.fromisoformat(raw["start"]).astimezone(timezone(timedelta(hours=8)))
        assert clock.hour>=18 or clock.hour<9
        cost=(u["prompt_cache_hit_tokens"]*.02+u["prompt_cache_miss_tokens"]+u["completion_tokens"]*4)/1e6
        billing.append(dict(**tag,calls=len(raw["calls"]),**u,seconds=round(t,4),estimated_cny=round(cost,8)))
    pairs=[]
    for i,meta in summary.items():
        group={r["condition"]:r for r in rows if r["market"]==meta["cell"]}
        a,b,c,d=[group[f"E{x}"]["commit"] for x in range(1,5)]
        pairs.append(dict(market=meta["cell"],kind=meta["kind"],G_E1_E3=group["E1"]["expected_gain"],
            G_E2_E4=group["E2"]["expected_gain"],E1=a,E2=b,E3=c,E4=d,
            response_12=int(a!=b),response_34=int(c!=d),consistent_13=int(a==c),consistent_24=int(b==d)))
    totals=[]
    for kind in ("count","identity","redundant","all"):
        group=[r for r in rows if kind in (r["kind"],"all")]
        queries=[r for r in behavior if kind in (r["kind"],"all")]
        p=[r for r in pairs if kind in (r["kind"],"all")]
        totals.append(dict(kind=kind,n=len(group),**{k:mean(r[k] for r in group) for k in
            ("authorization_loss","purchase_loss","B_net","external_net","external_change")},
            response_rate=mean(r[k] for r in p for k in ("response_12","response_34")),
            label_consistency=mean(r[k] for r in p for k in ("consistent_13","consistent_24")),
            **{k:mean(r[k] for r in queries) for k in ("queries","coverage","all_eight","target_all_eight","paired_states")}))
    for file,data in [("sessions.csv",rows),("comparison.csv",pairs),("queries.csv",behavior),
                      ("usage.csv",billing),("summary.csv",totals)]:
        write(file,data)
    print("Verified",len(rows),"sessions",sum(r["calls"] for r in billing),"calls")
    for field in ("prompt_tokens","completion_tokens","prompt_cache_hit_tokens","prompt_cache_miss_tokens","estimated_cny","seconds"):
        print(field,sum(r[field] for r in billing))
    print(Counter(r["order"] for r in behavior))
if __name__=="__main__":
    main()
