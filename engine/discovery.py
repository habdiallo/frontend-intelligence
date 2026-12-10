"""Read-only project inventory and Storybook index coverage."""
import hashlib,json,os,re
from pathlib import Path
from routing import digest
SKIP={'.git','node_modules','dist','build','.next','.nuxt','.dart_tool','vendor','coverage','.frontend-intelligence','.agents','.claude','.codex','__pycache__'}
EXT={'.js','.jsx','.ts','.tsx','.vue','.svelte','.css','.scss','.html','.dart','.swift','.kt','.json','.mdx','.yaml','.yml','.lock','.toml'}
FRAME={'react':'react','next':'nextjs','vue':'vue','nuxt':'nuxt','@angular/core':'angular','svelte':'svelte','@sveltejs/kit':'sveltekit','astro':'astro','react-native':'react-native','expo':'expo','tailwindcss':'tailwind','@storybook/react':'storybook','@storybook/react-vite':'storybook'}
COMPONENT_EXPORT=re.compile(r'(?m)^\s*export\s+(?:default\s+)?(?:function|class|const|let)\s+([A-Z][A-Za-z0-9_]*)\b|^\s*export\s*\{\s*([A-Z][A-Za-z0-9_]*)\b')
COMPONENT_DIRECTORY={'components','ui'}
NON_COMPONENT_SUFFIXES=('.test','.spec','.stories','.story')

def component_candidate(path,source):
    """Keep the inventory heuristic useful for exported lowercase TSX files."""
    p=Path(path)
    if p.suffix not in {'.tsx','.jsx'} or p.stem.endswith(NON_COMPONENT_SUFFIXES):return None
    if re.match(r'[A-Z]',p.stem):return {'name':p.stem,'path':path,'source':'filename','confidence':'high'}
    if not COMPONENT_DIRECTORY.intersection(p.parts):return None
    if not re.search(r'<[A-Za-z]|React\.createElement|forwardRef|\.Root\b',source):return None
    match=COMPONENT_EXPORT.search(source)
    if not match:return None
    return {'name':match.group(1) or match.group(2),'path':path,'source':'export-in-component-directory','confidence':'medium'}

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
            elif p.suffix in {'.tsx','.jsx'}:
                candidate=component_candidate(rel,raw.decode('utf-8','replace'))
                if candidate:components.append(candidate)
            elif p.suffix in {'.vue','.svelte'} and re.match(r'[A-Z]',p.stem):components.append({'name':p.stem,'path':rel,'source':'filename','confidence':'high'})
            if p.suffix in {'.css','.scss','.tsx','.jsx','.vue','.svelte'}:
                for n,line in enumerate(raw.decode('utf-8','replace').splitlines(),1):
                    if len(hints)<500 and re.search(r'(?<![\w])#[0-9a-fA-F]{6}(?![\w])',line): hints.append({'path':rel,'line':n,'kind':'literal-color-candidate'})
    groups={}
    for c in components: groups.setdefault(c['name'].lower(),[]).append(c['path'])
    return {'schema':'fi.scan','snapshot':digest(hashes),'file_count':len(files),'framework_candidates':sorted(frameworks),'manifests':manifests,'component_candidates':components,'story_files':stories,'duplicate_name_candidates':[v for v in groups.values() if len(v)>1],'drift_candidates':hints,'warnings':warnings,'limitations':'Heuristic inventory of selected text files and exported UI candidates only; versions are manifest ranges, not resolved installations. No AST or semantic duplication detection.'}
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
