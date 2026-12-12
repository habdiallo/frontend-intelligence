"""Current contracts and CLI. Synthetic evidence tests structure, not product quality."""
import copy, hashlib, json, os, subprocess, sys, tempfile, unittest
from pathlib import Path
from routing import route, digest
from discovery import scan, coverage
from workflow import make_plan, check_plan, draft_report, validate_gates, validate_all
from dtcg import token_check
from fi import assess, linked_visual_plan
from tokens import compile_contract
from visual import strict_json, validate_spec

ROOT=Path(__file__).resolve().parents[1]
class CurrentTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        self.project=self.root/'project';self.project.mkdir()
        self.evidence=self.root/'evidence';self.evidence.mkdir()
        (self.project/'package.json').write_text('{"dependencies":{"react":"^19"}}')
        f=self.evidence/'log.txt';f.write_text('synthetic fixture only')
        self.ev={'path':'log.txt','sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'method':'synthetic fixture'}
    def tearDown(self):self.tmp.cleanup()
    def plan(self,mode='audit',platform='web',risk='S',tags=None,scope='auto'):
        return make_plan(self.project,mode,platform,risk,'existing',tags or [],scope)
    def report(self,p):
        r=draft_report(self.project,p,'builder')
        for g in r['gates']:
            g.update(status='PASS',evidence=[self.ev],reviewer='reviewer')
            for decision in g.get('decisions', {}).values():
                decision.update(status='PASS',reason='synthetic fixture',paths=[self.ev['path']])
        return r
    def verdict(self,p,r):return validate_gates(self.project,p,r,self.evidence)['verdict']
    def test_flat_plan(self):
        p=self.plan();self.assertEqual(p['schema'],'fi.plan');self.assertIn('gates',p);self.assertNotIn('base',p);self.assertNotIn('v4_plan',p)
    def test_flat_report(self):
        r=self.report(self.plan());self.assertEqual(r['schema'],'fi.report');self.assertNotIn('v4_report',r)
    def test_old_plan_rejected(self):
        p=self.plan();p['schema']='4.1';p['id']=digest({k:v for k,v in p.items() if k!='id'})
        with self.assertRaises(ValueError):check_plan(self.project,p)
    def test_old_report_rejected(self):
        p=self.plan();r=self.report(p);r['schema']='4.1';self.assertEqual(validate_all(self.project,p,r,self.evidence)['verdict'],'INVALID')
    def test_missing_fields(self):
        p=self.plan();r=self.report(p);del r['gates'];self.assertEqual(validate_all(self.project,p,r,self.evidence)['verdict'],'INVALID')
    def test_duplicate_gates(self):
        p=self.plan();r=self.report(p);r['gates'].append(r['gates'][0]);self.assertEqual(self.verdict(p,r),'INVALID')
    def test_missing_gate(self):
        p=self.plan();r=self.report(p);r['gates'].pop();self.assertEqual(self.verdict(p,r),'INVALID')
    def test_unknown_gate(self):
        p=self.plan();r=self.report(p);r['gates'][0]['id']='unknown';self.assertEqual(self.verdict(p,r),'INVALID')
    def test_missing_proof(self):
        p=self.plan();r=self.report(p);r['gates'][0]['evidence']=[];self.assertEqual(self.verdict(p,r),'INVALID')
    def test_tampered_proof(self):
        p=self.plan();r=self.report(p);(self.evidence/'log.txt').write_text('changed');self.assertEqual(self.verdict(p,r),'INVALID')
    def test_evidence_escape(self):
        p=self.plan();r=self.report(p);self.ev['path']='../project/package.json';self.assertEqual(self.verdict(p,r),'INVALID')
    def test_symlink_evidence(self):
        p=self.plan();r=self.report(p);(self.evidence/'link').symlink_to(self.evidence/'log.txt');self.ev['path']='link';self.assertEqual(self.verdict(p,r),'INVALID')
    def test_wrong_report_snapshot(self):
        p=self.plan();r=self.report(p);r['snapshot']='wrong';self.assertEqual(self.verdict(p,r),'INVALID')
    def test_readonly_change(self):
        p=self.plan();r=self.report(p);(self.project/'New.css').write_text('x');self.assertEqual(self.verdict(p,r),'INVALID')
    def test_unverified(self):
        p=self.plan();r=self.report(p);r['gates'][0]['status']='UNVERIFIED';self.assertEqual(self.verdict(p,r),'UNVERIFIED')
    def test_fail(self):
        p=self.plan();r=self.report(p);r['gates'][0]['status']='FAIL';self.assertEqual(self.verdict(p,r),'FAIL')
    def test_no_na(self):
        p=self.plan();r=self.report(p);r['gates'][0]['status']='N/A';self.assertEqual(self.verdict(p,r),'INVALID')
    def test_structural_pass(self):
        p=self.plan();self.assertEqual(self.verdict(p,self.report(p)),'STRUCTURAL_PASS')
    def test_self_review_rejected(self):
        p=self.plan(risk='L');r=self.report(p);next(g for g in r['gates'] if g['id']=='independent-review')['reviewer']='builder';self.assertEqual(self.verdict(p,r),'INVALID')
    def test_policy_tamper(self):
        p=self.plan();p['gates']=[];p['id']=digest({k:v for k,v in p.items() if k!='id'});
        with self.assertRaises(ValueError):check_plan(self.project,p)
    def test_minimal_route(self):
        p=self.plan();self.assertIn('functional',p['gates']);self.assertNotIn('token-integrity',p['gates']);self.assertNotIn('runtime-observation',p['gates'])
    def test_native_route(self):
        p=self.plan(platform='native');self.assertIn('native-platform',p['gates']);self.assertNotIn('responsive',p['gates'])
    def test_both_route(self):
        p=self.plan(platform='both');self.assertIn('responsive',p['gates']);self.assertIn('native-platform',p['gates'])
    def test_platform_conflict(self):
        with self.assertRaises(ValueError):self.plan(platform='web',tags=['native'])
    def test_unknown_tag(self):
        with self.assertRaises(ValueError):self.plan(tags=['bad'])
    def test_visual_runtime_tokens_required(self):
        p=self.plan(tags=['visual']);self.assertTrue({'token-contract','token-integrity','runtime-observation','theme-runtime'}<=set(p['gates']))
    def test_concept_not_runtime(self):
        p=self.plan(mode='design',risk='L',tags=['system']);self.assertIn('token-contract',p['gates']);self.assertNotIn('runtime-observation',p['gates']);self.assertNotIn('theme-runtime',p['gates']);self.assertNotIn('token-integrity',p['gates'])
    def test_implementation_scope(self):
        p=self.plan(mode='implement',tags=['shared']);self.assertTrue(p['write_allowed']);self.assertIn('token-integrity',p['gates']);self.assertIn('change-review',p['gates'])
    def test_assess_missing_input(self):
        p=self.plan(tags=['shared','storybook']);r=self.report(p);v=assess(self.project,p,r,self.evidence);self.assertEqual(v['verdict'],'UNVERIFIED');self.assertTrue({'token-contract','token-integrity','runtime-observation','theme-runtime','storybook-matrix'}<=set(v['checks']))
    def test_assess_nonvisual(self):
        p=self.plan();v=assess(self.project,p,self.report(p),self.evidence);self.assertEqual(v['verdict'],'CHECKS_PASS');self.assertEqual(set(v['checks']),{'workflow'})
    def test_assess_refuses_fixture(self):
        p=self.plan(tags=['shared']);s=strict_json(ROOT/'fixtures/visual/spec.json');s['parent_plan_id']=p['id'];r=self.report(p)
        with self.assertRaises(ValueError):assess(self.project,p,r,self.evidence,visual_spec=s,capture_dir=self.root)
    def test_assess_wrong_plan(self):
        p=self.plan(tags=['shared']);s=strict_json(ROOT/'fixtures/visual/runtime-spec.json');s['parent_plan_id']='a'*64
        with self.assertRaises(ValueError):assess(self.project,p,self.report(p),self.evidence,visual_spec=s,capture_dir=self.root)
    def test_old_visual_schema_rejected(self):
        s=strict_json(ROOT/'fixtures/visual/spec.json');s['schema']='4.2'
        with self.assertRaises(ValueError):validate_spec(s)
    def test_old_tokens_schema_rejected(self):
        c=strict_json(ROOT/'fixtures/tokens/contract.json');c['schema']='4.3'
        with self.assertRaises(ValueError):compile_contract(c)
    def test_scan_manifest(self):self.assertEqual(scan(self.project)['framework_candidates'],['react'])
    def test_lowercase_component_candidates(self):
        ui=self.project/'src/components/ui';ui.mkdir(parents=True)
        (ui/'button.tsx').write_text('export function Button() { return <button /> }')
        (ui/'helper.tsx').write_text('export const helper = () => <span />')
        (ui/'anonymous.tsx').write_text('export default () => <span />')
        (ui/'button.test.tsx').write_text('export function Fake() { return <span /> }')
        (self.project/'src/Button.tsx').write_text('export function Button() { return <button /> }')
        found=scan(self.project)
        paths={c['path']:c for c in found['component_candidates']}
        self.assertEqual(set(paths),{'src/Button.tsx','src/components/ui/button.tsx'})
        self.assertEqual(paths['src/components/ui/button.tsx']['source'],'export-in-component-directory')
        self.assertEqual(found['duplicate_name_candidates'],[['src/Button.tsx','src/components/ui/button.tsx']])
    def test_linked_visual_plan_preflight(self):
        p=self.plan(tags=['visual']);s=strict_json(ROOT/'fixtures/visual/runtime-spec.json')
        s['parent_plan_id']=p['id']
        self.assertEqual(linked_visual_plan(self.project,p,s)['parent_plan_id'],p['id'])
        s['parent_plan_id']='a'*64
        with self.assertRaisesRegex(ValueError,'parent_plan_id'):linked_visual_plan(self.project,p,s)
        s['parent_plan_id']=p['id'];nested=self.project/'frontend';nested.mkdir()
        with self.assertRaisesRegex(ValueError,'same root'):linked_visual_plan(nested,p,s)
    def test_cli_visual_preflight(self):
        p=self.plan(tags=['visual']);plan_file=self.root/'plan.json';plan_file.write_text(json.dumps(p))
        s=strict_json(ROOT/'fixtures/visual/runtime-spec.json');s['parent_plan_id']=p['id']
        spec_file=self.root/'spec.json';spec_file.write_text(json.dumps(s))
        ok=self.cli('visual','plan',spec_file,'--plan',plan_file,'--root',self.project)
        self.assertEqual(ok.returncode,0,ok.stdout);self.assertEqual(json.loads(ok.stdout)['parent_plan_id'],p['id'])
        nested=self.project/'frontend';nested.mkdir()
        bad=self.cli('visual','capture',nested,spec_file,self.root/'capture','--plan',plan_file,'--font-environment','test','--authorize-test')
        self.assertEqual(bad.returncode,1);self.assertIn('same root',bad.stdout);self.assertFalse((self.root/'capture').exists())
    def test_scan_skip_deps(self):
        (self.project/'node_modules').mkdir();(self.project/'node_modules'/'X.tsx').write_text('x');self.assertEqual(scan(self.project)['file_count'],1)
    def test_scan_skip_symlink(self):
        (self.project/'X.tsx').symlink_to(self.evidence/'log.txt');self.assertEqual(scan(self.project)['file_count'],1)
    def test_story_coverage(self):self.assertEqual(coverage({'entries':{'x':{'type':'story','title':'Button','name':'Default'}}},{'required':{'Button':['Default','Disabled']}})['missing'],{'Button':['Disabled']})
    def test_empty_story_contract(self):
        with self.assertRaises(ValueError):coverage({'entries':{}},{'required':{}})
    def test_docs_not_story(self):self.assertEqual(coverage({'entries':{'x':{'type':'docs','title':'Button','name':'Default'}}},{'required':{'Button':['Default']}})['verdict'],'FAIL')
    def test_dtcg_cycle(self):self.assertEqual(token_check({'a':{'$value':'{b}'},'b':{'$value':'{a}'}})['verdict'],'FAIL')
    def test_dtcg_missing(self):self.assertEqual(token_check({'a':{'$value':'{b}'}})['verdict'],'FAIL')
    def test_dtcg_alias(self):self.assertEqual(token_check({'a':{'$value':'red'},'b':{'$value':'{a}'}})['verdict'],'PASS')
    def test_dtcg_empty(self):self.assertEqual(token_check({})['verdict'],'FAIL')
    def cli(self,*args):return subprocess.run([sys.executable,str(ROOT/'engine/fi.py'),*map(str,args)],capture_output=True,text=True)
    def test_cli_plan_and_draft(self):
        p=self.cli('plan',self.project,'--mode','audit','--platform','web','--risk','S');self.assertEqual(p.returncode,0,p.stderr);fp=self.root/'plan.json';fp.write_text(p.stdout)
        d=self.cli('draft',self.project,fp,'--builder','builder');self.assertEqual(d.returncode,0,d.stderr);fr=self.root/'report.json';fr.write_text(d.stdout)
        v=self.cli('assess',self.project,fp,fr,'--evidence-root',self.evidence);self.assertEqual(v.returncode,1,v.stderr);self.assertEqual(json.loads(v.stdout)['verdict'],'UNVERIFIED')
    def test_cli_css(self):
        c=self.cli('tokens','css',ROOT/'fixtures/tokens/contract.json');self.assertEqual(c.returncode,0,c.stderr);self.assertTrue(c.stdout.startswith('/* Generated'))
    def test_cli_obsolete_not_present(self):
        self.assertNotEqual(self.cli('route').returncode,0);self.assertFalse(any((ROOT/'engine').glob('v[0-9]*.py')))
    def test_adapter_sync(self):
        r=subprocess.run([sys.executable,str(ROOT/'tooling/sync_adapters.py'),'--check'],capture_output=True,text=True);self.assertEqual(r.returncode,0,r.stderr)
if __name__=='__main__':unittest.main()
