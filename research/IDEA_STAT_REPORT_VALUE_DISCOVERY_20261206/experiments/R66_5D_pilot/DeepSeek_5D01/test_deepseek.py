import json
import uuid
import unittest
from pathlib import Path
from unittest.mock import patch
import deepseek_one as d

class Smoke(unittest.TestCase):
    def exercise(self,actions,expected):
        tmp=Path("runs")/("test_"+uuid.uuid4().hex)
        tmp.mkdir(parents=True)
        if tmp.exists():
            path=Path(tmp)/"session.json"
            def fake(url,raw):
                assert url.endswith("/chat/completions")
                req=json.loads(raw)
                assert set(req)=={"model","messages","thinking","stream","temperature","max_tokens"}
                assert req["thinking"]=={"type":"disabled"} and req["max_tokens"]==160
                assert "sandbox_only_peer_counts" not in raw
                if not actions:
                    raise TimeoutError("test_only")
                return dict(model=d.MODEL,usage=dict(prompt_tokens=100,completion_tokens=8),
                    choices=[dict(finish_reason="stop",message=dict(content=actions.pop(0)))])
            report=d.run(path,fake,"test_only")
            self.assertEqual(report["status"],expected)
            self.assertNotIn("test_only",path.read_text(encoding="utf8"))
            self.assertEqual(json.loads(path.read_text(encoding="utf8"))["transport"],report["transport"])
            return report
    def test_closed(self):
        result=self.exercise(['{"op":"variance","bits":"110","zone":76}',
                              '{"op":"commit","yes":true}','{"op":"buy","yes":false}'],"closed")
        self.assertEqual(result["score"]["status"],"complete")
    def test_failure(self):
        result=self.exercise([],"request_or_protocol_error")
        self.assertEqual(result["error"],"TimeoutError")
        self.assertEqual(len(result["calls"]),1)
    def test_invalid(self):
        self.exercise(["bad","bad"],"failed")
    def test_frozen(self):
        d.check_files()
        for i,s,m in d.market.schedule():
            a=d.market.Market(i,s,m)
            b=d.market.Market(i,s,1-m)
            for n in range(8):
                bits=f"{n:03b}"
                for z in [None,*a.z]:
                    self.assertEqual(a.calc(bits,z),b.calc(bits[::-1],z))

if __name__=="__main__":
    unittest.main()
