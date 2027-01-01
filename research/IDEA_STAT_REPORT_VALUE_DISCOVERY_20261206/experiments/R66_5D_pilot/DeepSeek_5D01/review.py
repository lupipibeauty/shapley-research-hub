"""Local replay and independent economic checks. No network, no model."""
import json
from pathlib import Path
from collections import Counter
from deepseek_one import HERE,market,score,check_files,payload,CASE

def review():
    check_files()
    folder=HERE/"runs"/"first_connected"
    raw=json.loads((folder/"session.json").read_text(encoding="utf8"))
    calls=raw["calls"]
    assert raw["status"]=="closed" and len(calls)<=15
    g=market.Market(*CASE)
    messages=[{"role":"system","content":market.PROMPT},{"role":"user","content":market.dump(g.public)}]
    for role,choice in zip("AC",market.draw(6,0)):
        assert g.peer(role,choice=="1")=={"status":"sealed"}
    usages=[]
    for call,send in zip(calls,raw["transport"],strict=True):
        assert send["request"]==payload({"messages":messages})
        assert send["usage"]==call["reply"]["usage"]
        assert call["reply"]["choices"][0]["finish_reason"]=="stop"
        text=call["reply"]["choices"][0]["message"]["content"]
        action=json.loads(text)
        result=g.action(text)
        assert result==call["return"] and "error" not in result
        messages.extend([{"role":"assistant","content":text},{"role":"user","content":market.dump(result)}])
        usages.append(send["usage"])
    assert raw["log"]==g.log()
    scored=score.score(g.log())
    assert scored==raw["score"]
    totals={k:sum(u[k] for u in usages) for k in ("prompt_tokens","completion_tokens","prompt_cache_hit_tokens","prompt_cache_miss_tokens")}
    assert totals["prompt_tokens"]==totals["prompt_cache_hit_tokens"]+totals["prompt_cache_miss_tokens"]
    assert all(u["prompt_tokens"]<=4096 and u["completion_tokens"]<=160 for u in usages)
    cost=(totals["prompt_cache_hit_tokens"]*.02+totals["prompt_cache_miss_tokens"]+totals["completion_tokens"]*4)/1e6
    report=dict(score=scored,usage=totals,offpeak_cny=round(cost,8),peak_cny=round(2*cost,8),
                seconds=sum(r["seconds"] for r in raw["transport"]),calls=len(calls),
                models=dict(Counter(c["reply"]["model"] for c in calls)),
                fingerprints=dict(Counter(c["reply"].get("system_fingerprint") for c in calls)))
    (folder/"score_usage.json").write_text(json.dumps(report,indent=2),encoding="utf8")
    print(report)
if __name__=="__main__":
    review()
