"""V4.1 design critique contracts. Structural checks, not aesthetic scoring or release approval.
Stdlib only; no project execution or mutation. V4 APIs remain available.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath
from v4 import plan as plan4, scan, validate as validate4
from v3 import digest

POLICY = json.loads((Path(__file__).resolve().parents[1] / 'policies/design-excellence.json').read_text(encoding='utf-8'))
SCOPES = ['none', 'local', 'flow', 'system']
KINDS = {'render', 'interaction', 'measurement', 'document', 'user-research', 'source-inspection'}
STATUSES = {'PASS', 'FAIL', 'UNVERIFIED'}
SIGNALS = {'absent','justified','unjustified','unverified','not-applicable'}
VISUAL_DECISIONS = ('hierarchy','layout','typography','color','surfaces','density','motion','iconography','content','adaptation')
MAX_ARTIFACT = 64 * 1024 * 1024

def nonempty(x):
    return isinstance(x, str) and bool(x.strip())

def unique_strings(x):
    return isinstance(x, list) and all(nonempty(i) for i in x) and len(x)==len(set(x))

def result(errors, failed=False, pending=False):
    return {'verdict':'INVALID' if errors else 'FAIL' if failed else 'UNVERIFIED' if pending else 'STRUCTURAL_PASS',
            'errors':errors, 'note':'Structural review only. Evidence authenticity, aesthetic quality, accessibility conformance and release readiness require actual review.'}

def make_plan(root, mode, platform, risk, profile, tags, design_scope='auto'):
    if not unique_strings(tags): raise ValueError('tags must be unique nonempty strings')
    if design_scope not in ['auto']+SCOPES: raise ValueError('invalid design scope')
    implied = 'system' if 'system' in tags else ('local' if risk=='S' else 'flow') if set(tags)&{'visual','content','theme'} else 'none'
    scope = implied if design_scope=='auto' else design_scope
    if SCOPES.index(scope)<SCOPES.index(implied): raise ValueError('design scope cannot downgrade tagged visual/system work')
    oldtags = sorted(set(tags)|({'visual'} if scope!='none' else set())|({'system'} if scope=='system' else set()))
    old = plan4(root,mode,platform,risk,profile,oldtags)
    criteria = sorted(i for i,c in POLICY['criteria'].items() if scope in c['scope'])
    signals = sorted(i for i,c in POLICY['signals'].items() if scope in c['scopes'])
    phase = 'none' if scope=='none' else 'concept' if mode=='design' else 'rendered'
    design={'scope':scope,'phase':phase,'criteria':criteria,'signals':signals,
            'skill_pool':POLICY['skills'].get(scope,[]),
            'brief_required':scope in {'flow','system'} and mode!='audit',
            'independent_required':scope=='system' or (scope!='none' and risk=='L'),
            'web_contexts_required':2 if scope in {'flow','system'} and platform in {'web','both'} and phase=='rendered' else int(scope!='none' and platform in {'web','both'} and phase=='rendered'),
            'native_context_required':scope!='none' and platform in {'native','both'} and phase=='rendered'}
    body={'schema':'4.1','policy_id':digest(POLICY),'input_tags':sorted(tags),'v4_plan':old,'design':design}
    return {**body,'id':digest(body)}

def check_plan(root,p):
    b=p['v4_plan']['base']; expected=make_plan(root,b['mode'],b['platform'],b['risk'],b['profile'],p['input_tags'],p['design']['scope'])
    # The approved V4 baseline may differ after authorized implementation; do not rebuild it.
    old=p['v4_plan']; ref=expected['v4_plan']; actual_body={k:v for k,v in old.items() if k!='id'}
    if old['id']!=digest(actual_body) or {k:v for k,v in old.items() if k not in {'snapshot','id'}}!={k:v for k,v in ref.items() if k not in {'snapshot','id'}}:raise ValueError('invalid inherited plan')
    if {k:v for k,v in p.items() if k not in {'v4_plan','id'}}!={k:v for k,v in expected.items() if k not in {'v4_plan','id'}}:raise ValueError('plan policy mismatch')
    if p.get('id')!=digest({k:v for k,v in p.items() if k!='id'}):raise ValueError('invalid plan digest')
    if b['mode']!='implement' and old['snapshot']!=ref['snapshot']:raise ValueError('read-only baseline changed')
    return ref['snapshot']

def safe_artifact(root, e):
    path=e.get('path'); h=e.get('sha256'); method=e.get('method')
    if not nonempty(path) or '\\' in path or ':' in path or '\x00' in path:raise ValueError('invalid artifact path')
    rel=PurePosixPath(path)
    if rel.is_absolute() or '..' in rel.parts or not rel.parts or not nonempty(method) or not isinstance(h,str) or not re.fullmatch('[a-f0-9]{64}',h):raise ValueError('invalid artifact metadata')
    f=root
    for part in rel.parts:
        f=f/part
        if f.is_symlink():raise ValueError('artifact symlink rejected')
    if not f.resolve().is_relative_to(root) or not f.is_file():raise ValueError('artifact outside root or missing')
    if not 0<f.stat().st_size<=MAX_ARTIFACT:raise ValueError('artifact empty or exceeds size cap')
    raw=f.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=h:raise ValueError('artifact digest mismatch')
    return raw

def evidence_index(root, entries, stage, platforms):
    if not isinstance(entries,dict):raise ValueError('evidence must be object keyed by id')
    if len(entries)>1000:raise ValueError('evidence limit exceeded')
    root=Path(root).resolve()
    if not root.is_dir():raise ValueError('evidence root missing')
    for id,e in entries.items():
        if not nonempty(id) or e.get('kind') not in KINDS:raise ValueError('bad evidence id/kind')
        raw=safe_artifact(root,e)
        if e['kind'] in {'render','interaction','measurement'}:
            c=e.get('context',{})
            if c.get('platform') not in platforms or not all(nonempty(c.get(x)) for x in ('screen','state','environment')):raise ValueError(f'{id}: context missing or outside plan')
            if c['platform']=='web':
                w=c.get('width_css_px'); ht=c.get('height_css_px')
                if type(w)!=int or type(ht)!=int or not 1<=w<=16384 or not 1<=ht<=16384:raise ValueError(f'{id}: invalid viewport')
            if c['platform']=='native' and (c.get('target') not in {'ios','android','other-native'} or c.get('device_kind') not in {'device','simulator','emulator'} or not nonempty(c.get('os_version'))):raise ValueError(f'{id}: native environment not declared')
        if e['kind']=='render':
            # Header sanity check only, not full decoding, provenance or content analysis.
            if not (raw.startswith(b'\x89PNG\r\n\x1a\n') and len(raw)>=33 or raw.startswith(b'\xff\xd8\xff') and len(raw)>20 or raw.startswith(b'RIFF') and raw[8:12]==b'WEBP' and len(raw)>20):raise ValueError(f'{id}: render must be PNG/JPEG/WebP image')
    return entries

def check_brief(p, brief):
    errors=[]
    if brief is None:return result([],pending=p['design']['brief_required'])
    if not isinstance(brief,dict):return result(['brief must be object'])
    if brief.get('plan_id')!=p['id']:errors.append('brief plan mismatch')
    for k in ('audience','product','brand_context','primary_task','success_measure','selected_reason','tradeoffs'):
        if not nonempty(brief.get(k)):errors.append('brief missing '+k)
    for k in ('constraints','non_goals'):
        if not unique_strings(brief.get(k)) or not brief[k]:errors.append('brief missing '+k)
    basis=brief.get('basis')
    if not isinstance(basis,list) or not basis:errors.append('brief requires evidence/hypotheses')
    else:
        for b in basis:
            if b.get('type') not in {'observed','hypothesis','requirement'} or not nonempty(b.get('statement')) or not nonempty(b.get('source')):errors.append('invalid basis item')
    opts=brief.get('alternatives')
    if not isinstance(opts,list) or len(opts)<2:errors.append('at least two directions required')
    else:
        ids=[];structures=[]
        for o in opts:
            if not all(nonempty(o.get(k)) for k in ('id','structure','benefit','risk','same_content')):errors.append('incomplete alternative')
            ids.append(o.get('id'));structures.append(str(o.get('structure','')).strip().casefold())
        if not unique_strings(ids) or len(set(structures))!=len(structures):errors.append('alternatives must have distinct ids and structure descriptions')
        if brief.get('selected') not in ids:errors.append('selected alternative unknown')
    decisions=brief.get('decisions',{})
    if not isinstance(decisions,dict) or set(decisions)!=set(VISUAL_DECISIONS):errors.append('brief decision dimensions missing/unknown')
    else:
        for k,d in decisions.items():
            if not all(nonempty(d.get(x)) for x in ('choice','why','verify')):errors.append('incomplete decision '+k)
    return result(errors)

def critique(p, review, root, snapshot):
    d=p['design']; errors=[]; failed=False; pending=False
    if d['scope']=='none':return result(['unexpected review'] if review is not None else [])
    if review is None:return result([],pending=True)
    if review.get('plan_id')!=p['id'] or review.get('snapshot')!=snapshot or review.get('phase')!=d['phase']:errors.append('review plan, phase or snapshot mismatch')
    if not nonempty(review.get('builder')) or not nonempty(review.get('reviewer')) or review.get('review_mode') not in {'self','independent'}:errors.append('review identity/mode missing')
    elif review['review_mode']=='independent' and review['builder'].strip().casefold()==review['reviewer'].strip().casefold():errors.append('reviewer not distinct')
    elif d['independent_required'] and review['review_mode']!='independent':pending=True
    if review.get('review_mode')=='independent' and not nonempty(review.get('independence_basis')):errors.append('independence basis missing')
    platform=p['v4_plan']['base']['platform']; platforms={'web','native'} if platform=='both' else {platform}
    ev=evidence_index(root,review.get('evidence',{}),d['phase'],platforms)
    used=set()
    def refs(x,required=False):
        if not unique_strings(x):errors.append('invalid evidence references');return []
        if set(x)-ev.keys():errors.append('unknown evidence reference');return []
        if required and not x:errors.append('evidence required')
        used.update(x)
        return [ev[i] for i in x]
    findings={}
    items=review.get('findings')
    if not isinstance(items,list):raise ValueError('findings must be list')
    for f in items:
        id=f.get('id'); severity=f.get('severity'); status=f.get('status')
        if not nonempty(id) or id in findings:errors.append('invalid/duplicate finding id');continue
        findings[id]=f
        if severity not in {'blocker','major','minor'} or status not in {'open','resolved','accepted'}:errors.append('invalid finding severity/status');continue
        if not all(nonempty(f.get(k)) for k in ('location','observation','impact','recommendation','verification')):errors.append('incomplete finding '+id)
        refs(f.get('evidence',[]),True)
        if status=='open' and severity in {'blocker','major'}:failed=True
        if status=='open' and severity=='minor':pending=True
        if status=='resolved':
            refs(f.get('resolution_evidence',[]),True)
            if not nonempty(f.get('resolution')):errors.append('resolution missing '+id)
        if status=='accepted' and (severity!='minor' or not nonempty(f.get('acceptance_reason')) or not nonempty(f.get('approver'))):errors.append('only explicit minor exceptions may be accepted '+id)
    def linked(x,required=False,open_required=False):
        if not unique_strings(x) or set(x)-findings.keys():errors.append('invalid finding references');return
        if required and not x:errors.append('finding link required')
        if open_required and not any(findings[i].get('status')=='open' for i in x):errors.append('open finding required')
    checks=review.get('criteria',{})
    if not isinstance(checks,dict) or set(checks)!=set(d['criteria']):errors.append('missing/unknown criteria')
    else:
        for k,c in checks.items():
            s=c.get('status'); observation=c.get('observation')
            if s not in STATUSES or not nonempty(observation):errors.append('invalid criterion '+k);continue
            ee=refs(c.get('evidence',[]),s in {'PASS','FAIL'})
            linked(c.get('findings',[]),s=='FAIL',s=='FAIL')
            if s=='FAIL':failed=True
            if s=='UNVERIFIED':pending=True
            required_kind=POLICY['criteria'][k]['kind']
            if s=='PASS':
                if d['phase']=='rendered' and required_kind in {'render','interaction','measurement'}:
                    if not any(e['kind']==required_kind for e in ee):errors.append('missing '+required_kind+' evidence: '+k)
                if d['phase']=='concept' and not any(e['kind'] in {'document','source-inspection','user-research','render'} for e in ee):errors.append('concept evidence missing: '+k)
                if any(findings[i].get('status')=='open' for i in c.get('findings',[]) if i in findings):errors.append('PASS links open finding '+k)
    signals=review.get('signals',{})
    if not isinstance(signals,dict) or set(signals)!=set(d['signals']):errors.append('missing/unknown design signals')
    else:
        for k,c in signals.items():
            s=c.get('status')
            if s not in SIGNALS or not all(nonempty(c.get(x)) for x in ('location','observation','rationale')):errors.append('invalid signal '+k);continue
            refs(c.get('evidence',[]),s in {'absent','justified','unjustified'})
            linked(c.get('findings',[]),s=='unjustified',s=='unjustified')
            if s=='unverified':pending=True
            if s=='unjustified':
                # An open minor can await explicit resolution; major/blocker already fails.
                pending=True
    # Count only referenced render evidence, not unattached image files; a partial matrix never passes.
    rendered=[ev[i]['context'] for i in used if ev[i]['kind']=='render']
    web=[c for c in rendered if c['platform']=='web']; native=[c for c in rendered if c['platform']=='native']
    if d['web_contexts_required']==1 and not web:pending=True
    if d['web_contexts_required']==2:
        compact={(c['screen'],c['state']) for c in web if c['width_css_px']<=480}
        wide={(c['screen'],c['state']) for c in web if c['width_css_px']>=1024}
        if not compact&wide:pending=True
    if d['native_context_required'] and not native:pending=True
    out=result(errors,failed,pending)
    out.update({'phase':d['phase'],'scope':d['scope'],'criteria_count':len(d['criteria']),'signal_count':len(d['signals']),
                'open_findings':sorted(k for k,f in findings.items() if f.get('status')=='open'),
                'evidence_used':sorted(used),'web_widths':sorted({c['width_css_px'] for c in web}),
                'native_targets':sorted({c['target'] for c in native})})
    return out

def validate_all(root,p,r,evidence_root):
    snapshot=check_plan(root,p)
    if r.get('plan_id')!=p['id'] or r.get('snapshot')!=snapshot:return result(['report plan or snapshot mismatch'])
    inherited=r['v4_report']
    if inherited.get('snapshot')!=snapshot:return result(['inherited report snapshot differs'])
    old=validate4(root,p['v4_plan'],inherited,evidence_root)
    # Also constrain inherited PASS artifact references under the stricter V4.1 rules.
    for gate in inherited['gates']:
        if gate['status']=='PASS':
            for e in gate['evidence']:safe_artifact(Path(evidence_root).resolve(),e)
    brief=check_brief(p,r.get('brief'))
    review=critique(p,r.get('design_review'),evidence_root,snapshot)
    errors=[]
    if r.get('design_review') is not None and r['design_review'].get('builder')!=inherited.get('builder'):errors.append('builder identity differs between reports')
    states=[old['verdict'],brief['verdict'],review['verdict']]
    for x in (old,brief,review):errors+=x.get('errors',[])
    out=result(errors or (['invalid section'] if 'INVALID' in states else []),'FAIL' in states,'UNVERIFIED' in states)
    out.update({'v4':old,'brief':brief,'critique':review,'plan_id':p['id'],'snapshot':snapshot})
    return out

def draft_report(root,p,builder):
    if not nonempty(builder):raise ValueError('builder required')
    snapshot=check_plan(root,p);d=p['design']
    old={'plan_id':p['v4_plan']['id'],'snapshot':snapshot,'builder':builder,
         'gates':[{'id':i,'status':'UNVERIFIED','reason':'Not executed yet','evidence':[]} for i in p['v4_plan']['gates']]}
    review=None if d['scope']=='none' else {'plan_id':p['id'],'snapshot':snapshot,'phase':d['phase'],'builder':builder,'reviewer':builder,
        'review_mode':'self','evidence':{},'findings':[],
        'criteria':{k:{'status':'UNVERIFIED','observation':'Not reviewed yet','evidence':[],'findings':[]} for k in d['criteria']},
        'signals':{k:{'status':'unverified','location':'Not inspected yet','observation':'Not reviewed yet','rationale':'Awaiting evidence','evidence':[],'findings':[]} for k in d['signals']}}
    return {'plan_id':p['id'],'snapshot':snapshot,'v4_report':old,'brief':None,'design_review':review}

def brief_template(p):
    return {'plan_id':p['id'],**{k:'' for k in ('audience','product','brand_context','primary_task','success_measure','selected_reason','tradeoffs')},
            'constraints':[],'non_goals':[],'basis':[],
            'alternatives':[{'id':i,'structure':'','benefit':'','risk':'','same_content':''} for i in ('A','B')],
            'selected':'','decisions':{k:{'choice':'','why':'','verify':''} for k in VISUAL_DECISIONS}}

def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__);sub=ap.add_subparsers(dest='cmd',required=True)
    s=sub.add_parser('plan');s.add_argument('root');s.add_argument('--mode',choices=['audit','design','implement'],required=True);s.add_argument('--platform',choices=['web','native','both'],required=True);s.add_argument('--risk',choices=['S','M','L'],required=True);s.add_argument('--profile',default='existing');s.add_argument('--design-scope',choices=['auto']+SCOPES,default='auto');s.add_argument('tags',nargs='*')
    v=sub.add_parser('validate');v.add_argument('root');v.add_argument('plan');v.add_argument('report');v.add_argument('--evidence-root',required=True)
    b=sub.add_parser('brief');b.add_argument('root');b.add_argument('plan');b.add_argument('brief')
    c=sub.add_parser('critique');c.add_argument('root');c.add_argument('plan');c.add_argument('review');c.add_argument('--evidence-root',required=True)
    d=sub.add_parser('draft');d.add_argument('root');d.add_argument('plan');d.add_argument('--builder',required=True)
    t=sub.add_parser('brief-template');t.add_argument('root');t.add_argument('plan')
    a=ap.parse_args(argv)
    try:
        if a.cmd=='plan':out=make_plan(a.root,a.mode,a.platform,a.risk,a.profile,a.tags,a.design_scope)
        else:
            p=load(a.plan);snap=check_plan(a.root,p)
            if a.cmd=='draft':out=draft_report(a.root,p,a.builder)
            elif a.cmd=='brief-template':out=brief_template(p)
            elif a.cmd=='brief':out=check_brief(p,load(a.brief))
            elif a.cmd=='critique':out=critique(p,load(a.review),a.evidence_root,snap)
            else:out=validate_all(a.root,p,load(a.report),a.evidence_root)
    except (ValueError,TypeError,KeyError,AttributeError,OSError) as exc:out=result([str(exc)])
    print(json.dumps(out,ensure_ascii=False,indent=2));return 0 if out.get('verdict','STRUCTURAL_PASS')=='STRUCTURAL_PASS' else 1
if __name__=='__main__':sys.exit(main())
