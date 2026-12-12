"""Synthetic unit fixtures test contract behavior only, never actual UI quality."""
import base64, copy, hashlib, json, tempfile, unittest
from pathlib import Path
from workflow import make_plan, check_plan, check_brief, critique, validate_all, draft_report, brief_template, POLICY, VISUAL_DECISIONS
from routing import digest
from discovery import scan

# Small valid PNG for format/contract tests only; not a screenshot of a product.
PNG=base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+j0l8AAAAASUVORK5CYII=')
class ExcellenceTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.project=self.root/'project';self.project.mkdir();self.ev=self.root/'evidence';self.ev.mkdir()
        (self.project/'package.json').write_text('{"dependencies":{"react":"^19"}}')
        self.plan=self.make();self.snapshot=scan(self.project)['snapshot']
    def tearDown(self):self.tmp.cleanup()
    def make(self,mode='audit',platform='web',risk='M',tags=None,scope='auto'):
        return make_plan(self.project,mode,platform,risk,'existing',['visual'] if tags is None else tags,scope)
    def artifact(self,name,kind,ctx=None):
        f=self.ev/name;f.write_bytes(PNG if kind=='render' else b'synthetic unit fixture, not real proof')
        e={'path':name,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'method':'synthetic-test-fixture','kind':kind}
        if ctx:e['context']=ctx
        return e
    def web(self,w):return {'platform':'web','width_css_px':w,'height_css_px':844,'screen':'invoice-list','state':'ready','environment':'synthetic unit fixture'}
    def native(self):return {'platform':'native','target':'ios','device_kind':'simulator','os_version':'synthetic','screen':'invoice-list','state':'ready','environment':'synthetic unit fixture'}
    def brief(self,p):
        return {'plan_id':p['id'],'audience':'operators','product':'invoicing','brand_context':'existing','primary_task':'find overdue invoice','success_measure':'complete task','selected_reason':'compare numbers','tradeoffs':'less imagery',
        'constraints':['keep actions'],'non_goals':['rebrand'],'basis':[{'type':'hypothesis','statement':'comparison useful','source':'fixture'}],
        'alternatives':[{'id':'A','structure':'table','benefit':'compare','risk':'width','same_content':'invoices'},{'id':'B','structure':'list detail','benefit':'detail','risk':'more clicks','same_content':'invoices'}],
        'selected':'A','decisions':{k:{'choice':'fixture','why':'test','verify':'test'} for k in VISUAL_DECISIONS}}
    def review(self,p=None):
        p=p or self.plan;d=p['design'];platform=p['platform'];ctx=self.native() if platform=='native' else self.web(390)
        ev={'doc':self.artifact('doc.txt','document'),'interaction':self.artifact('trace.txt','interaction',ctx),'measurement':self.artifact('measure.txt','measurement',ctx)}
        images=[]
        if platform in {'web','both'}:
            ev['small']=self.artifact('small.png','render',self.web(390));ev['wide']=self.artifact('wide.png','render',self.web(1440));images.extend(['small','wide'])
        if platform in {'native','both'}:ev['native']=self.artifact('native.png','render',self.native());images.append('native')
        choices={'document':['doc'],'render':images,'interaction':['interaction'],'measurement':['measurement']}
        return {'plan_id':p['id'],'snapshot':self.snapshot,'phase':d['phase'],'builder':'A','reviewer':'B','review_mode':'independent','independence_basis':'synthetic fixture only', 'evidence':ev,'findings':[],
        'criteria':{k:{'status':'PASS','observation':'synthetic fixture','evidence':choices[POLICY['criteria'][k]['kind']] if d['phase']=='rendered' else ['doc'],'findings':[]} for k in d['criteria']},
        'signals':{k:{'status':'absent','location':'invoice list','observation':'synthetic fixture','rationale':'test only','evidence':['doc'],'findings':[]} for k in d['signals']}}
    def finding(self,severity='major',status='open'):
        return {'id':'F1','severity':severity,'status':status,'location':'invoice list','observation':'missing action','impact':'cannot act','recommendation':'restore','verification':'retest','evidence':['doc']}
    def check(self,r,p=None):return critique(p or self.plan,r,self.ev,self.snapshot)['verdict']
    def test_auto_flow(self):self.assertEqual(self.plan['design']['scope'],'flow')
    def test_local_scope(self):self.assertEqual(self.make(risk='S')['design']['scope'],'local')
    def test_nonvisual_minimal(self):self.assertEqual(self.make(tags=[],risk='S')['design']['criteria'],[])
    def test_explicit_system_requires_system_gates(self):self.assertIn('token-integrity',self.make(scope='system')['gates'])
    def test_scope_no_downgrade(self):
        with self.assertRaises(ValueError):self.make(scope='none')
    def test_policy_tamper(self):
        p=copy.deepcopy(self.plan);p['design']['criteria']=[];p['id']=digest({k:v for k,v in p.items() if k!='id'})
        with self.assertRaises(ValueError):check_plan(self.project,p)
    def test_structural_pass(self):self.assertEqual(self.check(self.review()),'STRUCTURAL_PASS')
    def test_missing_review(self):self.assertEqual(self.check(None),'UNVERIFIED')
    def test_missing_criterion(self):
        r=self.review();r['criteria'].pop('composition');self.assertEqual(self.check(r),'INVALID')
    def test_unverified_criterion(self):
        r=self.review();r['criteria']['composition'].update(status='UNVERIFIED',evidence=[]);self.assertEqual(self.check(r),'UNVERIFIED')
    def test_no_render_for_pass(self):
        r=self.review();r['criteria']['composition']['evidence']=['doc'];self.assertEqual(self.check(r),'INVALID')
    def test_no_interaction_for_pass(self):
        r=self.review();r['criteria']['interaction-states']['evidence']=['small'];self.assertEqual(self.check(r),'INVALID')
    def test_fake_image_header(self):
        r=self.review();f=self.ev/'small.png';f.write_text('not a picture');r['evidence']['small']['sha256']=hashlib.sha256(f.read_bytes()).hexdigest()
        with self.assertRaises(ValueError):self.check(r)
    def test_tampered_artifact(self):
        r=self.review();(self.ev/'doc.txt').write_text('tamper')
        with self.assertRaises(ValueError):self.check(r)
    def test_symlink(self):
        r=self.review();(self.ev/'link.txt').symlink_to(self.ev/'doc.txt');r['evidence']['doc']['path']='link.txt'
        with self.assertRaises(ValueError):self.check(r)
    def test_absolute_path(self):
        r=self.review();r['evidence']['doc']['path']=str(self.ev/'doc.txt')
        with self.assertRaises(ValueError):self.check(r)
    def test_missing_wide(self):
        r=self.review();
        for c in r['criteria'].values():c['evidence']=[x for x in c['evidence'] if x!='wide']
        self.assertEqual(self.check(r),'UNVERIFIED')
    def test_different_screen_not_responsive_pair(self):
        r=self.review();r['evidence']['wide']['context']['screen']='unrelated';self.assertEqual(self.check(r),'UNVERIFIED')
    def test_both_missing_native(self):
        p=self.make(platform='both');r=self.review(p)
        for c in r['criteria'].values():c['evidence']=[x for x in c['evidence'] if x!='native']
        self.assertEqual(self.check(r,p),'UNVERIFIED')
    def test_native_pass(self):
        p=self.make(platform='native');self.assertEqual(self.check(self.review(p),p),'STRUCTURAL_PASS')
    def test_justified_cards(self):
        r=self.review();r['signals']['cardification'].update(status='justified',rationale='independent product comparison');self.assertEqual(self.check(r),'STRUCTURAL_PASS')
    def test_unjustified_requires_finding(self):
        r=self.review();r['signals']['cardification']['status']='unjustified';self.assertEqual(self.check(r),'INVALID')
    def test_major_open(self):
        r=self.review();r['findings']=[self.finding()];self.assertEqual(self.check(r),'FAIL')
    def test_blocker_open(self):
        r=self.review();r['findings']=[self.finding('blocker')];self.assertEqual(self.check(r),'FAIL')
    def test_major_cannot_waive(self):
        r=self.review();r['findings']=[dict(self.finding('major','accepted'),acceptance_reason='style',approver='X')];self.assertEqual(self.check(r),'INVALID')
    def test_minor_acceptance(self):
        r=self.review();r['findings']=[dict(self.finding('minor','accepted'),acceptance_reason='documented tradeoff',approver='owner')];self.assertEqual(self.check(r),'STRUCTURAL_PASS')
    def test_minor_open(self):
        r=self.review();r['findings']=[self.finding('minor')];self.assertEqual(self.check(r),'UNVERIFIED')
    def test_resolved_requires_proof(self):
        r=self.review();r['findings']=[dict(self.finding('major','resolved'),resolution='fixed')];self.assertEqual(self.check(r),'INVALID')
    def test_failed_criterion_requires_finding(self):
        r=self.review();r['criteria']['composition']['status']='FAIL';self.assertEqual(self.check(r),'INVALID')
    def test_same_reviewer(self):
        r=self.review();r['reviewer']=' a ';self.assertEqual(self.check(r),'INVALID')
    def test_independent_required(self):
        p=self.make(risk='L');r=self.review(p);r['review_mode']='self';r['reviewer']='A';self.assertEqual(self.check(r,p),'UNVERIFIED')
    def test_stale_review(self):
        r=self.review();r['snapshot']='wrong';self.assertEqual(self.check(r),'INVALID')
    def test_concept(self):
        p=self.make(mode='design');self.assertEqual(self.check(self.review(p),p),'STRUCTURAL_PASS');self.assertEqual(p['design']['phase'],'concept')
    def test_brief_missing(self):
        p=self.make(mode='implement');self.assertEqual(check_brief(p,None)['verdict'],'UNVERIFIED')
    def test_brief_two_distinct(self):
        p=self.make(mode='implement');b=self.brief(p);self.assertEqual(check_brief(p,b)['verdict'],'STRUCTURAL_PASS');b['alternatives'][1]['structure']='table';self.assertEqual(check_brief(p,b)['verdict'],'INVALID')
    def test_draft_is_unverified(self):
        r=draft_report(self.project,self.plan,'A');self.assertEqual(validate_all(self.project,self.plan,r,self.ev)['verdict'],'UNVERIFIED')
    def test_brief_template_is_incomplete(self):
        p=self.make(mode='design');self.assertEqual(check_brief(p,brief_template(p))['verdict'],'INVALID')
    def test_combined_pass(self):
        r=draft_report(self.project,self.plan,'A');r['design_review']=self.review();e=r['design_review']['evidence']['doc']
        for g in r['gates']:
            g.update(status='PASS',evidence=[e])
            for decision in g.get('decisions', {}).values():
                decision.update(status='PASS',reason='synthetic fixture',paths=[e['path']])
        self.assertEqual(validate_all(self.project,self.plan,r,self.ev)['verdict'],'STRUCTURAL_PASS')
    def test_combined_gate_fail(self):
        r=draft_report(self.project,self.plan,'A');r['gates'][0]['status']='FAIL';self.assertEqual(validate_all(self.project,self.plan,r,self.ev)['verdict'],'FAIL')
    def test_readonly_changes(self):
        (self.project/'New.tsx').write_text('x')
        with self.assertRaises(ValueError):check_plan(self.project,self.plan)
    def test_implementation_changes_allowed_for_plan(self):
        p=self.make(mode='implement');(self.project/'New.tsx').write_text('x');self.assertNotEqual(check_plan(self.project,p),p['snapshot'])
if __name__=='__main__':unittest.main()
