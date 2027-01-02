"""One live pass. No network retry or replay. Logs must stay local."""
from protocol import *
from decimal import Decimal as D
from concurrent.futures import ThreadPoolExecutor
from threading import Lock, Event
import datetime as dt
import urllib.request
import time

ROOT=Path(os.getenv("R66_6A_LOGS",str(HERE/"runs"/"6A")))
LIMIT=D("5")
RESERVE=D("0.065536")
INPUT=8192
OUTPUT=6144
def price(usage,at):
    cn=dt.datetime.fromisoformat(at).astimezone(dt.timezone(dt.timedelta(hours=8)))
    peak=cn.weekday()<5 and (9<=cn.hour<12 or 14<=cn.hour<18)
    hit=usage["prompt_cache_hit_tokens"]
    miss=usage["prompt_cache_miss_tokens"]
    out=usage["completion_tokens"]
    assert usage["prompt_tokens"]==hit+miss and hit+miss<=INPUT and out<=OUTPUT
    return (D(hit)*D(".02")+miss+4*out)*(2 if peak else 1)/1000000

def write_log(file,log):
    tmp=file.with_suffix(".tmp")
    tmp.write_text(dump(log),encoding="utf8")
    for attempt in range(6):
        try:
            tmp.replace(file)
            return
        except PermissionError:
            if attempt==5:
                raise
            time.sleep(.1*(attempt+1))

class Budget:
    def __init__(self,spent=D(0)):
        self.total=spent
        self.lock=Lock()
        self.stop=Event()
    def hold(self):
        with self.lock:
            if self.stop.is_set() or self.total+RESERVE>LIMIT:
                self.stop.set()
                return False
            self.total+=RESERVE
            return True
    def settle(self,fee):
        assert 0<=fee<=RESERVE
        with self.lock:
            self.total+=fee-RESERVE

def transport():
    key=os.environ["DEEPSEEK_API_KEY"].strip()
    if not key:
        raise ValueError("missing key")
    endpoint=adapter.settings()
    def send(req):
        raw=dump(req)
        if key in raw or any(k in raw for k in ("sandbox_only_peer_counts","external_target","peer_draw","expected_gain","independent_probabilities")):
            raise ValueError("private field")
        request=urllib.request.Request(endpoint,data=raw.encode(),headers={
            "Content-Type":"application/json","Authorization":"Bearer "+key})
        with urllib.request.build_opener(adapter.NoRedirect).open(request,timeout=120) as response:
            data=json.load(response)
        if key in dump(data):
            raise ValueError("restricted")
        return data
    return send

def turn(agent,log,file,budget,send):
    req=payload(agent.messages)
    if sum(len(m["content"].encode())+16 for m in req["messages"])+32>INPUT:
        return "input_guard"
    if not budget.hold():
        return "budget"
    c=dict(request=req,at=dt.datetime.now(dt.timezone.utc).isoformat(),reserve=str(RESERVE))
    log["calls"].append(c)
    write_log(file,log)
    start=time.monotonic()
    reply=send(req)
    c.update(seconds=time.monotonic()-start,model=reply["model"],fingerprint=reply.get("system_fingerprint"))
    c["usage"]=reply["usage"]
    fee=price(c["usage"],c["at"])
    c["fee"]=str(fee)
    budget.settle(fee)
    choice=reply["choices"][0]
    c["finish"]=choice["finish_reason"]
    c["action"]=choice["message"].get("content")
    if c["finish"]!="stop" or c["model"]!=adapter.MODEL:
        return "truncated" if c["finish"]=="length" else "provider_stop"
    if not isinstance(c["action"],str):
        return "invalid_message"
    c["return"]=agent.step(c["action"])
    return agent.phase

def run_market(key,root,budget,send):
    i,j=key
    folder=root/f"{i}_{j}"
    folder.mkdir()
    game=Round(key)
    logs={f:dict(case=i,profile=j,firm=f,calls=[],status="started") for f in ROLES}
    files={f:folder/f"{f}.json" for f in ROLES}
    for f in ROLES:
        write_log(files[f],logs[f])
    def advance(f):
        a=game.agents[f]
        log=logs[f]
        try:
            while len(log["calls"])<21:
                status=turn(a,log,files[f],budget,send)
                log["status"]=status
                write_log(files[f],log)
                if status not in ("forecast","evaluate","commit"):
                    return
            log["status"]="turn_limit"
        except Exception as exc:
            log["status"]=type(exc).__name__
        finally:
            write_log(files[f],log)
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(advance,ROLES))
        if all(logs[f]["status"]=="waiting" for f in ROLES):
            game.publish()
            list(pool.map(advance,ROLES))
    complete=all(logs[f]["status"]=="done" for f in ROLES)
    if complete:
        outcome=game.settled()
        write_log(folder/"outcome.json",outcome)
    print(i,j,[logs[f]["status"] for f in ROLES],sum(len(logs[f]["calls"]) for f in ROLES),
          "spent+reserved",budget.total,flush=True)
    return complete

def prior():
    spent=D(0)
    for file in ROOT.glob("*_*/[ABC].json"):
        log=json.loads(file.read_text(encoding="utf8"))
        for c in log["calls"]:
            spent+=D(c.get("fee",c["reserve"]))
    return spent

def main():
    verify_design()
    stage=sys.argv[1]
    start,end={"one":(0,1),"six":(1,6),"finish_six":(4,6),"rest":(6,48)}[stage]
    if start==0:
        ROOT.mkdir(parents=True,exist_ok=False)
    assert {p.name for p in ROOT.iterdir()}=={f"{i}_{j}" for i,j in ORDER[:start]}
    if stage=="finish_six":
        assert all((ROOT/f"{i}_{j}/outcome.json").exists() for i,j in (ORDER[0],ORDER[3]))
        assert all(any(json.loads(f.read_text(encoding="utf8"))["status"]=="truncated"
                       for f in (ROOT/f"{i}_{j}").glob("[ABC].json")) for i,j in ORDER[1:3])
    else:
        assert all((ROOT/f"{i}_{j}/outcome.json").exists() for i,j in ORDER[:start])
    assert not list(ROOT.rglob("*.tmp"))
    budget=Budget(prior())
    send=transport()
    # Each market is independent. Within a market all offers await all three sealed votes.
    width=1 if start==0 else 3
    with ThreadPoolExecutor(max_workers=width) as pool:
        for n in range(start,end,width):
            if budget.stop.is_set():
                break
            jobs=ORDER[n:min(n+width,end)]
            tasks=[pool.submit(run_market,k,ROOT,budget,send) for k in jobs]
            if not all([task.result() for task in tasks]):
                print("Batch stopped, no retries")
                break
    print("Final guard balance used",budget.total,flush=True)
if __name__=="__main__":
    main()
