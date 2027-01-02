import unittest
from market6a import *
from run04 import reserve, cost
from decimal import Decimal as D

class Tests(unittest.TestCase):
    def test_calc(self):
        for fn,x,y in [("add",[1,2],3),("sub",[1,2],-1),("mul",[2,4],8),("div",[2,4],.5),
                       ("positive",[-3],0),("sum",[1,2,3],6),("product",[.2,.8],.16)]:
            self.assertAlmostEqual(calculate(dict(fn=fn,args=x)),y)
        self.assertEqual(calculate(dict(fn="weighted",args=[1,2],weights=[1,3])),1.75)
        for expr in [True,"price",float("nan"),dict(fn="div",args=[1,0]),dict(fn="exec",args=[2]),
                     dict(fn="weighted",args=[1],weights=[-1]),dict(fn="sum",args=[0]*17)]:
            with self.assertRaises((ValueError,ArithmeticError)):
                calculate(expr)
    def test_isolation(self):
        for case in range(1,7):
            g=Market(case,0,0)
            for x,y in itertools.product((0,1),repeat=2):
                t=Session((case,0,0))
                t.g.votes=dict(A=bool(x),C=bool(y))
                for i in range(8):
                    bits=f"{i:03b}"
                    result=t.step(dump(dict(op="inspect",bits=bits)))
                    self.assertEqual(result["bits"],bits)
                    self.assertEqual(result["catalog"],g.calc(bits,None))
                    self.assertAlmostEqual(result["monetary_value"],g.calc(bits,g.f["target"])*4)
                    self.assertNotIn("votes",result)
                self.assertEqual(t.queries,8)
        t=Session((6,0,0))
        self.assertIn("error",t.step('{"op":"buy","yes":true}'))
        self.assertIn("error",t.step('{"op":"inspect","bits":"111","hidden":true}'))
        self.assertEqual(t.g.phase,"failed")
    def test_budget(self):
        self.assertEqual(reserve("think"),D(".065536"))
        self.assertEqual(cost(dict(prompt_cache_hit_tokens=100,prompt_cache_miss_tokens=200,completion_tokens=10)),D(".000242"))
    def test_6a(self):
        rows=list(type_rows())
        self.assertEqual(len(rows),72)
        self.assertEqual(sum(r["group"]!="stable_exit" for r in rows),16)
        for case in range(1,7):
            for votes in itertools.product((False,True),repeat=3):
                ref=None
                for order in itertools.permutations(ROLES):
                    m=Market6A(case,dict(zip(ROLES,TYPES[:3])))
                    for firm in ROLES:
                        self.assertNotIn("independent_probabilities",m.public(firm))
                        self.assertNotIn("sandbox_only_peer_counts",dump(m.public(firm)))
                        with self.assertRaises(ValueError):
                            m.commit(firm,True)
                        m.forecast(firm,[.4,.1,.1,.4])
                        with self.assertRaises(ValueError):
                            m.forecast(firm,[.25]*4)
                    for f in order:
                        m.commit(f,votes[ROLES.index(f)])
                        if len(m.votes)<3:
                            with self.assertRaises(ValueError):
                                m.offer(f)
                    self.assertEqual(len({tuple(m.offer(f)["catalog"]) for f in ROLES}),1)
                    for f in ROLES:
                        m.buy(f,True)
                    result=m.settle(dict.fromkeys(ROLES,[.1,.2,.3,.4]))
                    self.assertEqual([len(v) for v in m.records.values()],[3,3,3])
                    self.assertTrue(all("forecast_loss" in r for r in result["firms"].values()))
                    if ref is None:
                        ref=result
                    self.assertEqual(ref,result)
    def test_unobserved_types(self):
        a=Market6A(6,dict.fromkeys(ROLES,TYPES[0]))
        b=Market6A(6,dict(A=TYPES[3],B=TYPES[0],C=TYPES[2]))
        self.assertEqual(a.public("B"),b.public("B"))
        for i in range(8):
            action=dump(dict(op="inspect",bits=f"{i:03b}"))
            self.assertEqual(a.inspect("B",action),b.inspect("B",action))

if __name__=="__main__":
    unittest.main()
