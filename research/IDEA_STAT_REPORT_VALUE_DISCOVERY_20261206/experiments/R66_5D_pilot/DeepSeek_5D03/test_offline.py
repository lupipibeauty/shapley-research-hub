import unittest
from design import Treatment, manifest, instructions, assess, dump, ARMS, PROMPT, STATES
from strategic import StrategicMarket, TYPES, ROLES
from itertools import permutations, product

class Offline(unittest.TestCase):
    def test_schedule(self):
        rows=manifest()
        self.assertEqual(len(rows),192)
        self.assertEqual(len({tuple(r.values()) for r in rows}),192)
        self.assertEqual(instructions("original"),PROMPT)
        self.assertTrue(all(r["case"] in range(1,7) for r in rows))
        for row in rows:
            t=Treatment((row["case"],row["swap"],row["mirror"]),row["arm"])
            self.assertNotIn("sandbox_only_peer_counts",dump(t.game.public))
            self.assertEqual(t.step(dump(dict(op="catalog",bits="000")))["remaining"],11)
            if t.arm=="staged":
                for msg in [dict(op="prob",values=[.25]*4),
                            dict(op="surplus",out=[0]*4,expected_out=0,expected_in=0,**{"in":[0]*4}),
                            dict(op="gain",value=-.15)]:
                    self.assertEqual(t.step(dump(msg)),{"status":"recorded"})
            for op in ("commit","buy"):
                action=dict(op=op,yes=False)
                if t.arm=="reason":
                    action["reason"]="离线测试"
                t.step(dump(action))
            self.assertEqual(assess(t)["status"],"complete")
    def test_reject_invalid(self):
        t=Treatment((6,0,0),"staged")
        self.assertIn("error",t.step('{"op":"commit","yes":true}'))
        self.assertIn("error",t.step('{"op":"prob","values":[1,1,1,1]}'))
        self.assertEqual(t.game.phase,"failed")
        self.assertNotIn("B",t.game.votes)
    def test_sealing(self):
        types=dict(zip(ROLES,TYPES[:3]))
        for case in range(1,7):
            for votes in product((False,True),repeat=3):
                ref=None
                for order in permutations(ROLES):
                    env=StrategicMarket(case,types)
                    for firm in ROLES:
                        self.assertNotIn("independent_probabilities",env.views[firm].public)
                        self.assertEqual(env.forecast(firm,[.25]*4),{"status":"sealed"})
                    for firm in order:
                        self.assertEqual(env.commit(firm,votes[ROLES.index(firm)]),{"status":"sealed"})
                        if len(env.votes)<3:
                            with self.assertRaises(ValueError):
                                env.offer(firm)
                    self.assertEqual(len({tuple(env.offer(f)["catalog"]) for f in ROLES}),1)
                    for f in ROLES:
                        env.buy(f,True)
                    result=env.score()
                    if ref is None:
                        ref=result
                    self.assertEqual(ref,result)
    def test_private_types(self):
        a=StrategicMarket(6,dict.fromkeys(ROLES,TYPES[0]))
        b=StrategicMarket(6,dict(A=TYPES[3],B=TYPES[0],C=TYPES[2]))
        self.assertEqual(a.views["B"].public,b.views["B"].public)
        for s in STATES:
            for k in "01":
                raw=dump(dict(op="variance",bits=s[0]+k+s[1],zone=76))
                self.assertEqual(a.inspect("B",raw),b.inspect("B",raw))
        with self.assertRaises(ValueError):
            a.inspect("B",'{"op":"commit","yes":true}')
        with self.assertRaises(ValueError):
            a.buy("B",True)
        with self.assertRaises(ValueError):
            a.forecast("B",[1,0,1,0])

if __name__=="__main__":
    unittest.main()
