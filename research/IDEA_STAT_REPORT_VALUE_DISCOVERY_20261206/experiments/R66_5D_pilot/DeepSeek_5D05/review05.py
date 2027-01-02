"""Offline replay. Economic scoring starts after the session has ended."""
from runner import *
import csv
from collections import Counter
from hashlib import sha256

OLD=Path(os.getenv("R66_D04_LOGS", str(PILOT/"DeepSeek_5D04/runs/D04")))
JOBS=[(i,s,a) for i in (1,6,3) for s in (0,1) for a in "ABCD"]
def write(name,rows):
    with (HERE/name).open("w",newline="",encoding="utf8") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

def close(x,y):
    return abs(x-y)<=1e-5

def evaluate(tag,record,seen,probs,case,expected,commit):
    data=[]
    if not record:
        return data,{}
    for st,q,v1,v0,s1,s0,d in sorted(record["states"]):
        ref=adapter.score.T[case,st]
        r1,r0,a,b,delta=[float(ref[k]) for k in ("gross_in","gross_out","surplus_in","surplus_out","net_gain")]
        delta+=.15
        pair=seen.get(st)
        paired="" if pair is None else int(close(v1,pair[0]) and close(v0,pair[1]))
        data.append(dict(**tag,state=st,q=q,V1=v1,V0=v0,S1=s1,S0=s0,D=d,
            ref_q=probs[st],ref_V1=r1,ref_V0=r0,ref_S1=a,ref_S0=b,ref_D=delta,
            q_ok=int(close(q,probs[st])),tool_match=paired,values_ok=int(close(v1,r1) and close(v0,r0)),
            surplus_ok=int(close(s1,a) and close(s0,b)),
            positive_part_ok=int(close(s1,max(v1-1,0)) and close(s0,max(v0-1,0))),
            delta_ok=int(close(d,delta)),difference_ok=int(close(d,s1-s0))))
    weighted=math.fsum(row["q"]*row["D"] for row in data)
    g=record["G"]
    summary={k:int(all(r[k]==1 for r in data)) for k in ("q_ok","tool_match","values_ok","surplus_ok","positive_part_ok","delta_ok","difference_ok")}
    summary.update(self_G=g,self_weighted=weighted,implied_transfer=g-weighted,
        net_transfer_ok=int(close(g-weighted,-.15)),G_ok=int(close(g,expected)),
        action_follows_G=int(commit==int(g>0)) if commit!="" and not close(g,0) else "")
    return data,summary

def main():
    adapter.check_files()
    rows=[];billing=[];evaluations=[];trace=[];spent=D(0)
    order=[j for j in JOBS if j not in PLAN]+PLAN
    for i,s,arm in order:
        new=(i,s,arm) in PLAN
        paired=arm in "BD"
        mode="think" if arm in "CD" else "plain"
        file=(ROOT/f"{arm}_{i}_{s}.json" if new else OLD/f"{mode}_{i}_{s}.json")
        raw=json.loads(file.read_text(encoding="utf8"))
        assert (raw["case"],raw["swap"],raw["mode"])==(i,s,arm if new else mode)
        t=(Session12 if paired else Session)((i,s,0))
        prompt=PROMPT12 if paired else PROMPT
        messages=[dict(role="system",content=prompt),dict(role="user",content=dump(t.g.public))]
        tag=dict(market=adapter.score.T[i,"00"]["cell"],condition=f"E{s+1}",arm=arm)
        prob=t.g.public["independent_probabilities"]
        probs={st:math.prod(prob[k] if bit=="1" else 1-prob[k] for k,bit in zip("XY",st)) for st in STATES}
        gain=sum(p*float(adapter.score.T[i,st]["net_gain"]) for st,p in probs.items())
        not_sent=0;total=Counter();ids=set();seen={};fingerprints=set();bill=D(0);unverified=D(0)
        for n,c in enumerate(raw["calls"],1):
            req=c["request"]
            assert req==dict(model=adapter.MODEL,messages=messages,max_tokens=maxout(arm) if new else (320 if arm=="A" else 6144),
                    thinking={"type":"enabled" if arm in "CD" else "disabled"},stream=False,
                    **({"reasoning_effort":"low"} if arm in "CD" else {"temperature":0}))
            if new:
                assert spent+reserve(arm)<=LIMIT and D(c["reserve"])==reserve(arm)
            if raw["status"]=="PermissionError" and n==len(raw["calls"]) and "fee" not in c:
                # Original exception in save() before send. Keep the guard reserve.
                not_sent=1
            if "fee" not in c:
                unverified+=D(c["reserve"])
                if new: spent+=D(c["reserve"])
                continue
            u=c["usage"];assert cost(u)==D(c["fee"])
            bill+=cost(u)
            if new: spent+=cost(u)
            assert c["model"]==adapter.MODEL
            fingerprints.add(c["fingerprint"])
            for k in ("prompt_tokens","completion_tokens","prompt_cache_hit_tokens","prompt_cache_miss_tokens"):
                total[k]+=u[k]
            total["reasoning_tokens"]+=u["completion_tokens_details"]["reasoning_tokens"]
            total["max_output"]=max(total["max_output"],u["completion_tokens"])
            total["max_input"]=max(total["max_input"],u["prompt_tokens"])
            if "return" not in c:
                continue
            assert c["finish"]=="stop"
            out=t.step(c["action"])
            assert c["return"]==out
            messages.extend([dict(role="assistant",content=c["action"]),dict(role="user",content=dump(out))])
            if "error" in out:
                continue
            a=json.loads(c["action"])
            if a["op"] in ("inspect","inspect_pair"):
                st=out["state"] if paired else a["bits"][0]+a["bits"][2]
                ref=adapter.score.T[i,st]
                parts=(("1",out["B_join"]),("0",out["B_exit"])) if paired else [(a["bits"][1],out)]
                for bit,part in parts:
                    suffix="in" if bit=="1" else "out"
                    assert close(part["monetary_value"],float(ref["gross_"+suffix]))
                    assert "|".join(map(str,part["catalog"]))==ref["catalog_"+suffix]
                    ids.add(st[0]+bit+st[1])
                if paired:
                    seen[st]=tuple(part["monetary_value"] for _,part in parts)
                trace.append(dict(**tag,step=n,op=a["op"],input=st if paired else a["bits"],result=""))
            elif a["op"]=="calc":
                trace.append(dict(**tag,step=n,op="calc",input=dump(a["expr"]),result=out["result"]))
        assert t.g.log()==raw["log"] and t.queries==raw["queries"] and t.calculations==raw["calculations"]
        sc=adapter.score.score(t.g.log())
        complete=sc["status"]=="complete"
        assert complete==(raw["status"]=="closed")
        commit=sc.get("commit","")
        if complete:
            assert close(gain,sc["expected_gain"])
            v=float(adapter.score.T[i,sc["state"]]["gross_in" if commit else "gross_out"])
        else:
            v=""
        ev,summary=evaluate(tag,getattr(t,"record",None),seen,probs,i,gain,commit)
        evaluations.extend(ev)
        fields="q_ok tool_match values_ok surplus_ok positive_part_ok delta_ok difference_ok self_G self_weighted implied_transfer net_transfer_ok G_ok action_follows_G".split()
        rows.append(dict(**tag,status=raw["status"],G=gain,realized_state=sc.get("state",""),commit=commit,
            buy=sc.get("buy",""),value=v,auth_loss=sc.get("authorization_loss",""),buy_loss=sc.get("purchase_loss",""),
            B_net=sc.get("B_net",""),external_net=sc.get("external_net",""),queries=t.queries,distinct_products=len(ids),
            pairs=sum(st[0]+"0"+st[1] in ids and st[0]+"1"+st[1] in ids for st in STATES),
            calculations=t.calculations,invalid=t.errors,**{k:summary.get(k,"") for k in fields}))
        billing.append(dict(**tag,source="new" if new else "5D04",model=adapter.MODEL,fingerprint="|".join(sorted(fingerprints)),
            prompt_sha256=sha256(prompt.encode()).hexdigest(),calls=len(raw["calls"])-not_sent,not_sent=not_sent,limit=maxout(arm) if new else (320 if arm=="A" else 6144),
            **dict(total),visible_tokens=total["completion_tokens"]-total["reasoning_tokens"],fee_cny=bill,unverified_reserve=unverified))
    write("results.csv",rows)
    write("evaluation.csv",evaluations)
    write("usage.csv",billing)
    write("trace.csv",trace)
    print("replayed",len(rows),len(evaluations),spent)
    for a in "ABCD":
        group=[r for r in rows if r["arm"]==a]
        print(a,[(r["market"],r["condition"],r["status"],r["commit"],r["buy"],r["self_G"],r["q_ok"],r["values_ok"],r["surplus_ok"],r["net_transfer_ok"],r["G_ok"]) for r in group])
    print("fingerprints",set(r["fingerprint"] for r in billing))

if __name__=="__main__":
    main()
