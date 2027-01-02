"""R66-5D03 reduced pilot. No automatic retries. Local sensitive logs under runs/."""
from pathlib import Path
import json,os,sys,urllib.request, time, datetime as dt
from decimal import Decimal as D
HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent),str(HERE.parents[1]/"DeepSeek_5D02")]
import design
from plan import preflight,adapter
from analyze import replay

ARMS=("reason","staged","thinking")
CASES=((6,1,0),(6,0,0),(1,0,0),(1,1,0),(3,0,0),(3,1,0))
ROOT=HERE/"runs"/"small"
LIMIT=D("2")
class Stop(Exception):
    pass

def config(arm):
    return (8192,512,18) if arm=="staged" else (4096,2048 if arm=="thinking" else 160,15)

def cost(usage,peak=False):
    amount=(D(usage["prompt_cache_hit_tokens"])*D(".02")+D(usage["prompt_cache_miss_tokens"])+D(usage["completion_tokens"])*4)/1000000
    return amount*(2 if peak else 1)

def reserve(arm):
    inp,out,_=config(arm)
    return D(inp*2+out*8)/1000000

def history():
    schedule,fp=preflight()
    for case in CASES:
        i=schedule.index(case)+1
        path=HERE.parents[1]/"DeepSeek_5D02/runs/D02"/f"{i:02}.json"
        old=json.loads(path.read_text(encoding="utf8"))
        replay(old,case,fp)
    return fp

def save(path,record):
    tmp=path.with_suffix(".tmp")
    tmp.write_text(json.dumps(record,ensure_ascii=False),encoding="utf8")
    tmp.replace(path)

def run(arm,case,fp,transport,spent):
    inp,out,cap=config(arm)
    t=design.Treatment(case,"original" if arm=="thinking" else arm)
    messages=[dict(role="system",content=design.instructions(t.arm)),
              dict(role="user",content=design.dump(t.game.public))]
    path=ROOT/f"{arm}_{case[0]}_{case[1]}.json"
    with path.open("x") as f:
        f.write("{}")
    record=dict(arm=arm,case=case,status="started",calls=[],retries=0)
    try:
        for _ in range(cap):
            if spent+reserve(arm)>LIMIT:
                raise Stop("budget")
            if sum(len(m["content"].encode())+16 for m in messages)+32>inp:
                raise Stop("input_guard")
            body=dict(model=adapter.MODEL,messages=list(messages),stream=False,max_tokens=out,
                      thinking={"type":"enabled" if arm=="thinking" else "disabled"})
            if arm=="thinking":
                body["reasoning_effort"]="low"
            else:
                body["temperature"]=0
            entry=dict(request=body,time=dt.datetime.now(dt.timezone.utc).isoformat(),reserved=str(reserve(arm)))
            record["calls"].append(entry)
            save(path,record)
            start=time.monotonic()
            reply=transport(body)
            entry["seconds"]=time.monotonic()-start
            u=reply["usage"]
            entry["usage"]=u
            assert u["prompt_tokens"]==u["prompt_cache_hit_tokens"]+u["prompt_cache_miss_tokens"]
            assert u["prompt_tokens"]<=inp and u["completion_tokens"]<=out
            local=dt.datetime.now(dt.timezone(dt.timedelta(hours=8)))
            peak=local.weekday()<5 and (9<=local.hour<12 or 14<=local.hour<18)
            fee=cost(u,peak)
            spent+=fee
            entry["fee"]=str(fee)
            entry["peak"]=peak
            entry["model"]=reply["model"]
            entry["fingerprint"]=reply.get("system_fingerprint")
            if reply["model"]!=adapter.MODEL or entry["fingerprint"]!=fp:
                raise Stop("model_changed")
            choice=reply["choices"][0]
            entry["finish"]=choice["finish_reason"]
            if entry["finish"]!="stop":
                raise Stop("generation_stopped")
            line=choice["message"]["content"]
            if not isinstance(line,str):
                raise Stop("invalid_message")
            entry["action"]=line
            response=t.step(line)
            entry["return"]=response
            if t.game.phase=="closed":
                record["score"]=design.assess(t)
                record["status"]="closed"
                break
            if t.game.phase=="failed":
                raise Stop("invalid_action")
            messages.extend([dict(role="assistant",content=line),dict(role="user",content=design.dump(response))])
        else:
            raise Stop("turn_limit")
    except Exception as exc:
        record["status"]=str(exc) if isinstance(exc,Stop) else type(exc).__name__
        if hasattr(exc,"code"):
            record["http_status"]=exc.code
    finally:
        record["log"]=t.game.log()
        save(path,record)
    print(arm,case,record["status"],len(record["calls"]),str(spent),flush=True)
    if record["status"] not in ("closed","generation_stopped"):
        raise SystemExit("Stopped, no retry")
    return spent

def main():
    fp=history()
    if sys.argv[1:]==["check"]:
        print("Verified six historical sessions. No inference.")
        return
    if sys.argv[1:] not in (["pilot"],["remaining"],["unstarted"]):
        raise SystemExit("Select check, pilot or remaining")
    key=os.environ["DEEPSEEK_API_KEY"].strip()
    if not key:
        raise SystemExit("Missing key")
    opener=urllib.request.build_opener(adapter.NoRedirect)
    def transport(body):
        data=design.dump(body)
        if key in data or any(x in data for x in ("sandbox_only_peer_counts","peer_draw","expected_gain","external_target","votes")):
            raise Stop("restricted")
        request=urllib.request.Request(adapter.settings(),data=data.encode(),headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"})
        with opener.open(request,timeout=90) as response:
            result=json.load(response)
        if key in design.dump(result):
            raise Stop("sensitive_response")
        return result
    if sys.argv[1]=="pilot":
        ROOT.mkdir(parents=True,exist_ok=False)
        jobs=[(a,CASES[0]) for a in ARMS]
        spent=D(0)
    else:
        logs=[json.loads(f.read_text(encoding="utf8")) for f in ROOT.glob("*.json")]
        assert all(r["status"] in ("closed","generation_stopped") for r in logs)
        done={(r["arm"],tuple(r["case"])) for r in logs}
        assert len(done)==len(logs) and all((a,CASES[0]) in done for a in ARMS)
        if sys.argv[1]==["remaining"]:
            assert len(logs)==3
        spent=sum(D(c["fee"]) for r in logs for c in r["calls"])
        jobs=[(a,c) for c in CASES[1:] for a in ARMS if (a,c) not in done]
        print("Unstarted",len(jobs),"spent",spent,flush=True)
    for arm,case in jobs:
        spent=run(arm,case,fp,transport,spent)

if __name__=="__main__":
    main()
