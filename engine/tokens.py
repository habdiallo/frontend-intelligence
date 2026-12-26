"""Strict, deliberately bounded token contract. Not a complete DTCG parser."""
import re, math
from theme_policy import PALETTES, policy_of
from visual import req, fields, digest
NAME=r'[a-z][a-z0-9]*(?:-[a-z0-9]+)*'
PATH=re.compile(r'(primitive|semantic|component)\.'+NAME+r'(?:\.'+NAME+r')+')
ALIAS=re.compile(r'\{([^{}]+)\}')
TYPES={'color','dimension','fontFamily','fontWeight','number','duration','easing','shadow','zIndex','percentage'}
DIM=r'(?:0|-?(?:\d+(?:\.\d+)?|\.\d+)(?:px|rem|em))'
HEX=re.compile(r'#[0-9a-fA-F]{6}')
CSS_TYPES={
 'color':{'color'}, 'background-color':{'color'},'background':{'color'},'fill':{'color'},'stroke':{'color'},'caret-color':{'color'},'accent-color':{'color'},'stop-color':{'color'},'flood-color':{'color'},'outline-color':{'color'},'border-color':{'color'},'text-decoration-color':{'color'},'column-rule-color':{'color'},'font-family':{'fontFamily'},'font-size':{'dimension'},'font-weight':{'fontWeight'},'font':{'fontFamily','fontWeight','dimension','number'},'line-height':{'dimension','number'},'letter-spacing':{'dimension'},'word-spacing':{'dimension'},'opacity':{'number','percentage'},'fill-opacity':{'number','percentage'},'stroke-opacity':{'number','percentage'},'box-shadow':{'shadow'},'text-shadow':{'shadow'},'z-index':{'zIndex'},'transition-duration':{'duration'},'transition-delay':{'duration'},'animation-duration':{'duration'},'animation-delay':{'duration'},'transition-timing-function':{'easing'},'animation-timing-function':{'easing'},'transition':{'duration','easing'},'animation':{'duration','easing','number'},'border':{'dimension','color'},'outline':{'dimension','color'},'column-rule':{'dimension','color'},'stroke-width':{'dimension','number'},'filter':{'dimension','shadow'},'backdrop-filter':{'dimension','shadow'},'text-decoration-thickness':{'dimension'},'text-underline-offset':{'dimension'},'transform':{'dimension','number','percentage'},'translate':{'dimension','percentage'},'scale':{'number'},'rotate':{'number'},'background-image':{'color'},'outline-offset':{'dimension'},'flex-basis':{'dimension','percentage'},'flex':{'dimension','percentage','number'},'grid-template-columns':{'dimension','percentage'},'grid-template-rows':{'dimension','percentage'},'grid-auto-columns':{'dimension','percentage'},'grid-auto-rows':{'dimension','percentage'},'text-indent':{'dimension','percentage'},'vertical-align':{'dimension','percentage'},'background-size':{'dimension','percentage'},'background-position':{'dimension','percentage'},'object-position':{'dimension','percentage'},'scroll-margin':{'dimension'},'scroll-padding':{'dimension'},'perspective':{'dimension'},'animation-iteration-count':{'number'},'content':set(),'scrollbar-color':{'color'},'text-fill-color':{'color'},'text-stroke-color':{'color'},'text-stroke-width':{'dimension'},'text-stroke':{'dimension','color'},'text-decoration':{'color','dimension'},'mask-image':{'color'},'mask-size':{'dimension','percentage'},'background-blend-mode':set(),'mix-blend-mode':set(),
}

def property_types(p):
    p=re.sub(r'^-(?:webkit|moz|ms|o)-','',p)
    if p in CSS_TYPES:return CSS_TYPES[p]
    if re.fullmatch(r'(?:(?:min|max)-)?(?:width|height|inline-size|block-size)|(?:margin|padding|gap|row-gap|column-gap|inset|top|right|bottom|left|scroll-margin|scroll-padding)(?:-[a-z-]+)?|border(?:-[a-z-]+)?-(?:width|radius)|border-radius|border-width|column-width|border-spacing|stroke-dasharray|stroke-dashoffset|size',p):return {'dimension','percentage'}
    if re.fullmatch(r'(?:border|outline|text-decoration)(?:-[a-z-]+)?-color',p):return {'color'}
    if re.fullmatch(r'border-(?:top|right|bottom|left|block|inline)(?:-start|-end)?',p):return {'dimension','color'}
    return None

def varname(name):return '--fi-'+name.replace('.','-')
def tier(name):return name.split('.')[0]

def valid_value(t,v):
    if t=='color':return isinstance(v,str) and bool(HEX.fullmatch(v))
    if t=='dimension':return isinstance(v,str) and bool(re.fullmatch(DIM,v))
    if t=='fontFamily':return isinstance(v,str) and bool(re.fullmatch(r'(?:"[A-Za-z0-9 ._-]+"|[A-Za-z][A-Za-z0-9 -]*)(?:\s*,\s*(?:"[A-Za-z0-9 ._-]+"|[A-Za-z][A-Za-z0-9 -]*))*',v))
    if t=='fontWeight':return type(v) is int and 1<=v<=1000
    if t=='zIndex':return type(v) is int and -10000<=v<=10000
    if t=='number':return type(v) in (float,int) and math.isfinite(v) and abs(v)<=10000
    if t=='percentage':return isinstance(v,str) and bool(re.fullmatch(r'\d+(?:\.\d+)?%',v))
    if t=='duration':return isinstance(v,str) and bool(re.fullmatch(r'\d+(?:\.\d+)?(?:ms|s)',v))
    if t=='easing':return isinstance(v,str) and (v in {'linear','ease','ease-in','ease-out','ease-in-out'} or bool(re.fullmatch(r'cubic-bezier\(\s*(?:0(?:\.\d+)?|1(?:\.0+)?),\s*-?\d+(?:\.\d+)?,\s*(?:0(?:\.\d+)?|1(?:\.0+)?),\s*-?\d+(?:\.\d+)?\s*\)',v)))
    if t=='shadow':return isinstance(v,str) and (v=='none' or bool(re.fullmatch(r'(?:inset )?(?:-?'+DIM+r' ){2,4}#[0-9a-fA-F]{6}(?:[0-9a-fA-F]{2})?',v)))
    return False

def contrast(a,b):
    def lum(s):
        x=[int(s[i:i+2],16)/255 for i in (1,3,5)];x=[n/12.92 if n<=.04045 else ((n+.055)/1.055)**2.4 for n in x];return sum(n*w for n,w in zip(x,(.2126,.7152,.0722)))
    x,y=sorted((lum(a),lum(b)));return (y+.05)/(x+.05)

def compile_contract(c):
    fields(c,{'schema','tokens','themes','contrast_pairs','color_exemptions','generated_css','utilities','breakpoints','core_roles'},{'css_variables','font_faces','theme_policy'})
    req(c['schema']=='fi.tokens','unsupported contract schema')
    req(isinstance(c['generated_css'],str) and bool(re.fullmatch(r'(?:[\w-]+/)*[\w.-]+\.css',c['generated_css'])) and '..' not in c['generated_css'].split('/'),'invalid generated CSS path')
    tokens=c['tokens'];req(isinstance(tokens,dict) and 1<=len(tokens)<=3000,'invalid tokens')
    for n,t in tokens.items():
        req(PATH.fullmatch(n),'invalid token name '+n);fields(t,{'type','value'});req(t['type'] in TYPES,'unsupported type '+n)
        v=t['value'];a=ALIAS.fullmatch(v) if isinstance(v,str) else None
        req(bool(a) or (tier(n)=='primitive' and valid_value(t['type'],v)),'nonprimitive literal or unsupported value: '+n)
        if a:req(a[1] in tokens and tokens[a[1]].get('type')==t['type'],'missing/mistyped alias '+n);req(('primitive','semantic','component').index(tier(a[1]))<=('primitive','semantic','component').index(tier(n)),'upward alias '+n)
    overrides=c.get('css_variables',{});req(isinstance(overrides,dict) and set(overrides)<=set(tokens) and all(isinstance(v,str) and re.fullmatch(r'--[A-Za-z_][A-Za-z0-9_-]*',v) for v in overrides.values()),'invalid CSS name mapping')
    names_by_token={n:overrides.get(n,varname(n)) for n in tokens};names=list(names_by_token.values());req(len(set(names))==len(names),'CSS token name collision')
    fonts=c.get('font_faces',{});req(isinstance(fonts,dict),'invalid font-face map')
    for path,ns in fonts.items():
        req(isinstance(path,str) and re.fullmatch(r'(?:[\w-]+/)*[\w.-]+\.css',path) and path!=c['generated_css'],'invalid font asset CSS path')
        req(isinstance(ns,list) and ns and len(ns)==len(set(ns)) and all(n in tokens and tier(n)=='primitive' and tokens[n]['type']=='fontFamily' and not ALIAS.fullmatch(str(tokens[n]['value'])) for n in ns),'invalid font asset token reference')
    roles={n for n,t in tokens.items() if tier(n)=='semantic' and t['type']=='color'}
    req(roles,'semantic colors required')
    core=c['core_roles'];fields(core,{'surface','text','muted','action','on_action','focus','error'});req(set(core.values())<=roles and len(set(core.values()))==len(core),'core roles must be distinct semantic color tokens')
    policy = policy_of(c)
    modes = PALETTES[policy]
    themes = c['themes']
    req(isinstance(themes, dict) and set(themes) == set(modes),
        'themes must match ' + policy + ': ' + ', '.join(modes))
    req(all(isinstance(x, dict) for x in themes.values()), 'theme overrides must be objects')
    keys = set(themes[modes[0]])
    req(roles <= keys <= {n for n in tokens if tier(n) == 'semantic'} and
        all(set(overrides) == keys for overrides in themes.values()),
        'incomplete/extraneous semantic theme roles')
    resolved={}; values={}
    for mode,over in themes.items():
        v={n:t['value'] for n,t in tokens.items()}
        for n,a in over.items():
            m=ALIAS.fullmatch(a) if isinstance(a,str) else None
            req(m and m[1] in tokens and tokens[m[1]]['type']==tokens[n]['type'] and tier(m[1])!='component','invalid theme alias '+n);v[n]=a
        values[mode]=v;done={};active=set()
        def resolve(n):
            req(n not in active,'token cycle: '+mode+':'+n)
            if n in done:return done[n]
            active.add(n);x=v[n];a=ALIAS.fullmatch(x) if isinstance(x,str) else None
            done[n]=resolve(a[1]) if a else x;active.remove(n);return done[n]
        for n in v:resolve(n)
        resolved[mode]=done
    # Also validate base graph independently, even if a theme overrides a bad alias.
    checked=set()
    def check_base(n,active):
        req(n not in active,'base token cycle '+n)
        if n in checked:return
        v=tokens[n]['value'];a=ALIAS.fullmatch(v) if isinstance(v,str) else None
        if a:check_base(a[1],active|{n})
        checked.add(n)
    for n in tokens:check_base(n,set())
    bp=c['breakpoints'];req(isinstance(bp,dict) and all(re.fullmatch(NAME,n) and isinstance(v,str) and re.fullmatch(DIM,v) and v!='0' and not v.startswith('-') and float(re.match(r'[\d.]+',v)[0])>0 for n,v in bp.items()),'invalid breakpoints')
    utilities=c['utilities'];req(isinstance(utilities,dict),'invalid utilities')
    for cls,mapping in utilities.items():
        req(re.fullmatch(r'[a-z][a-z0-9-]*',cls) and isinstance(mapping,dict) and mapping,'invalid utility '+cls)
        for prop,n in mapping.items():req(n in tokens and tier(n)!='primitive' and tokens[n]['type'] in (property_types(prop) or set()),'invalid utility mapping '+cls)
    pairs=c['contrast_pairs'];req(isinstance(pairs,list) and pairs,'contrast pairs required');seen=set();covered=set();checks=[]
    for pair in pairs:
        fields(pair,{'id','foreground','background','kind'});f,b=pair['foreground'],pair['background'];k=pair['kind'];req(isinstance(pair['id'],str) and re.fullmatch(NAME,pair['id']) and pair['id'] not in seen and f in roles and b in roles and k in {'text','large-text','non-text'},'invalid contrast pair');seen.add(pair['id']);covered|={f,b}
        for mode,vals in resolved.items():
            ratio=contrast(vals[f],vals[b]);threshold=4.5 if k=='text' else 3
            checks.append({'pair':pair['id'],'mode':mode,'ratio':ratio,'minimum':threshold,'status':'PASS' if ratio>=threshold else 'FAIL'})
    # Enforce critical pair declarations, not just parity or optional decorative exemptions.
    required=[(core['text'],core['surface'],'text'),(core['muted'],core['surface'],'text'),(core['on_action'],core['action'],'text'),(core['focus'],core['surface'],'non-text'),(core['error'],core['surface'],'text')]
    actual={(p['foreground'],p['background'],p['kind']) for p in pairs};req(all(p in actual for p in required),'missing required core contrast pair')
    exempt=c['color_exemptions'];req(isinstance(exempt,dict) and set(exempt)<=roles and all(isinstance(s,str) and len(s.strip())>=12 for s in exempt.values()),'invalid color exemptions')
    req(roles<=covered|set(exempt),'uncovered semantic color roles: '+str(sorted(roles-covered-set(exempt))))
    def cv(v):
        a=ALIAS.fullmatch(v) if isinstance(v,str) else None
        return 'var('+names_by_token[a[1]]+')' if a else str(v)
    def block(selector,mode,indent=''):
        return indent+selector+' {\n'+indent+'  color-scheme: '+mode+';\n'+''.join(indent+'  '+names_by_token[n]+': '+cv(values[mode][n])+';\n' for n in sorted(tokens))+indent+'}\n'
    css = '/* Generated by Frontend Intelligence; do not edit. */\n' + block(':root', modes[0])
    if len(modes) > 1:
        for mode in modes:
            css += block(':root[data-theme="' + mode + '"]', mode)
        css += '@media (prefers-color-scheme: dark) {\n'
        css += block(':root:not([data-theme]), :root[data-theme="system"]', 'dark', '  ') + '}\n'
    for cls,m in sorted(utilities.items()):css+='.'+cls+' { '+ ' '.join(p+': var('+names_by_token[n]+');' for p,n in sorted(m.items()))+' }\n'
    return {'theme_policy':policy,'contract_id':digest(c),'checks':checks,'resolved':resolved,'css':css,'vars':{names_by_token[n]:n for n in tokens},'verdict':'FAIL' if any(r['status']=='FAIL' for r in checks) else 'PASS'}
