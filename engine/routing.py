"""One current routing policy; no compatibility mode."""
import hashlib,json
from practices import GATE, select_practices
from pathlib import Path
POLICY=json.loads(Path(__file__).with_name('policy.json').read_text(encoding='utf-8'))
PROFILES={'enterprise','consumer','creative','developer','mobile','brand','existing'}
def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def route(mode,platform,risk,profile,tags,scope='none'):
    if mode not in {'audit','design','implement'} or platform not in {'web','native','both'} or risk not in {'S','M','L'} or profile not in PROFILES:
        raise ValueError('invalid plan inputs')
    if not isinstance(tags,list) or not all(isinstance(t,str) and t for t in tags) or len(tags)!=len(set(tags)):
        raise ValueError('tags must be unique nonempty strings')
    unknown=set(tags)-POLICY['domains'].keys()
    if unknown:raise ValueError(f'unknown tags: {sorted(unknown)}')
    platforms={'web','native'} if platform=='both' else {platform}
    if set(tags)&({'web','native'}-platforms):raise ValueError('tag conflicts with declared platform')
    effective=set(tags)|platforms
    if risk=='L':effective.add('critical')
    if scope!='none':effective.add('visual')
    if scope=='system':effective.add('system')
    gates=set(POLICY['base'])|{'project-discovery'}
    for t in effective:gates.update(POLICY['domains'][t])
    if mode=='implement':gates.add('change-review')
    if scope=='system' or (scope!='none' and risk=='L'):gates.add('independent-review')
    ui=scope!='none' or bool(effective&{'tokens','theme','system','shared','storybook'})
    if ui:gates.add('token-contract')
    if ui and mode!='design':
        gates.add('token-integrity')
        if platform in {'web','both'}:gates.add('theme-runtime')
    if mode!='design' and platform in {'web','both'} and (ui or risk!='S'):
        gates.add('runtime-observation')
    skills={POLICY['skills'][g] for g in gates if g in POLICY['skills']}|{'frontend-orchestrator'}
    practices = select_practices(effective, platform)
    if practices:
        gates.add(GATE)
        skills.update(item['skill'] for item in practices.values())
    if 'visual' in effective:skills|={'visual-design','design-excellence'}
    if 'system' in effective:skills.add('design-system-intelligence')
    return {'practices':practices,'mode':mode,'platform':platform,'risk':risk,'profile':profile,'tags':sorted(effective),'gates':sorted(gates),'skills':sorted(skills),'write_allowed':mode=='implement'}
