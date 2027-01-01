"""D1 single session. Original market and scorer are imported read-only."""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import sys
import time
import urllib.error
import urllib.request

HERE = Path(__file__).resolve().parent
DAY = HERE.parent / "R66_day45"
if not DAY.exists():
    raise FileNotFoundError("Place this adapter beside R66_day45")
sys.path.insert(0,str(DAY))
import run_agent
import market
import score

MODEL = "deepseek-flash"
CASE = (6,0,0)
URL = "https://api.deepseek.com"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args):
        return None

def settings():
    base = os.getenv("DEEPSEEK_BASE_URL",URL).rstrip("/")
    name = os.getenv("DEEPSEEK_MODEL",MODEL)
    if base not in (URL,URL+"/v1") or name != MODEL:
        raise SystemExit("Check official endpoint and model configuration")
    return base+"/chat/completions"

def payload(request):
    return dict(model=MODEL, messages=request["messages"], max_tokens=160,
                temperature=0, thinking={"type":"disabled"}, stream=False)

def check_files():
    for line in (DAY/"SHA256SUMS").read_text().splitlines():
        digest,name = line.split()
        if name=="replay.jsonl":
            continue
        if hashlib.sha256((DAY/name).read_bytes()).hexdigest()!=digest:
            raise ValueError("Frozen file mismatch: "+name)
    assert len(market.ENV)==6
    for entry in market.ENV:
        assert entry["public_rule"]==dict(min_records=5,min_sellers=2,total="exact sum",price=1,reward=.1)
        assert entry["focal_private"]["cost"]==.25 and entry["focal_private"]["weight"]==4
    assert market.ENV[5]["focal_private"]["target"]==76

def run(path,transport,secret,config=CASE):
    endpoint=settings()
    trace=[]
    def save(report):
        report.update(endpoint=endpoint,transport=trace,revision="91b64c8",retries=0)
        data=market.dump(report)
        if secret and secret in data:
            raise RuntimeError("Sensitive data detected")
        temp=path.with_suffix(".tmp")
        temp.write_text(data,encoding="utf8")
        temp.replace(path)
    def send(req):
        body=payload(req)
        raw=market.dump(body)
        if any(k in raw for k in ("sandbox_only_peer_counts","candidate_refs","external_target",
                                  "net_gain","peer_draw","mirror","expected_gain","votes")):
            raise ValueError("Restricted field")
        if secret and secret in raw:
            raise ValueError("Sensitive input")
        record=dict(at=run_agent.now(),request=body,retries=0)
        trace.append(record)
        start=time.monotonic()
        try:
            response=transport(endpoint,raw)
            if secret and secret in market.dump(response):
                raise ValueError("Sensitive response")
            record["usage"]=response.get("usage")
            msg=response["choices"][0]["message"]
            if msg.get("reasoning_content") or response["usage"].get("completion_tokens_details",{}).get("reasoning_tokens"):
                raise ValueError("Unexpected thinking mode")
            if response["model"]!=MODEL:
                raise ValueError("Unexpected model")
            return response
        except Exception as error:
            record["error"]=type(error).__name__
            if isinstance(error,urllib.error.HTTPError):
                record["status"]=error.code
            raise
        finally:
            record["seconds"]=time.monotonic()-start
    report=run_agent.session(config,MODEL,send,save)
    if report["status"]=="closed":
        assert score.score(report["log"])==report["score"]
    return report

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--one",action="store_true",required=True)
    args=parser.parse_args()
    check_files()
    secret=os.getenv("DEEPSEEK_API_KEY","").strip()
    if not secret:
        raise SystemExit("Set DEEPSEEK_API_KEY locally")
    opener=urllib.request.build_opener(NoRedirect)
    def transport(endpoint,raw):
        req=urllib.request.Request(endpoint,data=raw.encode("utf8"),
            headers={"Authorization":"Bearer "+secret,"Content-Type":"application/json"})
        with opener.open(req,timeout=90) as response:
            return json.load(response)
    folder=HERE/"runs"/"first_connected"
    folder.mkdir(parents=True,exist_ok=False)
    report=run(folder/"session.json",transport,secret)
    print(report["status"],len(report["calls"]),report.get("error"),report.get("http_status"))
    if report["status"]!="closed":
        sys.exit(1)

if __name__=="__main__":
    main()
