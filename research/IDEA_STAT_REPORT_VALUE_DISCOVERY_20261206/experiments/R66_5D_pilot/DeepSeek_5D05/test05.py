import unittest, uuid
from unittest.mock import patch
import runner
from runner import *


class Checks(unittest.TestCase):
    def test_pairs(self):
        adapter.check_files()
        for i in (1,3,6):
            for s in (0,1):
                t=Session12((i,s,0))
                for st in STATES:
                    action=dump(dict(op="inspect_pair",X=int(st[0]),Y=int(st[1])))
                    out=t.step(action)
                    self.assertEqual(out["state"],st)
                    self.assertEqual(set(out),set("state X Y weight price target B_exit B_join remaining_pairs remaining_calculations".split()))
                    for b,side in (("0","B_exit"),("1","B_join")):
                        old=inspect(t.g,st[0]+b+st[1])
                        self.assertEqual(out[side],{k:old[k] for k in ("catalog","variance_reduction","monetary_value")})
                        for k in ("weight","price","target"):
                            self.assertEqual(out[k],old[k])
                    alt=Session12((i,s,0))
                    alt.g.votes={"A":True,"C":True}
                    self.assertEqual(alt.step(action),dict(out,remaining_pairs=5))
                self.assertEqual(t.queries,4)
                self.assertEqual(t.g.phase,"open")

    def test_format(self):
        for a in [dict(op="inspect",bits="111"),dict(op="inspect_pair",X=True,Y=0),
                  dict(op="inspect_pair",X=1,Y=0,all=True),dict(op="commit",yes=False),
                  dict(op="calc",expr={"fn":"div","args":[1,0]})]:
            self.assertIn("error",Session12((3,0,0)).step(dump(a)))
        for x in (False,-1,0.1,float("nan"),1.1):
            rec=dict(op="evaluate",states=[[s,.25,9,8,7,6,5] for s in STATES],G=50)
            rec["states"][0][1]=x
            self.assertIn("error",Session12((3,0,0)).step(dump(rec)))
        rec=dict(op="evaluate",states=[[s,.25,9,8,7,6,5] for s in STATES],G=50)
        t=Session12((3,0,0))
        self.assertEqual(t.step(dump(rec)),{"status":"recorded"})
        self.assertEqual(t.record,rec)
        self.assertIn("error",t.step(dump(rec)))
        self.assertIn("price",t.step(dump(dict(op="commit",yes=True))))
        self.assertEqual(t.step(dump(dict(op="buy",yes=False))),{"status":"closed"})
        self.assertEqual(adapter.score.score(t.g.log())["commit"],1)
        rec["states"][1][0]="00"
        self.assertIn("error",Session12((3,0,0)).step(dump(rec)))

    def test_limits(self):
        t=Session12((6,0,0))
        for a in (dict(op="inspect_pair",X=0,Y=0),dict(op="calc",expr=dict(fn="positive",args=[-1]))):
            for n in range(6):
                self.assertNotIn("error",t.step(dump(a)))
            self.assertIn("error",t.step(dump(a)))
        self.assertEqual(t.g.phase,"failed")

    def test_budget_and_failure(self):
        self.assertEqual(len(set(PLAN)),16)
        tmp=HERE/uuid.uuid4().hex
        tmp.mkdir()
        self.addCleanup(tmp.rmdir)
        for name in ("B_3_0.json","B_6_1.json"):
            self.addCleanup((tmp/name).unlink,missing_ok=True)
        with patch.object(runner,"ROOT",tmp):
            attempts=[]
            def send(req):
                attempts.append(req)
                raise TimeoutError
            self.assertEqual(session(*FIRST[0],D(0),send),reserve("B"))
            self.assertEqual(len(attempts),1)
            with self.assertRaises(SystemExit):
                session(*FIRST[1],LIMIT,send)
            self.assertEqual(len(attempts),1)
            with self.assertRaises(FileExistsError):
                session(*FIRST[0],D(0),send)
            self.assertEqual(len(attempts),1)
            self.assertEqual(json.loads((Path(tmp)/"B_3_0.json").read_text())["status"],"TimeoutError")


if __name__=="__main__":
    unittest.main()
