import json,math,unittest
from pathlib import Path
from generate_dataset import build
from evaluator import score,evaluate,demo

class BenchmarkTests(unittest.TestCase):
    def setUp(self): self.cases=build(); self.c=self.cases[0]; self.good=dict(value=self.c['expected'],unit=self.c['unit'])
    def test_size(self): self.assertEqual(len(self.cases),120)
    def test_unique(self): self.assertEqual(len({c['id'] for c in self.cases}),120)
    def test_categories(self): self.assertEqual(len({c['category'] for c in self.cases}),6)
    def test_reproducibility(self): self.assertEqual(self.cases,json.loads((Path(__file__).parents[1]/'data/benchmark.json').read_text()))
    def test_ideal_gas(self): self.assertAlmostEqual(self.c['expected'],232.804953304)
    def test_gibbs(self): self.assertAlmostEqual(self.cases[1]['expected'],-11)
    def test_decay(self): self.assertAlmostEqual(self.cases[2]['expected'],.5*math.exp(-.2))
    def test_half_life(self): self.assertAlmostEqual(self.cases[3]['expected'],69.31471805599453)
    def test_ph(self): self.assertEqual(self.cases[4]['expected'],3)
    def test_buffer(self): self.assertAlmostEqual(self.cases[5]['expected'],4.66308998699)
    def test_beer(self): self.assertAlmostEqual(self.cases[6]['expected'],.1)
    def test_photon(self): self.assertAlmostEqual(self.cases[7]['expected'],3.09960496)
    def test_nernst(self): self.assertAlmostEqual(self.cases[8]['expected'],1.129579674,places=7)
    def test_faraday(self): self.assertAlmostEqual(self.cases[9]['expected'],.00031092809)
    def test_concentration(self): self.assertAlmostEqual(self.cases[10]['expected'],.1711156742)
    def test_limiting(self): self.assertEqual(self.cases[11]['expected'],2)
    def test_good(self): self.assertEqual(score(self.c,self.good),'pass')
    def test_rounding(self): self.assertEqual(score(self.c,{**self.good,'value':round(self.good['value'],1)}),'pass')
    def test_wrong_value(self): self.assertEqual(score(self.c,{**self.good,'value':0}),'wrong_value')
    def test_wrong_unit(self): self.assertEqual(score(self.c,{**self.good,'unit':'Pa'}),'wrong_unit')
    def test_bool(self): self.assertEqual(score(self.c,{**self.good,'value':True}),'invalid_number')
    def test_nonfinite(self): self.assertEqual(score(self.c,{**self.good,'value':float('nan')}),'invalid_number')
    def test_missing(self): self.assertEqual(score(self.c,None),'missing_response')
    def test_unknown(self):
        with self.assertRaises(ValueError): evaluate(self.cases,{'unknown':self.good})
    def test_demo(self): self.assertEqual(evaluate(self.cases,demo(self.cases))['overall']['passed'],116)
    def test_no_answer_leak(self):
        prompts=json.loads((Path(__file__).parents[1]/'data/prompts.json').read_text()); self.assertTrue(all(set(p)=={'id','category','prompt','unit'} for p in prompts))
if __name__=='__main__': unittest.main()
