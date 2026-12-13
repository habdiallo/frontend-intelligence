import copy,json,tempfile,unittest,importlib.util,os
from pathlib import Path
from visual import *
from evaluation import analyze
from visual_review import packet,evidence_refs,mapping_check
from observation import launch_diagnostic

ROOT=Path(__file__).resolve().parents[1]

def sample():return strict_json(ROOT/'fixtures/visual/spec.json')
def mini(mode='fixture'):
    s=sample();s['mode']=mode;s['contexts']=s['contexts'][1:2];s['contexts'][0]['width']=240;s['contexts'][0]['height']=240;s['cases']=s['cases'][:1];s['cases'][0]['contexts']=['mobile'];s['consistency']=[]
    if mode=='runtime':del s['cases'][0]['fixture'];s['cases'][0]['path']='/test'
    return s


@unittest.skipUnless(os.environ.get('FI_TEST_CHROMIUM'), 'set FI_TEST_CHROMIUM to a local Chromium executable')
class SocketCaptureTests(unittest.TestCase):
    def test_intercepted_socket_finishes_without_connecting(self):
        import subprocess
        import sys
        import threading
        from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

        upgrades = []

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def do_GET(self):
                if self.headers.get("Upgrade"):
                    upgrades.append(self.path)
                    self.send_error(403)
                    return
                self.send_response(200)
                self.send_header("Content-Type", "text/html")
                self.end_headers()
                self.wfile.write(b'<h1>Factures</h1><p data-testid="row-0">Row</p>'
                                 b'<button data-testid="primary">Test</button>')
                if self.path == '/test':
                    self.wfile.write(b'<script>new WebSocket("ws://" + location.host + "/live")</script>')

        with tempfile.TemporaryDirectory() as tmp, ThreadingHTTPServer(('127.0.0.1', 0), Handler) as server:
            project = Path(tmp) / 'project'
            project.mkdir()
            spec = mini('runtime')
            control = dict(spec['cases'][0], id='control', path='/control')
            spec['cases'].append(control)
            path = Path(tmp) / 'spec.json'
            write_json(path, spec)
            out = Path(tmp) / 'capture'
            worker = threading.Thread(target=server.serve_forever, daemon=True)
            worker.start()
            try:
                result = subprocess.run([
                    sys.executable, '-B', str(ROOT / 'engine/fi.py'), 'visual', 'capture',
                    str(project), str(path), str(out), '--authorize-test',
                    '--origin', f'http://127.0.0.1:{server.server_port}',
                    '--executable', os.environ['FI_TEST_CHROMIUM'], '--font-environment', 'test'
                ], capture_output=True, text=True, timeout=15)
            finally:
                server.shutdown()
                worker.join()
            self.assertEqual(upgrades, [])
            self.assertTrue(result.stdout, result.stderr)
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertEqual(json.loads(result.stdout)['verdict'], 'UNVERIFIED')
            rows = {r['case']: r for r in strict_json(out / 'capture.json')['observations']}
            self.assertEqual(rows['invoices']['status'], 'UNVERIFIED')
            self.assertEqual(rows['invoices']['metrics']['blocked_requests'], 1)
            self.assertEqual(rows['control']['status'], 'PASS')

class ContractTests(unittest.TestCase):
    def test_safe_launch_diagnostics(self):
        cases={'Executable doesn\'t exist at /private/secret':'BROWSER_NOT_INSTALLED',
               'Operation not permitted while launching /private/secret':'BROWSER_LAUNCH_DENIED',
               'Timeout 30000ms exceeded':'BROWSER_LAUNCH_TIMEOUT',
               'Target page, context or browser has been closed':'BROWSER_CLOSED_AT_START',
               'unknown failure at https://private.test':'UNKNOWN_LAUNCH_FAILURE'}
        for error,expected in cases.items():
            with self.subTest(error=expected):
                code,hint=launch_diagnostic(RuntimeError(error))
                self.assertEqual(code,expected)
                self.assertNotIn('secret',hint)
                self.assertNotIn('private.test',hint)
    def test_valid_matrix(self):self.assertEqual(len(matrix(validate_spec(sample()))),7)
    def test_hash_stable(self):self.assertEqual(plan_id(sample()),plan_id(copy.deepcopy(sample())))
    def test_unknown_field(self):
        s=sample();s['unexpected']=True
        with self.assertRaises(ValueError):validate_spec(s)
    def test_invalid_width(self):
        s=sample();s['contexts'][0]['width']=True
        with self.assertRaises(ValueError):validate_spec(s)
    def test_duplicate_context(self):
        s=sample();s['contexts'].append(s['contexts'][0])
        with self.assertRaises(ValueError):validate_spec(s)
    def test_unknown_case_context(self):
        s=sample();s['cases'][0]['contexts']=['unknown']
        with self.assertRaises(ValueError):validate_spec(s)
    def test_duplicate_case(self):
        s=sample();s['cases'].append(s['cases'][0])
        with self.assertRaises(ValueError):validate_spec(s)
    def test_uncovered_probe(self):
        s=sample();s['cases'][0]['probes']=[]
        with self.assertRaises(ValueError):validate_spec(s)
    def test_click_alone_rejected(self):
        s=sample();s['cases'][0]['steps']=[{'op':'click','target':{'by':'testid','value':'primary'}}]
        with self.assertRaises(ValueError):validate_spec(s)
    def test_bad_step(self):
        s=sample();s['cases'][0]['steps'][0]['op']='evaluate'
        with self.assertRaises(ValueError):validate_spec(s)
    def test_no_role_name(self):
        s=sample();del s['cases'][0]['ready']['name']
        with self.assertRaises(ValueError):validate_spec(s)
    def test_fixture_url_assertion(self):
        s=sample();s['cases'][0]['steps']=[{'op':'url','value':'/test'}]
        with self.assertRaises(ValueError):validate_spec(s)
    def test_origin_local(self):self.assertEqual(local_origin('http://127.0.0.1:3000'),'http://127.0.0.1:3000')
    def test_origin_external(self):
        for origin in ['https://example.com:443','http://localhost:3000@evil.test:3000','http://localhost','http://localhost:3000/x','file:///tmp/x']:
            with self.subTest(origin=origin),self.assertRaises(ValueError):local_origin(origin)
    def test_invalid_path(self):
        for p in ['//example.com','https://example.com','/\\example.com','relative']:
            with self.subTest(p=p),self.assertRaises(ValueError):route_path(p)
    def test_nonfinite_policy(self):
        s=sample();s['policy']['stability_ratio']=float('nan')
        with self.assertRaises(ValueError):validate_spec(s)
    def test_duplicate_json_keys(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.json';p.write_text('{"a":1,"a":2}')
            with self.assertRaises(ValueError):strict_json(p)
    def test_safe_paths(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/'x').write_text('abc');(p/'link').symlink_to(p/'x')
            self.assertEqual(safe_file(p,'x'),p/'x')
            for f in ['../x','/etc/passwd','link','not-found']:
                with self.subTest(f=f),self.assertRaises(ValueError):safe_file(p,f)
    def test_output_scope(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):new_output(Path(d)/'out',d)
    def test_consistency_drift(self):
        s=sample();items={}
        for k in matrix(s):items[k]={'status':'PASS','probes':{'primary':{'border-radius':'24px' if k[0]=='clients' else '4px','font-size':'14px','background-color':'red'}}}
        self.assertEqual(sum(r['status']=='FAIL' for r in consistency(s,items)),3)
    def test_consistency_missing(self):self.assertTrue(all(r['status']=='UNVERIFIED' for r in consistency(sample(),{})))

@unittest.skipUnless(importlib.util.find_spec('PIL') and importlib.util.find_spec('numpy'),'optional visual dependencies missing')
class ImageTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.spec=mini()
    def tearDown(self):self.tmp.cleanup()
    def capture(self,name,color='white',spec=None):
        from PIL import Image
        spec=spec or self.spec;p=self.root/name;p.mkdir();c,cx=next(iter(matrix(spec).values()));files={}
        for label in ('screenshot','repeat'):
            f=p/(label+'.png');Image.new('RGB',(cx['width'],cx['height']),color).save(f);files[label]={'path':f.name,'sha256':sha(f.read_bytes())}
        o={'case':c['id'],'context':cx['id'],'status':'PASS','steps':[{'index':i,'op':s['op'],'status':'PASS'} for i,s in enumerate(c['steps'])],'metrics':{'viewport':[cx['width'],cx['height']],'overflow_px':0,'page_errors':0,'blocked_requests':0,'http_errors':0,'popups':0},'probes':{p['id']:{x:'4px' for x in p['properties']} for p in c['probes']},'http_status':None if spec['mode']=='fixture' else 200,'stability':{'dimension_mismatch':False,'changed_ratio':0.0,'changed_pixels':0,'bbox':None},**files}
        r={'schema':'fi.visual','plan_id':plan_id(spec),'mode':spec['mode'],'snapshot':'a'*64,'end_snapshot':'a'*64,'environment':{k:'same' for k in ('browser','browser_version','playwright','platform','font_environment','engine_version')},'observations':[o]};write_json(p/'capture.json',r);return p,r
    def test_equal_pixels(self):
        a,r=self.capture('a');b,_=self.capture('b');self.assertEqual(compare(self.spec,a,b,self.root/'diff')['verdict'],'WITHIN_TOLERANCE')
    def test_changed_pixels(self):
        a,_=self.capture('a');b,_=self.capture('b','black');d=compare(self.spec,a,b,self.root/'diff');self.assertEqual(d['verdict'],'REVIEW_REQUIRED');self.assertEqual(d['pairs'][0]['changed_ratio'],1)
    def test_pixel_threshold(self):
        import numpy as np
        a=np.zeros((2,2,3),dtype='uint8');b=a.copy();b[0,0]=11;b[1,1]=10
        m,_=pixels(a,b,10);self.assertEqual(m['changed_pixels'],1);self.assertEqual(m['bbox'],[0,0,1,1])
    def test_image_shape_mismatch(self):
        import numpy as np
        m,mask=pixels(np.zeros((1,2,3),dtype='uint8'),np.zeros((2,2,3),dtype='uint8'),0);self.assertTrue(m['dimension_mismatch']);self.assertIsNone(mask)
    def test_modified_evidence(self):
        p,r=self.capture('a');(p/'screenshot.png').write_bytes(b'changed')
        with self.assertRaises(ValueError):validate_capture(p,self.spec,r)
    def test_duplicate_observation(self):
        p,r=self.capture('a');r['observations']*=2
        with self.assertRaises(ValueError):validate_capture(p,self.spec,r)
    def test_missing_case(self):
        p,r=self.capture('a');r['observations']=[];self.assertEqual(verdict_capture(p,self.spec,r)['verdict'],'UNVERIFIED')
    def test_failed_step_pass_rejected(self):
        p,r=self.capture('a');r['observations'][0]['steps'][0]['status']='FAIL'
        with self.assertRaises(ValueError):validate_capture(p,self.spec,r)
    def test_incomplete_steps(self):
        p,r=self.capture('a');r['observations'][0]['steps']=[]
        with self.assertRaises(ValueError):validate_capture(p,self.spec,r)
    def test_overflow(self):
        p,r=self.capture('a');r['observations'][0]['metrics']['overflow_px']=1
        with self.assertRaises(ValueError):validate_capture(p,self.spec,r)
    def test_blocked_resource(self):
        p,r=self.capture('a');r['observations'][0]['metrics']['blocked_requests']=1
        with self.assertRaises(ValueError):validate_capture(p,self.spec,r)
    def test_page_error(self):
        p,r=self.capture('a');r['observations'][0]['metrics']['page_errors']=1
        with self.assertRaises(ValueError):validate_capture(p,self.spec,r)
    def test_stale_snapshot(self):
        p,r=self.capture('a');r['end_snapshot']='b'*64;self.assertEqual(verdict_capture(p,self.spec,r)['verdict'],'INVALID')
    def test_fixture_not_runtime_evidence(self):
        p,r=self.capture('a')
        with self.assertRaises(ValueError):evidence_refs(self.spec,p)
    def test_runtime_evidence(self):
        spec=mini('runtime');p,r=self.capture('a',spec=spec);self.assertEqual(len(evidence_refs(spec,p)['evidence']),1)
    def test_env_mismatch(self):
        a,_=self.capture('a');b,r=self.capture('b');r['environment']['font_environment']='different';write_json(b/'capture.json',r)
        with self.assertRaises(ValueError):compare(self.spec,a,b,self.root/'diff')
    def test_unstable_recomputed(self):
        from PIL import Image
        p,r=self.capture('a');f=p/'repeat.png';Image.new('RGB',(240,240),'black').save(f);r['observations'][0]['repeat']['sha256']=sha(f.read_bytes())
        with self.assertRaises(ValueError):validate_capture(p,self.spec,r)
    def test_packet(self):
        a,_=self.capture('a');b,_=self.capture('b');r=packet(self.spec,b,self.root/'packet',a);self.assertEqual(r['overall_verdict'],'OBSERVED_PASS');self.assertTrue((self.root/'packet'/r['entries'][0]['files']['contact_sheet']['path']).is_file())
    def test_packet_does_not_claim_application_theme(self):
        spec=mini();other=copy.deepcopy(spec['contexts'][0]);other.update(id='same-size-dark',theme='dark')
        spec['contexts'].append(other);spec['cases'][0]['contexts'].append(other['id'])
        capture_root,report=self.capture('a',spec=spec)
        second=copy.deepcopy(report['observations'][0]);second['context']=other['id']
        for label in ('screenshot','repeat'):
            name='dark-'+label+'.png';(capture_root/name).write_bytes((capture_root/(label+'.png')).read_bytes())
            second[label]['path']=name
        report['observations'].append(second);write_json(capture_root/'capture.json',report)
        result=packet(spec,capture_root,self.root/'theme-packet')
        self.assertEqual(len(result['browser_color_scheme_similarity']),1)
        self.assertEqual({e['application_theme'] for e in result['entries']},{'UNVERIFIED'})

class BenchmarkTests(unittest.TestCase):
    def setUp(self):
        self.env={x:'same' for x in ['model','harness','tools','budget','dataset_revision','grading_revision']};self.p={'schema':'fi.evaluation','configurations':['base','v42'],'tasks':['task'],'repeats':2,'environment':self.env,'limits':{'max_median_token_ratio':1.5,'max_median_time_ratio':1.5,'min_success_gain':0,'min_quality_gain':0}}
        self.d={'protocol_id':digest(self.p),'trials':[{'configuration':c,'task':'task','trial':i,'environment':self.env,'status':'COMPLETED','success':True,'critical_pass':True,'seconds':10,'tokens':100,'quality':3,'grader':'test','artifact_ref':'synthetic','activation':'not-applicable' if c=='base' else 'observed'} for c in self.p['configurations'] for i in [1,2]]}
    def test_matched(self):self.assertEqual(analyze(self.p,self.d)['verdict'],'MEETS_DECLARED_THRESHOLDS')
    def test_missing(self):self.d['trials'].pop();self.assertEqual(analyze(self.p,self.d)['verdict'],'UNVERIFIED')
    def test_critical_regression(self):self.d['trials'][-1].update(success=False,critical_pass=False);self.assertEqual(analyze(self.p,self.d)['verdict'],'REGRESSION')
    def test_cost(self):self.d['trials'][-1]['tokens']=500;self.assertEqual(analyze(self.p,self.d)['verdict'],'REVIEW_REQUIRED')
    def test_duplicate(self):
        self.d['trials'].append(self.d['trials'][0])
        with self.assertRaises(ValueError):analyze(self.p,self.d)
    def test_bad_grade(self):
        self.d['trials'][0]['critical_pass']=False
        with self.assertRaises(ValueError):analyze(self.p,self.d)
    def test_infra(self):
        self.d['trials'][0].update(status='INFRA_ERROR',success=None,critical_pass=None,seconds=None,tokens=None,quality=None);self.assertEqual(analyze(self.p,self.d)['verdict'],'UNVERIFIED')
    def test_unmatched_environment(self):
        self.d['trials'][0]['environment']={**self.env,'model':'other'}
        with self.assertRaises(ValueError):analyze(self.p,self.d)

class MappingTests(unittest.TestCase):
    def test_missing_story_and_component(self):
        m={'schema':'fi.mapping','figma_export_revision':'1','entries':[{'figma_component_key':'A','code_component':'Button','story_ids':['button--default'],'owner':'DS','revision':'1'}]}
        self.assertEqual(mapping_check(m,{'components':[]},{'entries':{}})['verdict'],'FAIL')
        self.assertEqual(mapping_check(m,{'components':[{'name':'Button'}]},{'entries':{'button--default':{'type':'story'}}})['verdict'],'REFERENCE_CHECK_PASS')

if __name__=='__main__':unittest.main()
