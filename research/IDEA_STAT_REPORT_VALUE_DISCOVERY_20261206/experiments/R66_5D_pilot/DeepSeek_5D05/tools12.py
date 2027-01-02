"""T1.2 uses the unchanged T1.1 production and settlement routines."""
import os, sys, math, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PILOT = Path(os.getenv("R66_PILOT", str(HERE.parent)))
sys.path.insert(0, str(PILOT / "DeepSeek_5D04"))
from tools11 import Session, inspect, dump, PROMPT

PROMPT12 = (HERE / "prompt12.txt").read_text(encoding="utf-8-sig").strip()
STATES = ("00", "01", "10", "11")


def check_record(a):
    if set(a) != {"op", "states", "G"} or not isinstance(a["states"], list):
        raise ValueError("record")
    seen = set()
    probabilities = []
    for row in a["states"]:
        if not isinstance(row, list) or len(row) != 7 or row[0] not in STATES or row[0] in seen:
            raise ValueError("state")
        seen.add(row[0])
        for x in [*row[1:], a["G"]]:
            if type(x) not in (int, float) or not math.isfinite(x) or abs(x) > 1e12:
                raise ValueError("number")
        if not 0 <= row[1] <= 1 or min(row[2:6]) < 0:
            raise ValueError("range")
        probabilities.append(row[1])
    if len(seen) != 4 or abs(math.fsum(probabilities)-1) > 1e-6:
        raise ValueError("probabilities")


class Session12(Session):
    def __init__(self, case):
        super().__init__(case)
        self.record = None

    def pair(self, a):
        if set(a) != {"op", "X", "Y"} or self.queries >= 6:
            raise ValueError("pair")
        if any(type(a[k]) is not int or a[k] not in (0, 1) for k in ("X", "Y")):
            raise ValueError("identity")
        x, y = str(a["X"]), str(a["Y"])
        out = {"state": x+y, "X": a["X"], "Y": a["Y"], "price": self.g.rule["price"],
               "weight": self.g.f["weight"], "target": self.g.f["target"]}
        for bit, branch in (("0", "B_exit"), ("1", "B_join")):
            info = inspect(self.g, x+bit+y)
            out[branch] = {k: info[k] for k in ("catalog", "variance_reduction", "monetary_value")}
        self.queries += 1
        out.update(remaining_pairs=6-self.queries, remaining_calculations=6-self.calculations)
        self.events.append((a, out))
        return out

    def step(self, raw):
        if self.g.phase != "open":
            return super().step(raw)
        try:
            if len(raw) > 1600:
                raise ValueError("length")
            a = json.loads(raw)
            op = a["op"]
            if self.record is not None:
                if op != "commit":
                    raise ValueError("sealed")
                return super().step(raw)
            if op == "inspect_pair":
                return self.pair(a)
            if op == "calc":
                result = super().step(raw)
                if "remaining_inspections" in result:
                    result.pop("remaining_inspections")
                    result["remaining_pairs"] = 6-self.queries
                return result
            if op == "evaluate":
                check_record(a)
                self.record = a
                return {"status": "recorded"}
            raise ValueError("protocol")
        except (ValueError, TypeError, KeyError, ArithmeticError, RecursionError):
            self.errors += 1
            if self.errors >= 2:
                self.g.phase = "failed"
            return {"error": "invalid action", "phase": self.g.phase}
