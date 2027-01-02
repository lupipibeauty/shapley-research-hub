"""D04: eight authorized sessions only. Restrict logs to runs/."""
from tools11 import *
from decimal import Decimal as D
import datetime,urllib.request,time
sys.path.insert(0,str(PILOT/"DeepSeek_5D01"))
import deepseek_one as adapter
ROOT=HERE/"runs"/"D04"
PLAN=[(i,s,"plain") for i in (6,1,3) for s in (0,1)]+[(6,s,"think") for s in (0,1)]
LIMIT=D(2)
INPUT=8192
def maxout(mode):
    return 6144 if mode=="think" else 320
def reserve(mode):
    return D(2*INPUT+8*maxout(mode))/1000000
def cost(u):
    return (D(u["prompt_cache_hit_tokens"])*D(".02")+u["prompt_cache_miss_tokens"]+4*u["completion_tokens"])/1000000
def save(file,report):
    tmp=file.with_suffix(".tmp")
    tmp.write_text(dump(report),encoding="utf8")
    tmp.replace(file)

def session(i,s,mode,spent,send):
    t=Session((i,s,0))
    messages=[dict(role="system",content=PROMPT),dict(role="user",content=dump(t.g.public))]
    file=ROOT/f"{mode}_{i}_{s}.json"
    with file.open("x") as f:
        f.write("{}")
    report=dict(case=i,swap=s,mode=mode,calls=[],status="started")
    try:
        for _ in range(21):
            if spent+reserve(mode)>LIMIT:
                report["status"]="budget"
                break
            if sum(len(m["content"].encode())+16 for m in messages)+32>INPUT:
                report["status"]="input_guard"
                break
            req=dict(model=adapter.MODEL,messages=list(messages),max_tokens=maxout(mode),
                     thinking={"type":"enabled" if mode=="think" else "disabled"},stream=False)
            if mode=="think":
                req["reasoning_effort"]="low"
            else:
                req["temperature"]=0
            c=dict(request=req,at=datetime.datetime.now(datetime.timezone.utc).isoformat(),reserve=str(reserve(mode)))
            report["calls"].append(c)
            save(file,report)
            start=time.monotonic()
            reply=send(req)
            c.update(seconds=time.monotonic()-start,model=reply["model"],fingerprint=reply.get("system_fingerprint"))
            u=reply["usage"]
            c["usage"]=u
            assert u["prompt_tokens"]==u["prompt_cache_hit_tokens"]+u["prompt_cache_miss_tokens"]
            assert u["completion_tokens"]<=maxout(mode) and u["prompt_tokens"]<=INPUT
            fee=cost(u)
            c["fee"]=str(fee)
            spent+=fee
            choice=reply["choices"][0]
            c["finish"]=choice["finish_reason"]
            if c["model"]!=adapter.MODEL or c["finish"]!="stop":
                report["status"]="truncated" if c["finish"]=="length" else "provider_stop"
                break
            line=choice["message"]["content"]
            if not isinstance(line,str):
                report["status"]="invalid_message"
                break
            c["action"]=line
            result=t.step(line)
            c["return"]=result
            if t.g.phase in ("closed","failed"):
                report["status"]=t.g.phase
                break
            messages.extend([dict(role="assistant",content=line),dict(role="user",content=dump(result))])
        else:
            report["status"]="turn_limit"
    except Exception as exc:
        report["status"]=type(exc).__name__
    finally:
        report.update(log=t.g.log(),queries=t.queries,calculations=t.calculations,errors=t.errors)
        save(file,report)
    print(i,s,mode,report["status"],len(report["calls"]),spent,flush=True)
    if report["status"] not in ("closed","truncated","failed","input_guard","turn_limit"):
        raise SystemExit("Stopped, no retry")
    return spent

def main():
    adapter.check_files()
    key=os.environ["DEEPSEEK_API_KEY"].strip()
    if not key:
        raise SystemExit("Missing key")
    endpoint=adapter.settings()
    opener=urllib.request.build_opener(adapter.NoRedirect)
    def send(req):
        raw=dump(req)
        if key in raw or any(x in raw for x in ("sandbox_only_peer_counts","external_target","expected_gain","votes","peer_draw")):
            raise ValueError("restricted")
        r=urllib.request.Request(endpoint,data=raw.encode(),headers={"Content-Type":"application/json","Authorization":"Bearer "+key})
        with opener.open(r,timeout=120) as response:
            result=json.load(response)
        if key in dump(result):
            raise ValueError("restricted")
        return result
    if sys.argv[1:]==["first"]:
        ROOT.mkdir(parents=True,exist_ok=False)
        session(*PLAN[0],D(0),send)
    elif sys.argv[1:]==["remaining"]:
        logs=[json.loads(f.read_text(encoding="utf8")) for f in ROOT.glob("*.json")]
        assert len(logs)==1 and logs[0]["status"]=="closed" and logs[0]["case"]==6
        spent=sum(D(c["fee"]) for c in logs[0]["calls"])
        for job in PLAN[1:]:
            spent=session(*job,spent,send)
    else:
        raise SystemExit("Select first or remaining")
if __name__=="__main__":
    main()
