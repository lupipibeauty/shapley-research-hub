import unittest
from baseline import trade
from joint import DATA,market,equilibria
class Markets(unittest.TestCase):
    def test_payment(self):
        for seed in range(10):
            t=trade(seed=seed)
            self.assertEqual((t['bought'],t['balance']),(['B'],1))
            self.assertEqual(set(t['rejected']),set('ACD'))
            self.assertNotIn('rent',t['answer'])
    def test_distinct_documents(self):
        self.assertEqual({trade(seed=i,same_document=False)["balance"] for i in range(10)},{0,1})
    def test_no_funds(self):
        self.assertEqual(trade(budget=4)['bought'],[])
    def test_access(self):
        s=trade('metadata')
        self.assertNotIn('85',str(s['views']))
        self.assertNotIn('85',s['answer'])
        self.assertIn('85',trade('inspect')['answer'])
    def test_abstain(self):
        self.assertEqual(trade('inspect',selector=lambda *args:None)['balance'],10)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            trade('metadata',selector=lambda *args:'unknown')
    def test_authorizations(self):
        self.assertEqual(len(DATA),64)
        for i,(_,_,_,table) in enumerate(DATA):
            self.assertEqual(len(table),8)
            for mode in ['M0','M1','M2']:
                r=market(i,mode)
                self.assertEqual(r['coverage'],len(table[r['authorized']]))
                self.assertIn('A',r['buyers'])
                self.assertNotIn('D',r['buyers'])
                self.assertEqual(r['authorized'],'ACD' if mode=='M2' else 'CD')
                self.assertEqual(market(i,mode,True)['authorized'],'ACD')
            self.assertEqual(equilibria(table),['ACD'])
if __name__=='__main__': unittest.main()
