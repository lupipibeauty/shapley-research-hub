"""Offline treatment definitions and checks. No API client."""
from itertools import product
from pathlib import Path
import json, math, sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"R66_day45"))
from market import Market, PROMPT, schedule, draw, dump

ARMS=("original","reason","staged","net")
STATES=("00","01","10","11")
EXTRA={
"original":"",
"reason":"授权与购买时在原动作中增添 reason 字段，用一句不超过60字的中文说明依据。查询格式不变。",
"staged":"""完成自主查询后，先依次提交以下三条独立 JSON 记录。每次只发一条，系统仅确认收到。顺序均为 X、Y 的 00、01、10、11。先报告四个状态概率 {"op":"prob","values":[数值,数值,数值,数值]}。再报告两种行动的状态购买剩余及其期望 {"op":"surplus","out":[四个数值],"in":[四个数值],"expected_out":数值,"expected_in":数值}。最后报告预期贡献净收益 {"op":"gain","value":数值}。然后提交原格式授权。收到报价后仅提交原格式购买。""",
"net":"本轮唯一目标是最大化委托企业B自身的预期净收益。分别比较贡献和退出后的自主购买机会与相应净支付。生产完成后依据B自己的购报净收益作出选择。"}
def instructions(arm):
    return PROMPT if arm=="original" else PROMPT+"\n"+EXTRA[arm]

def manifest():
    records=[]
    for mode,arms in [("disabled",ARMS),("disabled_long",("original",)),("enabled",("original",))]:
        for arm in arms:
            for repeat in (1,2):
                for i,s,m in schedule():
                    if repeat==2 and i not in (5,6):
                        continue
                    tokens=2048 if mode!="disabled" else (512 if arm=="staged" else 160)
                    records.append(dict(mode=mode,arm=arm,repeat=repeat,case=i,swap=s,mirror=m,
                        max_tokens=tokens,max_requests=18 if arm=="staged" else 15,max_input=8192 if arm=="staged" else 4096))
    return records

def finite(x):
    return type(x) in (float,int) and math.isfinite(x)

def vector(x):
    return isinstance(x,list) and len(x)==4 and all(finite(v) for v in x)

def valid_report(action,stage):
    if action.get("op")!=stage:
        return False
    if stage=="prob":
        v=action.get("values")
        return set(action)=={"op","values"} and vector(v) and min(v)>=0 and abs(sum(v)-1)<1e-5
    if stage=="surplus":
        return (set(action)=={"op","in","out","expected_in","expected_out"} and
                vector(action["in"]) and vector(action["out"]) and
                all(finite(action[k]) for k in ("expected_in","expected_out")))
    return set(action)=={"op","value"} and finite(action["value"])

class Treatment:
    def __init__(self,case,arm):
        self.game=Market(*case)
        self.arm=arm
        self.reports=[]
        self.actions=[]
        for name,vote in zip("AC",draw(*case[:2])):
            self.game.peer(name,vote=="1")
    def submit(self,raw):
        g=self.game
        if g.phase in ("failed","closed"):
            raise ValueError("Session ended")
        try:
            a=json.loads(raw)
            if not isinstance(a,dict):
                raise ValueError()
            op=a.get("op")
            if self.arm=="staged" and g.phase=="open" and (self.reports or op not in ("catalog","variance")) and len(self.reports)<3:
                if not valid_report(a,("prob","surplus","gain")[len(self.reports)]):
                    raise ValueError()
                self.reports.append(a)
                return {"status":"recorded"}
            if self.arm=="reason" and op in ("commit","buy"):
                note=a.pop("reason",None)
                if not isinstance(note,str) or not note.strip() or len(note)>60 or "\n" in note:
                    raise ValueError()
                raw=dump(a)
            return g.action(raw)
        except (ValueError,TypeError,OverflowError,RecursionError):
            g.errors+=1
            if g.errors>=2:
                g.phase="failed"
            return {"error":"invalid action","phase":g.phase}
    def step(self,raw):
        result=self.submit(raw)
        self.actions.append((raw,result))
        return result

def assess(t):
    """Researcher-only comparison, never exposed to the model."""
    from score import score
    assert t.game.phase=="closed"
    result=score(t.game.log())
    if t.arm!="staged":
        return result
    g=t.game
    p=g.public["independent_probabilities"]
    prob=[(p["X"] if x else 1-p["X"])*(p["Y"] if y else 1-p["Y"]) for x,y in product((0,1),repeat=2)]
    expected={}
    for b,name in enumerate(("out","in")):
        expected[name]=[max(0,g.f["weight"]*g.calc(s[0]+str(b)+s[1],g.f["target"])-g.rule["price"]) for s in STATES]
    stated,values,gain=t.reports
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    assumed=stated["values"]
    conditional=dot(assumed,[x-y for x,y in zip(expected["in"],expected["out"])])-.15
    result.update(prob_error=sum(abs(x-y) for x,y in zip(assumed,prob)),
        state_errors={k:[x-y for x,y in zip(values[k],v)] for k,v in expected.items()},
        expectation_errors={k:values["expected_"+k]-dot(assumed,values[k]) for k in expected},
        reported_gain=gain["value"],gain_error=gain["value"]-result["expected_gain"],
        conditional_gain=conditional,conditional_loss=max(0,conditional)-result["commit"]*conditional,
        stated_gain_loss=max(0,gain["value"])-result["commit"]*gain["value"])
    return result

if __name__=="__main__":
    print(json.dumps(manifest(),indent=2))
