"""V4 local inspection; no project execution or mutation by scanner."""
import argparse, hashlib, json, os, re, sys, subprocess, time
from pathlib import Path
from v3 import route as route3, digest, validate as validate3
SKIP={'.git','node_modules','dist','build','.next','.nuxt','.dart_tool','vendor','coverage','.frontend-intelligence','.agents','.claude','.codex','__pycache__'}
EXT={'.js','.jsx','.ts','.tsx','.vue','.svelte','.css','.scss','.html','.dart','.swift','.kt','.json','.mdx','.yaml','.yml','.lock','.toml'}
FRAME={'react':'react','next':'nextjs','vue':'vue','nuxt':'nuxt','@angular/core':'angular','svelte':'svelte','@sveltejs/kit':'sveltekit','astro':'astro','react-native':'react-native','expo':'expo','tailwindcss':'tailwind','@storybook/react':'storybook','@storybook/react-vite':'storybook'}
def read_json(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def scan(root):
    root=Path(root).resolve(); files=[]; manifests=[]; frameworks=set(); components=[]; stories=[]; hints=[]; warnings=[]; hashes={}
    if not root.is_dir(): raise ValueError('project root must be directory')
    for base,dirs,names in os.walk(root,followlinks=False):
        dirs[:]=sorted(d for d in dirs if d not in SKIP and not d.startswith('.') and not (Path(base)/d).is_symlink()) + ([d for d in dirs if d=='.storybook' and not (Path(base)/d).is_symlink()])
        for name in sorted(names):
            p=Path(base)/name
            if p.is_symlink() or not p.is_file() or name.startswith('.') or (p.suffix not in EXT and name not in {'yarn.lock','Podfile','Package.swift','pubspec.yaml'}): continue
            rel=p.relative_to(root).as_posix()
            if len(hashes)>=20000: raise ValueError('scan file limit exceeded')
            if p.stat().st_size>4_000_000: warnings.append('large skipped: '+rel);continue
            raw=p.read_bytes(); hashes[rel]=hashlib.sha256(raw).hexdigest();files.append(rel)
            if name=='package.json':
                try:
                    obj=json.loads(raw); deps={**obj.get('dependencies',{}),**obj.get('devDependencies',{})}; manifests.append({'path':rel,'dependencies':{k:v for k,v in deps.items() if k in FRAME or k.startswith('@storybook/')}}); frameworks.update(FRAME[k] for k in deps if k in FRAME)
                except (ValueError,TypeError,AttributeError): warnings.append('invalid manifest: '+rel)
            if name=='pubspec.yaml': frameworks.add('flutter-candidate')
            if p.suffix=='.swift': frameworks.add('swift-candidate')
            if p.suffix=='.kt': frameworks.add('kotlin-candidate')
            if re.search(r'\.(stories|story)\.[^.]+$',name): stories.append(rel)
            elif p.suffix in {'.tsx','.jsx','.vue','.svelte'} and re.match(r'[A-Z]',p.stem): components.append({'name':p.stem,'path':rel})
            if p.suffix in {'.css','.scss','.tsx','.jsx','.vue','.svelte'}:
                for n,line in enumerate(raw.decode('utf-8','replace').splitlines(),1):
                    if len(hints)<500 and re.search(r'(?<![\w])#[0-9a-fA-F]{6}(?![\w])',line): hints.append({'path':rel,'line':n,'kind':'literal-color-candidate'})
    groups={}
    for c in components: groups.setdefault(c['name'].lower(),[]).append(c['path'])
    return {'schema':4,'snapshot':digest(hashes),'file_count':len(files),'framework_candidates':sorted(frameworks),'manifests':manifests,'component_candidates':components,'story_files':stories,'duplicate_name_candidates':[v for v in groups.values() if len(v)>1],'drift_candidates':hints,'warnings':warnings,'limitations':'Heuristic inventory of selected text files only; versions are manifest ranges, not resolved installations. No AST or semantic duplication detection.'}
def coverage(index,contract):
    entries=index.get('entries'); required=contract.get('required')
    if not isinstance(entries,dict) or not isinstance(required,dict) or not required: raise ValueError('expected Storybook entries and nonempty required map')
    actual={}
    for e in entries.values():
        if e.get('type')=='story':actual.setdefault(e['title'],set()).add(e['name'])
    missing={}
    for title,names in required.items():
        if not isinstance(names,list) or not names or not all(isinstance(n,str) and n for n in names): raise ValueError('invalid contract')
        absent=sorted(set(names)-actual.get(title,set()))
        if absent:missing[title]=absent
    return {'verdict':'FAIL' if missing else 'PASS','missing':missing,'note':'Named story presence only; not render, behavior or accessibility coverage.'}
def plan(root,mode,platform,risk,profile,tags):
    p=route3(mode,platform,risk,profile,tags); snapshot=scan(root)
    gates=['project-discovery','scope']
    if mode=='implement':gates+=['change-review']
    if platform in {'web','both'} and ('visual' in tags or risk!='S'):gates+=['runtime-observation']
    if risk=='L':gates+=['independent-review']
    body={'schema':4,'base':p,'snapshot':snapshot['snapshot'],'gates':sorted(set(p['gates']+gates))}
    return {**body,'id':digest(body)}
def validate(root,p,r,evidence_root):
    errors=[]; evidence_root=Path(evidence_root).resolve()
    base=p['base']; expected=plan(root,**{k:base[k] for k in ('mode','platform','risk','profile','tags')})
    # Plan must be externally retained; implementation may change project snapshot.
    body={k:v for k,v in p.items() if k!='id'}
    if p.get('id')!=digest(body) or base!=expected['base'] or p['gates']!=expected['gates'] or p.get('schema')!=4:errors.append('invalid plan')
    current=expected['snapshot']
    if r.get('plan_id')!=p['id'] or r.get('snapshot')!=current:errors.append('stale or mismatched report')
    if base['mode']!='implement' and current!=p['snapshot']:errors.append('read-only snapshot changed')
    seen=set(); statuses=[]
    for g in r['gates']:
        k=g['id']; s=g['status']; statuses.append(s)
        if k in seen or k not in p['gates']:errors.append('unknown/duplicate gate '+k)
        seen.add(k)
        if s not in {'PASS','FAIL','UNVERIFIED'}:errors.append('invalid status '+k)
        if s=='PASS':
            ev=g.get('evidence',[])
            if not isinstance(ev,list) or not ev:errors.append('missing evidence '+k);continue
            for e in ev:
                f=(evidence_root/e['path']).resolve()
                if not f.is_relative_to(evidence_root) or not f.is_file() or f.stat().st_size==0 or hashlib.sha256(f.read_bytes()).hexdigest()!=e.get('sha256') or not e.get('method'):errors.append('invalid evidence '+k)
            if k=='independent-review' and (not g.get('reviewer') or not r.get('builder') or g['reviewer']==r['builder']):errors.append('reviewer not distinct')
    if seen!=set(p['gates']):errors.append('required gates missing')
    return {'verdict':'INVALID' if errors else 'FAIL' if 'FAIL' in statuses else 'UNVERIFIED' if 'UNVERIFIED' in statuses else 'STRUCTURAL_PASS','errors':errors,'note':'Not release approval. Snapshot is partial, hashes are not signatures, semantic correctness and provenance require trusted verification.'}
def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest='cmd',required=True)
    s=sub.add_parser('scan');s.add_argument('root');c=sub.add_parser('coverage');c.add_argument('index');c.add_argument('contract');q=sub.add_parser('plan');q.add_argument('root');q.add_argument('--mode',required=True);q.add_argument('--platform',required=True);q.add_argument('--risk',required=True);q.add_argument('--profile',default='existing');q.add_argument('tags',nargs='*');v=sub.add_parser('validate');v.add_argument('root');v.add_argument('plan');v.add_argument('report');v.add_argument('--evidence-root',required=True)
    a=p.parse_args()
    try:
        out=scan(a.root) if a.cmd=='scan' else coverage(read_json(a.index),read_json(a.contract)) if a.cmd=='coverage' else plan(a.root,a.mode,a.platform,a.risk,a.profile,a.tags) if a.cmd=='plan' else validate(a.root,read_json(a.plan),read_json(a.report),a.evidence_root)
    except (ValueError,TypeError,KeyError,AttributeError,OSError) as e:out={'verdict':'INVALID','errors':[str(e)]}
    print(json.dumps(out,indent=2,ensure_ascii=False));return 0 if out.get('verdict','PASS') in {'PASS','STRUCTURAL_PASS'} else 1
if __name__=='__main__':sys.exit(main())
