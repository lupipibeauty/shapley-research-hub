"""T1.1. The calculator has no market input or access to the scoring table."""
from pathlib import Path
import sys,math,json,os
HERE=Path(__file__).resolve().parent
PILOT=Path(os.getenv("R66_PILOT",str(HERE.parent)))
sys.path.insert(0,str(PILOT/"R66_day45"))
from market import Market,draw,dump
PROMPT=(HERE/"prompt.txt").read_text(encoding="utf-8-sig").strip()

def calculate(expr):
    count=0
    def read(node,depth=0):
        nonlocal count
        count+=1
        if count>64 or depth>6:
            raise ValueError("expression size")
        if type(node) in (int,float):
            v=float(node)
        else:
            if not isinstance(node,dict) or not isinstance(node.get("args"),list):
                raise ValueError("expression")
            fn=node["fn"]
            if set(node)!=({"fn","args","weights"} if fn=="weighted" else {"fn","args"}):
                raise ValueError("fields")
            args=[read(a,depth+1) for a in node["args"]]
            if not 1<=len(args)<=16:
                raise ValueError("arity")
            if fn in ("add","sub","mul","div") and len(args)==2:
                a,b=args
                v={"add":lambda:a+b,"sub":lambda:a-b,"mul":lambda:a*b,"div":lambda:a/b}[fn]()
            elif fn=="sum":
                v=math.fsum(args)
            elif fn=="product":
                v=math.prod(args)
            elif fn=="positive" and len(args)==1:
                v=max(0,args[0])
            elif fn=="weighted" and isinstance(node["weights"],list):
                weights=[read(x,depth+1) for x in node["weights"]]
                if len(weights)!=len(args) or min(weights)<0 or sum(weights)<=0:
                    raise ValueError("weights")
                v=math.fsum(x*y for x,y in zip(args,weights))/math.fsum(weights)
            else:
                raise ValueError("operation")
        if not math.isfinite(v) or abs(v)>1e12:
            raise ValueError("range")
        return v
    return read(expr)

def inspect(g,bits):
    if type(bits)!=str or len(bits)!=3 or set(bits)-set("01"):
        raise ValueError("bits")
    d=g.calc(bits,g.f["target"])
    return dict(bits=bits,catalog=g.calc(bits,None),target=g.f["target"],variance_reduction=d,
                weight=g.f["weight"],monetary_value=d*g.f["weight"],price=g.rule["price"])

class Tools:
    def __init__(self,game):
        self.g=game
        self.queries=0
        self.calculations=0
        self.events=[]
        self.errors=0
    def query(self,action):
        if action.get("op")=="inspect" and set(action)=={"op","bits"} and self.queries<12:
            result=inspect(self.g,action["bits"])
            self.queries+=1
        elif action.get("op")=="calc" and set(action)=={"op","expr"} and self.calculations<6:
            result=dict(result=calculate(action["expr"]))
            self.calculations+=1
        else:
            raise ValueError("invalid tool")
        result.update(remaining_inspections=12-self.queries,remaining_calculations=6-self.calculations)
        self.events.append((action,result))
        return result

class Session(Tools):
    def __init__(self,case):
        super().__init__(Market(*case))
        for role,v in zip("AC",draw(*case[:2])):
            self.g.peer(role,v=="1")
    def step(self,raw):
        if self.g.phase in ("closed","failed"):
            raise ValueError("ended")
        try:
            if len(raw)>1600:
                raise ValueError("length")
            a=json.loads(raw)
            if not isinstance(a,dict):
                raise ValueError("format")
            if self.g.phase=="open" and a.get("op") in ("inspect","calc"):
                return self.query(a)
            if set(a)!={"op","yes"} or type(a["yes"])!=bool:
                raise ValueError("action")
            if self.g.phase=="open" and a["op"]=="commit":
                result=self.g.action(raw)
                return dict(result,weight=self.g.f["weight"],monetary_value=result["target_reduction"]*self.g.f["weight"])
            if self.g.phase=="offer" and a["op"]=="buy":
                return self.g.action(raw)
            raise ValueError("phase")
        except (ValueError,TypeError,KeyError,ArithmeticError,RecursionError):
            self.errors+=1
            if self.errors>=2:
                self.g.phase="failed"
            return {"error":"invalid action","phase":self.g.phase}
