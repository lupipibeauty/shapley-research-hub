from pathlib import Path
import json
import sys
import os
import urllib.request
import csv

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"DeepSeek_5D01"))
import deepseek_one as adapter
from deepseek_one import market, check_files

def preflight():
    check_files()
    original=json.loads((adapter.HERE/"runs/first_connected/session.json").read_text(encoding="utf8"))
    assert original["status"]=="closed"
    fingerprint=original["calls"][0]["reply"]["system_fingerprint"]
    assert all(c["reply"]["system_fingerprint"]==fingerprint for c in original["calls"])
    schedule=market.schedule()
    assert len(schedule)==len(set(schedule))==24
    with (adapter.DAY/"schedule.csv").open() as f:
        for index,(case,row) in enumerate(zip(schedule,csv.DictReader(f),strict=True),1):
            i,s,m=case
            assert [index,i,s,m]==[int(row[k]) for k in ("run","case","swap","mirror")]
            assert market.draw(i,s)==row["peer_draw"]
            assert i in range(1,7)
    return schedule,fingerprint

def main():
    schedule,fingerprint=preflight()
    if sys.argv[1:]!=["--confirmed-24"]:
        print("Preflight OK",len(schedule))
        return
    secret=os.environ["DEEPSEEK_API_KEY"].strip()
    if not secret:
        raise SystemExit("Missing key")
    opener=urllib.request.build_opener(adapter.NoRedirect)
    def send(endpoint,raw):
        request=urllib.request.Request(endpoint,data=raw.encode("utf8"),
            headers={"Content-Type":"application/json","Authorization":"Bearer "+secret})
        with opener.open(request,timeout=90) as response:
            result=json.load(response)
        if result.get("system_fingerprint")!=fingerprint:
            raise ValueError("Fingerprint changed")
        return result
    folder=HERE/"runs"/"D02"
    folder.mkdir(parents=True,exist_ok=False)
    for index,case in enumerate(schedule,1):
        path=folder/f"{index:02d}.json"
        result=adapter.run(path,send,secret,config=case)
        print(index,result["status"],len(result["calls"]),flush=True)
        if result["status"]!="closed":
            raise SystemExit("Stopped. No automatic retry.")

if __name__=="__main__":
    main()
