"""visual engineering visual contracts and evidence. No network or browser use in this module."""
import hashlib, json, re, math, sys, os
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit
from routing import digest
from discovery import scan

SCHEMA='fi.visual'
ID=re.compile(r'^[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}$')
HEX=re.compile(r'^[0-9a-f]{64}$')
PROPS={'font-family','font-size','font-weight','line-height','letter-spacing','color','background-color','border-radius','border-color','border-width','padding-top','padding-right','padding-bottom','padding-left','gap','min-height','text-transform','box-shadow'}
ACTIONS={'click','fill','press','check','uncheck','select'}
ASSERTIONS={'visible','hidden','text','value','checked','url'}
MAX_FILE=64*1024*1024
MAX_PIXELS=8_000_000
NOTE='Sampled visual/behavior evidence; no aesthetic, WCAG, native, usability or release certification.'

def req(condition,message):
    if not condition: raise ValueError(message)
def ident(x): return isinstance(x,str) and bool(ID.fullmatch(x))
def nonempty(x): return isinstance(x,str) and bool(x.strip())
def num(x,lo,hi): return type(x) in (int,float) and math.isfinite(x) and lo<=x<=hi
def sha(raw): return hashlib.sha256(raw).hexdigest()
def unique(seq): return len(seq)==len(set(seq))
def fields(obj, required, optional=()):
    req(isinstance(obj,dict) and set(required)<=set(obj)<=set(required)|set(optional),'invalid or missing object fields: '+str(sorted(required)))
def strict_json(path):
    def pairs(xs):
        d={}
        for k,v in xs:
            req(k not in d,'duplicate JSON key '+k);d[k]=v
        return d
    p=Path(path);req(p.is_file() and p.stat().st_size<=MAX_FILE,'JSON missing or oversized')
    return json.loads(p.read_text(encoding='utf-8'),object_pairs_hook=pairs,parse_constant=lambda x: (_ for _ in ()).throw(ValueError('nonfinite JSON value')))
def write_json(path,obj):
    Path(path).write_text(json.dumps(obj,indent=2,ensure_ascii=False,allow_nan=False)+'\n',encoding='utf-8')
def safe_file(root,rel):
    req(isinstance(rel,str) and rel and '\\' not in rel and '\x00' not in rel,'invalid relative path')
    p=PurePosixPath(rel);req(not p.is_absolute() and '..' not in p.parts and bool(p.parts),'path outside root')
    base=Path(root).resolve();f=base
    for part in p.parts:
        f=f/part;req(not f.is_symlink(),'symlink rejected')
    req(f.is_file() and f.resolve().is_relative_to(base),'missing/outside artifact '+rel)
    req(0<f.stat().st_size<=MAX_FILE,'empty/oversized artifact '+rel)
    return f

def new_output(out,project=None):
    p=Path(out).resolve();req(not p.exists(),'output directory must be new')
    if project is not None:req(not p.is_relative_to(Path(project).resolve()),'output must be outside target project')
    p.mkdir(parents=True,exist_ok=False);return p

def route_path(x):
    req(isinstance(x,str) and x.startswith('/') and not x.startswith('//') and '\\' not in x and not any(ord(c)<32 for c in x),'expected same-origin path')
    u=urlsplit(x);req(not u.scheme and not u.netloc,'expected local path');return x

def local_origin(x):
    req(isinstance(x,str),'origin must be string');u=urlsplit(x)
    req(u.scheme in {'http','https'} and u.hostname in {'127.0.0.1','localhost','::1'} and not u.username and not u.password and u.port is not None and u.path in ('','/') and not u.query and not u.fragment,'explicit loopback origin with port required')
    return f'{u.scheme}://{u.netloc}'

def locator(l):
    fields(l,{'by','value'},{'name'})
    req(l['by'] in {'role','text','label','testid'} and nonempty(l['value']) and len(l['value'])<=240,'bad locator')
    if l['by']=='role':req(nonempty(l.get('name')) and len(l['name'])<=240,'role requires accessible name')
    else:req('name' not in l,'name only for role')

def step(s):
    fields(s,{'op'},{'target','value'})
    op=s['op'];req(op in ACTIONS|ASSERTIONS,'unknown step')
    if op=='url':req('target' not in s and route_path(s.get('value')),'url assertion needs path');return
    locator(s.get('target'))
    if op in {'fill','press','select','text','value'}:req(isinstance(s.get('value'),str) and len(s['value'])<=4000,'string step value required')
    elif op=='checked':req(type(s.get('value')) is bool,'checked expectation must be boolean')
    else:req('value' not in s,'unexpected step value')

def validate_spec(spec):
    fields(spec,{'schema','mode','contexts','cases','policy'},{'consistency','parent_plan_id'})
    req(spec['schema']==SCHEMA and spec['mode'] in {'fixture','runtime'},'bad schema/mode')
    if 'parent_plan_id' in spec:req(isinstance(spec['parent_plan_id'],str) and HEX.fullmatch(spec['parent_plan_id']),'bad parent plan id')
    cxs=spec['contexts'];req(isinstance(cxs,list) and 1<=len(cxs)<=24,'1–24 contexts required');ids=[]
    for c in cxs:
        fields(c,{'id','width','height','theme','locale','touch','motion'})
        req(ident(c['id']) and type(c['width']) is int and type(c['height']) is int and 240<=c['width']<=3840 and 240<=c['height']<=2160 and c['width']*c['height']<=MAX_PIXELS,'invalid context dimensions/id')
        req(c['theme'] in {'light','dark'} and c['motion'] in {'reduce','no-preference'} and type(c['touch']) is bool and isinstance(c['locale'],str) and re.fullmatch(r'[A-Za-z0-9-]{2,35}',c['locale']),'invalid context preferences')
        ids.append(c['id'])
    req(unique(ids),'duplicate context')
    cases=spec['cases'];req(isinstance(cases,list) and 1<=len(cases)<=60,'1–60 cases required');cs=[];total=0
    for c in cases:
        fields(c,{'id','screen','state','contexts','ready','steps','probes', 'fixture' if spec['mode']=='fixture' else 'path'})
        req(ident(c['id']) and nonempty(c['screen']) and nonempty(c['state']),'invalid case identity')
        if spec['mode']=='runtime':route_path(c['path'])
        else:req(isinstance(c['fixture'],str) and c['fixture'].endswith('.html'),'fixture must be HTML')
        req(isinstance(c['contexts'],list) and c['contexts'] and all(i in ids for i in c['contexts']) and unique(c['contexts']),'invalid case contexts')
        total+=len(c['contexts']);cs.append(c['id']);locator(c['ready'])
        req(isinstance(c['steps'],list) and len(c['steps'])<=40,'invalid step count')
        for s in c['steps']:
            step(s);req(not(spec['mode']=='fixture' and s['op']=='url'),'URL assertion unavailable in offline fixture')
        if any(s['op'] in ACTIONS for s in c['steps']):req(c['steps'][-1]['op'] in ASSERTIONS,'action cases must finish with an observable assertion')
        req(isinstance(c['probes'],list) and len(c['probes'])<=30,'invalid probe count');ps=[]
        for p in c['probes']:
            fields(p,{'id','target','properties'},{'expected'})
            req(ident(p['id']),'bad probe id');ps.append(p['id']);locator(p['target'])
            req(isinstance(p['properties'],list) and p['properties'] and all(q in PROPS for q in p['properties']) and unique(p['properties']),'invalid CSS property list')
            if 'expected' in p:req(isinstance(p['expected'],dict) and set(p['expected'])<=set(p['properties']) and all(nonempty(v) for v in p['expected'].values()),'invalid expected style')
        req(unique(ps),'duplicate probe')
    req(unique(cs) and total<=120,'duplicate cases or excessive matrix')
    req(unique([c['id']+'--'+x for c in cases for x in c['contexts']]),'ambiguous artifact file names')
    policy=spec['policy'];fields(policy,{'pixel_delta','max_changed_ratio','stability_ratio','max_overflow_px','timeout_ms','fail_on_page_errors'})
    req(type(policy['pixel_delta']) is int and 0<=policy['pixel_delta']<=64 and num(policy['max_changed_ratio'],0,1) and num(policy['stability_ratio'],0,0.02),'invalid comparison tolerance')
    req(type(policy['max_overflow_px']) is int and 0<=policy['max_overflow_px']<=100 and type(policy['timeout_ms']) is int and 1000<=policy['timeout_ms']<=30000 and type(policy['fail_on_page_errors']) is bool,'invalid observation policy')
    rules=spec.get('consistency',[]);req(isinstance(rules,list) and len(rules)<=100,'invalid consistency rules');rids=[];by={c['id']:c for c in cases}
    for r in rules:
        fields(r,{'id','cases','probe','properties','contexts'})
        req(ident(r['id']) and isinstance(r['cases'],list) and len(r['cases'])>=2 and unique(r['cases']) and all(c in by for c in r['cases']),'invalid consistency cases');rids.append(r['id'])
        req(isinstance(r['contexts'],list) and r['contexts'] and unique(r['contexts']) and all(x in ids for x in r['contexts']),'invalid consistency contexts')
        req(isinstance(r['properties'],list) and r['properties'] and unique(r['properties']) and all(x in PROPS for x in r['properties']),'invalid consistency properties')
        for cid in r['cases']:
            matches=[p for p in by[cid]['probes'] if p['id']==r['probe']]
            req(set(r['contexts'])<=set(by[cid]['contexts']) and len(matches)==1 and set(r['properties'])<=set(matches[0]['properties']),'consistency rule not covered by case')
    req(unique(rids),'duplicate consistency rule')
    return spec

def plan_id(spec):return digest(validate_spec(spec))
def matrix(spec):return {(c['id'],x):(c,next(z for z in spec['contexts'] if z['id']==x)) for c in spec['cases'] for x in c['contexts']}

def decode_image(path):
    from PIL import Image
    import numpy as np
    with Image.open(path) as im:
        req(im.format=='PNG' and 0<im.width*im.height<=MAX_PIXELS,'expected bounded PNG image')
        im.load();return np.array(im.convert('RGB'),dtype=np.uint8)

def pixels(a,b,delta):
    import numpy as np
    if a.shape!=b.shape:return {'dimension_mismatch':True,'changed_ratio':None,'changed_pixels':None,'bbox':None},None
    d=np.max(np.abs(a.astype(np.int16)-b.astype(np.int16)),axis=2)
    mask=d>delta;ys,xs=np.where(mask);n=int(mask.sum())
    return {'dimension_mismatch':False,'changed_ratio':n/mask.size,'changed_pixels':n,'bbox':[int(xs.min()),int(ys.min()),int(xs.max()+1),int(ys.max()+1)] if n else None},mask

def artifact(root,a):
    fields(a,{'path','sha256'});req(isinstance(a['sha256'],str) and HEX.fullmatch(a['sha256']),'bad hash')
    p=safe_file(root,a['path']);req(sha(p.read_bytes())==a['sha256'],'artifact hash mismatch '+a['path']);return p

def validate_capture(root,spec,report):
    req(report.get('schema')==SCHEMA and report.get('plan_id')==plan_id(spec) and report.get('mode')==spec['mode'],'capture plan/mode mismatch')
    req(isinstance(report.get('snapshot'),str) and HEX.fullmatch(report['snapshot']) and isinstance(report.get('end_snapshot'),str) and HEX.fullmatch(report['end_snapshot']),'invalid snapshot')
    env=report.get('environment');req(isinstance(env,dict) and all(nonempty(env.get(x)) for x in ('browser','browser_version','playwright','platform','font_environment','engine_version')),'missing environment identity')
    expected=matrix(spec);items={};used=set();observations=report.get('observations');req(isinstance(observations,list),'missing observations')
    for o in observations:
        key=(o['case'],o['context']);req(key in expected and key not in items,'unexpected/duplicate observation')
        items[key]=o;req(o.get('status') in {'PASS','FAIL','UNVERIFIED'},'invalid observation status')
        if o['status']=='UNVERIFIED':continue
        c,cx=expected[key]
        steps=o.get('steps');req(isinstance(steps,list) and len(steps)<=len(c['steps']),'bad step results')
        for i,s in enumerate(steps):req(s.get('index')==i and s.get('op')==c['steps'][i]['op'] and s.get('status') in {'PASS','FAIL'},'step result mismatch')
        req(isinstance(o.get('metrics'),dict) and isinstance(o.get('probes'),dict),'metrics/probes missing')
        req(type(o['metrics'].get('overflow_px')) is int and o['metrics']['overflow_px']>=0 and type(o['metrics'].get('page_errors')) is int and o['metrics']['page_errors']>=0,'invalid metrics')
        for k in ('screenshot','repeat'):
            p=artifact(root,o[k]);req(p not in used,'reused artifact path');used.add(p)
        a=decode_image(artifact(root,o['screenshot']));b=decode_image(artifact(root,o['repeat']))
        req(a.shape==b.shape==(cx['height'],cx['width'],3),'capture dimension/context mismatch')
        stability,_=pixels(a,b,spec['policy']['pixel_delta']);req(o.get('stability')==stability,'stability measurement mismatch')
        req(o['metrics'].get('viewport')==[cx['width'],cx['height']],'viewport mismatch')
        if spec['mode']=='runtime':req(type(o.get('http_status')) is int and 100<=o['http_status']<=599,'invalid HTTP status')
        else:req(o.get('http_status') is None,'fixture is not HTTP evidence')
        if o['status']=='PASS':
            req(all(type(o['metrics'].get(k)) is int and o['metrics'][k]==0 for k in ('blocked_requests','http_errors','popups')),'PASS with incomplete resource context')
            req(len(steps)==len(c['steps']) and all(s['status']=='PASS' for s in steps),'PASS with incomplete/failed steps')
            req(stability['changed_ratio']<=spec['policy']['stability_ratio'],'PASS with unstable capture')
            req(o['metrics']['overflow_px']<=spec['policy']['max_overflow_px'],'PASS with overflow')
            req(not spec['policy']['fail_on_page_errors'] or o['metrics']['page_errors']==0,'PASS with JS errors')
            req(o.get('http_status') is None or 200<=o['http_status']<400,'PASS with HTTP error')
            req(set(o['probes'])=={p['id'] for p in c['probes']},'PASS with missing probes')
            for p in c['probes']:
                q=o['probes'][p['id']];req(isinstance(q,dict) and set(q)==set(p['properties']) and all(isinstance(v,str) for v in q.values()),'probe missing properties')
                req(all(q.get(k)==v for k,v in p.get('expected',{}).items()),'PASS with style contract failure')
    return items,sorted(set(expected)-set(items))

def consistency(spec,items):
    results=[]
    for r in spec.get('consistency',[]):
        for cx in r['contexts']:
            for prop in r['properties']:
                values={};missing=[]
                for cid in r['cases']:
                    o=items.get((cid,cx),{})
                    value=o.get('probes',{}).get(r['probe'],{}).get(prop)
                    if o.get('status')!='PASS' or not isinstance(value,str):missing.append(cid)
                    else:values[cid]=value
                status='UNVERIFIED' if missing else 'PASS' if len(set(values.values()))==1 else 'FAIL'
                results.append({'rule':r['id'],'context':cx,'property':prop,'values':values,'missing':missing,'status':status})
    return results

def verdict_capture(root,spec,r,project=None):
    items,missing=validate_capture(root,spec,r);checks=consistency(spec,items)
    statuses=[x['status'] for x in items.values()]+[x['status'] for x in checks]
    fresh=r['snapshot']==r['end_snapshot'] and (project is None or scan(project)['snapshot']==r['end_snapshot'])
    verdict='INVALID' if not fresh else 'FAIL' if 'FAIL' in statuses else 'UNVERIFIED' if missing or 'UNVERIFIED' in statuses else 'OBSERVED_PASS'
    result={'verdict':verdict,'mode':spec['mode'],'missing':missing,'consistency':checks,'fresh':fresh,'note':NOTE+' Snapshot uses heuristic file selection; runtime build identity is not proven.'}
    if not fresh:result['freshness_reason']='Capture and current project snapshots differ; use the same project root for plan, capture, verify and assess.'
    return result

def compare(spec,before_root,after_root,out):
    from PIL import Image
    import numpy as np
    b=strict_json(Path(before_root)/'capture.json');a=strict_json(Path(after_root)/'capture.json')
    bi,bmissing=validate_capture(before_root,spec,b);ai,amissing=validate_capture(after_root,spec,a)
    req(b['environment']==a['environment'],'incompatible rendering environments; recapture matched baselines')
    req(b['snapshot']==b['end_snapshot'] and a['snapshot']==a['end_snapshot'],'capture source changed during run')
    out=new_output(out);rows=[];policy=spec['policy']
    for key in sorted(matrix(spec)):
        x,y=bi.get(key),ai.get(key);row={'case':key[0],'context':key[1]}
        if not x or not y or x['status']!='PASS' or y['status']!='PASS':rows.append({**row,'status':'UNVERIFIED','reason':'missing or nonpassing capture'});continue
        p=decode_image(artifact(before_root,x['screenshot']));q=decode_image(artifact(after_root,y['screenshot']));m,mask=pixels(p,q,policy['pixel_delta'])
        status='REVIEW_REQUIRED' if m['dimension_mismatch'] or m['changed_ratio']>policy['max_changed_ratio'] else 'WITHIN_TOLERANCE'
        d={**row,**m,'status':status}
        if mask is not None:
            # Keep unchanged context visible, overlay changed pixels in red. No styling verdict.
            heat=(q.astype(np.float32)*.45+255*.55).astype(np.uint8);heat[mask]=[220,35,55]
            name=f'{key[0]}--{key[1]}--diff.png';Image.fromarray(heat).save(out/name);d['diff']={'path':name,'sha256':sha((out/name).read_bytes())}
        rows.append(d)
    statuses=[r['status'] for r in rows];after=verdict_capture(after_root,spec,a)
    verdict='FAIL' if after['verdict']=='FAIL' else 'UNVERIFIED' if 'UNVERIFIED' in statuses or bmissing or amissing else 'REVIEW_REQUIRED' if 'REVIEW_REQUIRED' in statuses else 'WITHIN_TOLERANCE'
    result={'schema':SCHEMA,'plan_id':plan_id(spec),'before_snapshot':b['snapshot'],'after_snapshot':a['snapshot'],'verdict':verdict,'after_checks':after,'pairs':rows,'note':'Pixel change is not a regression verdict. Never auto-approve intentional changes or regenerate the baseline. '+NOTE}
    write_json(out/'comparison.json',result);return result
