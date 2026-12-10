import unittest
from benchmark import compare
class BenchmarkTests(unittest.TestCase):
 def data(self):return {'trials':[{'configuration':c,'task':'button','trial':1,'critical_pass':True,'success':True,'seconds':2,'tokens':100} for c in ('baseline','v4')]}
 def test_valid(self):self.assertEqual(compare(self.data())['configurations']['v4']['success_rate'],1)
 def test_unmatched(self):
  d=self.data();d['trials'][1]['task']='different';self.assertRaises(ValueError,compare,d)
 def test_critical(self):
  d=self.data();d['trials'][1]['critical_pass']=False;self.assertRaises(ValueError,compare,d)
 def test_duplicate(self):
  d=self.data();d['trials'].append(d['trials'][0]);self.assertRaises(ValueError,compare,d)
