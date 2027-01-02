import itertools, unittest
import uuid
from run6 import *

def forecast():
    return dump(dict(op="forecast",values=[.25]*4,basis="离线封存测试"))

def evaluate():
    return dump(dict(op="evaluate",states=[[s,.25,0,0,0,0,0] for s in STATES],G=123))

class TestMarket(unittest.TestCase):
    def test_all_profiles(self):
        verify_design()
        for key in ORDER:
            game=Round(key)
            for f,a in game.agents.items():
                visible=json.loads(a.messages[1]["content"])
                self.assertEqual(visible["B"],game.market.views[f].f)
                self.assertEqual(visible["role_map"]["B"],f)
                self.assertNotIn("independent_probabilities",visible)
                self.assertNotIn("sandbox_only_peer_counts",dump(visible))
                for s in STATES:
                    out=a.step(dump(dict(op="inspect_pair",X=int(s[0]),Y=int(s[1]))))
                    self.assertEqual(out["state"],s)
                self.assertFalse(game.market.votes)
                a.step(forecast())
                a.step(evaluate())
                self.assertEqual(a.record["G"],123)
            for f in ROLES:
                game.agents[f].step(dump(dict(op="commit",yes=f=="B")))
            game.publish()
            for a in game.agents.values():
                a.step(dump(dict(op="buy",yes=False)))
            game.settled()

    def test_order_and_secrecy(self):
        for i in range(1,7):
            for bits in range(8):
                outcomes=[]
                for order in itertools.permutations(ROLES):
                    game=Round((i,1))
                    initial={f:dump(a.messages) for f,a in game.agents.items()}
                    for n,f in enumerate(order):
                        a=game.agents[f]
                        self.assertEqual(initial[f],dump(a.messages))
                        a.step(forecast())
                        a.step(evaluate())
                        a.step(dump(dict(op="commit",yes=bool(bits&(1<<ROLES.index(f))))))
                        if n<2:
                            self.assertFalse(game.market.offers)
                            self.assertRaises(ValueError,game.publish)
                    game.publish()
                    for a in game.agents.values():
                        a.step(dump(dict(op="buy",yes=True)))
                    outcomes.append(game.settled())
                self.assertTrue(all(x==outcomes[0] for x in outcomes))

    def test_protocol(self):
        a=Round((6,1)).agents["A"]
        self.assertIn("error",a.step(evaluate()))
        a.step(forecast())
        self.assertIn("error",a.step(forecast()))
        self.assertEqual(a.phase,"failed")
        self.assertFalse(a.market.votes)
        self.assertFalse(a.market.offers)

    def test_transport(self):
        root=HERE/uuid.uuid4().hex
        root.mkdir()
        self.addCleanup(root.rmdir)
        folder=root/"6_1"
        self.addCleanup(folder.rmdir)
        for name in ["A","B","C","outcome"]:
            self.addCleanup((folder/f"{name}.json").unlink,missing_ok=True)
        def send(req):
            msg=req["messages"]
            view=json.loads(msg[1]["content"])
            f=view["role_map"]["B"]
            self.assertEqual(req["max_tokens"],6144)
            self.assertEqual(req["thinking"],{"type":"enabled"})
            self.assertEqual(req["reasoning_effort"],"low")
            self.assertNotIn("temperature",req)
            self.assertNotIn("sandbox_only_peer_counts",dump(req))
            self.assertNotIn("independent_probabilities",dump(req))
            n=sum(m["role"]=="assistant" for m in msg)
            actions=[dump(dict(op="inspect_pair",X=1,Y=0)),forecast(),evaluate(),
                     dump(dict(op="commit",yes=f=="B")),dump(dict(op="buy",yes=True))]
            if n==4:
                self.assertIn("monetary_value",json.loads(msg[-1]["content"]))
            return dict(model=adapter.MODEL,usage=dict(prompt_tokens=100,prompt_cache_hit_tokens=0,
                prompt_cache_miss_tokens=100,completion_tokens=100,completion_tokens_details={"reasoning_tokens":10}),
                choices=[dict(finish_reason="stop",message=dict(content=actions[n]))])
        b=Budget()
        self.assertTrue(run_market((6,1),root,b,send))
        self.assertEqual(b.total,D("0.0075"))
        self.assertFalse(Budget(LIMIT-RESERVE/2).hold())
        self.assertRaises(FileExistsError,run_market,(6,1),root,b,send)

if __name__=="__main__":
    unittest.main()
