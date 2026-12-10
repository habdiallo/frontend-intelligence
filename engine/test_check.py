import unittest
from check import route,validate
class PolicyTests(unittest.TestCase):
 def report(self,tags): return {'tags':tags,'gates':[{'id':g,'status':'PASS','evidence':['example proof']} for g in route(tags)['required_gates']]}
 def test_minimal(self): self.assertEqual(route([])['required_gates'],['scope','functional'])
 def test_shared(self): self.assertIn('storybook',route(['shared','storybook'])['required_gates'])
 def test_native(self): self.assertNotIn('responsive',route(['native'])['required_gates'])
 def test_critical(self): self.assertIn('independent-review',route(['critical'])['required_gates'])
 def test_unknown(self): self.assertRaises(ValueError,route,['bad'])
 def test_pass(self): self.assertEqual(validate(self.report(['web']))['verdict'],'PASS')
 def test_missing(self): r=self.report(['web']);r['gates'].pop();self.assertEqual(validate(r)['verdict'],'INVALID')
 def test_missing_proof(self): r=self.report([]);r['gates'][0]['evidence']=[];self.assertEqual(validate(r)['verdict'],'INVALID')
 def test_unverified(self): r=self.report([]);r['gates'][0]['status']='UNVERIFIED';self.assertEqual(validate(r)['verdict'],'UNVERIFIED')
 def test_fail(self): r=self.report([]);r['gates'][0]['status']='FAIL';self.assertEqual(validate(r)['verdict'],'FAIL')
 def test_na(self): r=self.report([]);r['gates'][0].update(status='N/A',reason='skip');self.assertEqual(validate(r)['verdict'],'INVALID')
 def test_duplicate(self): r=self.report([]);r['gates'].append(r['gates'][0]);self.assertEqual(validate(r)['verdict'],'INVALID')
if __name__=='__main__':unittest.main()
