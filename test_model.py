import unittest, json
from model import posterior, rank, sensitivity, run, ROOT
class Tests(unittest.TestCase):
    def test_bayes(self): self.assertAlmostEqual(posterior(.5,[{'id':'a','independence_group':'x','likelihood_ratio':3}])[0],.75)
    def test_duplicate(self):
        e={'id':'a','independence_group':'x','likelihood_ratio':3}
        self.assertAlmostEqual(posterior(.5,[e,e])[0],.75)
    def test_invalid_prior(self):
        with self.assertRaises(ValueError): posterior(1,[])
    def test_invalid_ratio(self):
        with self.assertRaises(ValueError): posterior(.5,[{'id':'a','independence_group':'x','likelihood_ratio':0}])
    def test_rank(self): self.assertEqual(rank({'a':{'x':10},'b':{'x':20}},{'x':1})[0]['option'],'b')
    def test_invalid_weights(self):
        with self.assertRaises(ValueError): rank({'a':{'x':10}},{'x':0})
    def test_sensitivity(self):
        r=sensitivity({'a':{'x':10},'b':{'x':20}},{'x':1}); self.assertEqual(r['unique_wins']['b'],3)
    def test_case(self):
        r=run(json.loads((ROOT/'case.json').read_text())); self.assertAlmostEqual(r['posterior_assumption_based'],.5); self.assertEqual(r['sensitivity']['scenarios'],81)
if __name__=='__main__': unittest.main()
