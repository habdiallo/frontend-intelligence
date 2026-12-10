import unittest,tempfile,hashlib
from pathlib import Path
from v3 import route,validate,token_check
class V3(unittest.TestCase):
 def plan(self):return route('implement','web','S','existing',[])
 def test_system(self):self.assertIn('token-integrity',route('design','both','L','enterprise',['system'])['gates'])
 def test_both(self):self.assertIn('native-platform',route('design','both','M','mobile',[])['gates'])
 def test_audit(self):self.assertFalse(route('audit','web','S','existing',[])['write_allowed'])
 def test_unknown(self):
  with self.assertRaises(ValueError):route('audit','web','S','existing',['wrong'])
 def test_missing(self):self.assertEqual(validate(self.plan(),{},'.')['verdict'],'INVALID')
 def test_unverified(self):
  p=self.plan();r={'plan_id':p['plan_id'],'gates':[{'id':g,'status':'UNVERIFIED'} for g in p['gates']]};self.assertEqual(validate(p,r,'.')['verdict'],'UNVERIFIED')
 def test_evidence(self):
  p=self.plan()
  with tempfile.TemporaryDirectory() as d:
   f=Path(d)/'test.txt';f.write_text('fixture');e={'path':'test.txt','sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'method':'fixture'};r={'plan_id':p['plan_id'],'gates':[{'id':g,'status':'PASS','evidence':[e]} for g in p['gates']]};self.assertEqual(validate(p,r,d)['verdict'],'PASS');f.write_text('changed');self.assertEqual(validate(p,r,d)['verdict'],'INVALID')
 def test_tamper(self):
  p=self.plan();p['gates']=[];self.assertEqual(validate(p,{'plan_id':p['plan_id'],'gates':[]},'.')['verdict'],'INVALID')
 def test_cycle(self):self.assertEqual(token_check({'a':{'$value':'{b}'},'b':{'$value':'{a}'}})['verdict'],'FAIL')
 def test_missing_alias(self):self.assertEqual(token_check({'a':{'$value':'{b}'}})['verdict'],'FAIL')
 def test_alias(self):self.assertEqual(token_check({'a':{'$value':'red'},'b':{'$value':'{a}'}})['verdict'],'PASS')
 def test_empty(self):self.assertEqual(token_check({})['verdict'],'FAIL')
