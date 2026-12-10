"""Local deterministic planning, evidence integrity and simple token graph checks."""
import argparse, hashlib, json, re, sys
from pathlib import Path
from check import route as legacy_route
DOMAINS={'system':('design-system','design-system-intelligence'),'tokens':('token-integrity','design-system'),'theme':('theme-review','design-system'),'registry':('component-lifecycle','component-architecture'),'data':('data-ux','data-visualization'),'content':('content-review','ux-content-i18n')}
PROFILES={'enterprise','consumer','creative','developer','mobile','brand','existing'}
def digest(obj): return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def route(mode,platform,risk,profile,tags):
    if mode not in {'audit','design','implement'} or platform not in {'web','native','both'} or risk not in {'S','M','L'} or profile not in PROFILES: raise ValueError('invalid plan inputs')
    tags=sorted(set(tags)); old=[t for t in tags if t not in DOMAINS]; old += ['web','native'] if platform=='both' else [platform]
    if risk=='L': old+=['critical']
    if 'system' in tags: old+=['shared','architecture','visual']
    result=legacy_route(sorted(set(old))); gates=set(result['required_gates']); skills=set(result['skills'])|{'frontend-orchestrator'}
    for t in tags:
        if t in DOMAINS:
            g,s=DOMAINS[t]; gates.add(g); skills.add(s)
    if 'system' in tags: gates.update(['token-integrity','component-lifecycle','theme-review']); skills.update(['design-system','component-architecture','design-system-intelligence'])
    if 'visual' in old: skills.add('visual-design')
    plan={'mode':mode,'platform':platform,'risk':risk,'profile':profile,'tags':tags,'gates':sorted(gates),'skills':sorted(skills),'write_allowed':mode=='implement'}
    return {**plan,'plan_id':digest(plan)}
def validate(plan,report,root):
    errors=[]; statuses=[]; seen=set(); root=Path(root).resolve()
    expected=route(**{k:plan[k] for k in ('mode','platform','risk','profile','tags')})
    if plan!=expected or report.get('plan_id')!=expected['plan_id']: errors.append('plan mismatch')
    for gate in report.get('gates',[]):
        ident=gate['id']; status=gate['status']; statuses.append(status)
        if ident in seen or ident not in expected['gates']: errors.append('duplicate/unknown gate: '+ident)
        seen.add(ident)
        if status not in {'PASS','FAIL','UNVERIFIED'}: errors.append('invalid status: '+ident)
        if status=='PASS':
            evidence=gate.get('evidence',[])
            if not evidence: errors.append('missing evidence: '+ident)
            for e in evidence:
                p=(root/e['path']).resolve()
                if not p.is_relative_to(root) or not p.is_file(): errors.append('missing/outside evidence: '+ident); continue
                if p.stat().st_size==0 or hashlib.sha256(p.read_bytes()).hexdigest()!=e.get('sha256'): errors.append('empty/hash mismatch: '+ident)
                if not str(e.get('method','')).strip(): errors.append('missing method: '+ident)
            if ident=='independent-review' and (not gate.get('reviewer') or not report.get('builder') or gate['reviewer']==report['builder']): errors.append('independent reviewer not declared')
    if set(expected['gates'])-seen: errors.append('missing required gates')
    return {'verdict':'INVALID' if errors else 'FAIL' if 'FAIL' in statuses else 'UNVERIFIED' if 'UNVERIFIED' in statuses else 'PASS','errors':errors,'note':'File integrity and declared reviewer identity only; no proof of semantic correctness or actual independent execution.'}
def token_check(data):
    tokens={}; errors=[]
    def walk(obj,path=()):
        if not isinstance(obj,dict): return
        if '$value' in obj: tokens['.'.join(path)]=obj['$value']; return
        for k,v in obj.items():
            if not k.startswith('$'): walk(v,path+(k,))
    walk(data)
    edges={k:[] for k in tokens}
    def aliases(v):
        if isinstance(v,str): return re.findall(r'\{([^{}]+)\}',v)
        if isinstance(v,dict): return [a for x in v.values() for a in aliases(x)]
        if isinstance(v,list): return [a for x in v for a in aliases(x)]
        return []
    for k,v in tokens.items():
        for a in aliases(v):
            if a not in tokens: errors.append(f'{k}: missing {a}')
            else: edges[k].append(a)
    active=set(); done=set()
    def visit(k):
        if k in active: errors.append('cycle: '+k); return
        if k in done:return
        active.add(k)
        for a in edges[k]:visit(a)
        active.remove(k);done.add(k)
    for k in tokens:visit(k)
    if not tokens:errors.append('no tokens found')
    return {'verdict':'FAIL' if errors else 'PASS','tokens':len(tokens),'errors':errors,'note':'Subset check: alias existence and cycles; not full DTCG validation or contrast testing.'}
def main():
    p=argparse.ArgumentParser(); s=p.add_subparsers(dest='cmd',required=True); r=s.add_parser('route');r.add_argument('--mode',required=True);r.add_argument('--platform',required=True);r.add_argument('--risk',required=True);r.add_argument('--profile',default='existing');r.add_argument('tags',nargs='*');v=s.add_parser('validate');v.add_argument('plan',type=Path);v.add_argument('report',type=Path);v.add_argument('--root',type=Path,required=True);t=s.add_parser('token-check');t.add_argument('file',type=Path);a=p.parse_args()
    try:
        out=route(a.mode,a.platform,a.risk,a.profile,a.tags) if a.cmd=='route' else validate(json.loads(a.plan.read_text()),json.loads(a.report.read_text()),a.root) if a.cmd=='validate' else token_check(json.loads(a.file.read_text()))
    except (ValueError,KeyError,TypeError,OSError) as e: out={'verdict':'INVALID','errors':[str(e)]}
    print(json.dumps(out,indent=2));return 0 if out.get('verdict','PASS')=='PASS' else 1
if __name__=='__main__':sys.exit(main())
