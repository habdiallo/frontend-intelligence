import unittest,tempfile,json,hashlib
from pathlib import Path
from v4 import scan,coverage,plan,validate
class V4Tests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.project=self.root/'project';self.project.mkdir();self.ev=self.root/'evidence';self.ev.mkdir();(self.project/'package.json').write_text('{"dependencies":{"react":"^19"}}');self.p=plan(self.project,'audit','web','M','existing',['visual']);f=self.ev/'test.log';f.write_text('fixture evidence');self.e={'path':f.name,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'method':'test fixture'}
 def tearDown(self):self.tmp.cleanup()
 def report(self):return {'plan_id':self.p['id'],'snapshot':scan(self.project)['snapshot'],'builder':'A','gates':[{'id':g,'status':'PASS','evidence':[self.e]} for g in self.p['gates']]}
 def check(self,r):return validate(self.project,self.p,r,self.ev)['verdict']
 def test_scan(self):self.assertEqual(scan(self.project)['framework_candidates'],['react'])
 def test_skip(self):
  (self.project/'node_modules').mkdir();(self.project/'node_modules'/'X.tsx').write_text('x');self.assertEqual(scan(self.project)['file_count'],1)
 def test_symlink(self):
  (self.project/'X.tsx').symlink_to(self.ev/'test.log');self.assertEqual(scan(self.project)['file_count'],1)
 def test_pass_is_structural(self):self.assertEqual(self.check(self.report()),'STRUCTURAL_PASS')
 def test_missing(self):
  r=self.report();r['gates'].pop();self.assertEqual(self.check(r),'INVALID')
 def test_duplicate(self):
  r=self.report();r['gates'].append(r['gates'][0]);self.assertEqual(self.check(r),'INVALID')
 def test_stale(self):
  r=self.report();(self.project/'new.css').write_text('x');self.assertEqual(self.check(r),'INVALID')
 def test_readonly(self):
  (self.project/'new.css').write_text('x');self.assertEqual(self.check(self.report()),'INVALID')
 def test_tamper(self):
  (self.ev/'test.log').write_text('changed');self.assertEqual(self.check(self.report()),'INVALID')
 def test_escape(self):
  self.e['path']='../project/package.json';self.assertEqual(self.check(self.report()),'INVALID')
 def test_fail(self):
  r=self.report();r['gates'][0]['status']='FAIL';self.assertEqual(self.check(r),'FAIL')
 def test_unverified(self):
  r=self.report();r['gates'][0]['status']='UNVERIFIED';self.assertEqual(self.check(r),'UNVERIFIED')
 def test_no_na(self):
  r=self.report();r['gates'][0]['status']='N/A';self.assertEqual(self.check(r),'INVALID')
 def test_coverage(self):self.assertEqual(coverage({'entries':{'x':{'type':'story','title':'Button','name':'Default'}}},{'required':{'Button':['Default','Disabled']}})['missing'],{'Button':['Disabled']})
 def test_empty_contract(self):
  with self.assertRaises(ValueError):coverage({'entries':{}},{'required':{}})
 def test_audit_docs_not_story(self):self.assertEqual(coverage({'entries':{'x':{'type':'docs','title':'Button','name':'Default'}}},{'required':{'Button':['Default']}})['verdict'],'FAIL')
