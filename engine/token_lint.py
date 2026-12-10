"""Bounded static lint: syntax-aware CSS, HTML and JS/TS AST. Fail closed on known gaps."""
import os,re,sys,json,subprocess,hashlib,datetime
from pathlib import Path, PurePosixPath
from html.parser import HTMLParser
import tinycss2 as css
from tokens import property_types,tier
from visual import req,digest,fields
JS={'.js','.jsx','.ts','.tsx','.mjs','.cjs','.mts','.cts'}
CSS={'.css'}
UNSUPPORTED={'.scss','.sass','.less','.styl','.vue','.svelte','.astro','.dart','.swift','.kt','.kts','.java','.m','.mm','.xaml','.axaml','.mdx','.qml'}
HTML={'.html','.htm','.svg'}
SKIP={'.git','node_modules','.next','.nuxt','.svelte-kit','.expo','.dart_tool','.gradle','.idea','__pycache__','vendor','dist','build','coverage','storybook-static','Pods','.venv','venv'}
PARTIAL_COVERAGE_RULES={'UNKNOWN_TOKEN','UNBOUND_DESIGN_UTILITY','UNREGISTERED_BREAKPOINT','UNREGISTERED_CUSTOM_PROPERTY','GENERATED_TOKEN_DRIFT','MISSING_GENERATED_TOKENS'}
STRUCT={'auto','none','inherit','initial','unset','revert','revert-layer','normal','min-content','max-content','fit-content','stretch','content','transparent','currentcolor','solid','dashed','dotted','double','groove','ridge','inset','outset','hidden','thin','medium','thick','repeat','no-repeat','cover','contain','center','left','right','top','bottom','start','end','all','infinite','forwards','backwards','both','running','paused','alternate','alternate-reverse','reverse','step-start','step-end','auto-fit','auto-fill'}
COLOR_SYSTEM={'canvas','canvastext','linktext','visitedtext','activetext','buttonface','buttontext','buttonborder','field','fieldtext','highlight','highlighttext','graytext','mark','marktext','accentcolor','accentcolortext','selecteditem','selecteditemtext'}
LAYOUT={'width','height','min-width','max-width','min-height','max-height','inline-size','block-size','min-inline-size','max-inline-size','min-block-size','max-block-size','flex-basis','grid-template-columns','grid-template-rows','grid-auto-columns','grid-auto-rows','top','left','bottom','right','inset','inset-inline','inset-block','background-position','background-size','object-position','translate','transform'}
CLASS_VIS=re.compile(r'^(?:!?-)?(?:bg|text|font|leading|tracking|p[trblxyse]?|m[trblxyse]?|gap(?:-[xy])?|space-[xy]|rounded(?:-[trblse]{1,2})?|shadow|ring(?:-offset)?|outline|border(?:-[trblxyse])?|divide(?:-[xy])?|w|min-w|max-w|h|min-h|max-h|size|opacity|z|duration|delay|ease|stroke|fill|decoration|underline-offset|from|via|to|blur|brightness|contrast|saturate|backdrop|inset(?:-[xyse])?|top|bottom|left|right|basis|translate-[xy]|scale|rotate|animate|transition|accent|caret|indent|scroll-[mp][trblxyse]?|columns|grid-cols|grid-rows)-')
STRUCT_CLASS=re.compile(r'^(?:block|inline|inline-block|flex|inline-flex|grid|hidden|contents|relative|absolute|fixed|sticky|static|sr-only|not-sr-only|group|peer|container|isolate|truncate|antialiased|list-none|underline|no-underline|whitespace-[\w-]+|overflow-[\w-]+|items-[\w-]+|justify-[\w-]+|self-[\w-]+|flex-(?:row|col|wrap|nowrap|1|auto|none|grow|shrink)(?:-reverse)?|grow(?:-0)?|shrink(?:-0)?|grid-cols-\d+|grid-rows-\d+|col-span-\d+|row-span-\d+|w-(?:full|auto|min|max|fit|screen)|h-(?:full|auto|min|max|fit|screen)|(?:p[trblxyse]?|m[trblxyse]?|gap|space-[xy]|top|bottom|left|right|inset|rounded|border|ring|outline)-0|(?:bg|text|border|fill|stroke)-transparent|(?:text|fill|stroke|border)-current|text-(?:left|right|center|justify|start|end|wrap|nowrap|balance|pretty|ellipsis|clip)|font-inherit|object-[\w-]+|pointer-events-[\w-]+|select-[\w-]+|transition-none)$')

def kebab(p):
    if p.startswith('--'):return p
    return re.sub(r'[A-Z]',lambda m:'-'+m[0].lower(),p).lower()

def get_prop(p):
    p=kebab(p);p={'bgcolor':'background-color','text-color':'color','text-decoration-line':'text-decoration-line','tint-color':'color','background-tint':'background-color','shadow-color':'color','shadow-radius':'border-radius','shadow-opacity':'opacity','elevation':'z-index','border-top-left-radius':'border-top-left-radius','icon-size':'size'}.get(p,p)
    return p

class Linter:
    def __init__(self,contract,compiled,partial_contract=False):self.c=contract;self.compiled=compiled;self.partial_contract=partial_contract;self.issues=[];self.graph=[];self.class_uses=[];self.local_classes=set();self.forced=False;self.root=None;self.declared_css_variables=set();self.referenced_css_variables=set();self.tailwind_theme_blocks=0
    def local_reference(self,path,value,extensions):
        if self.root is None or not value or re.search(r'[:?#\\\x00]',value) or value.startswith('/'):return False
        candidate=self.root/Path(path).parent/value
        try:
            resolved=candidate.resolve();rel=resolved.relative_to(self.root)
            if any(part in SKIP for part in rel.parts) or resolved.suffix.lower() not in extensions or not resolved.is_file():return False
            # Reject symlinks, including ones encountered before a '..'.
            cur=self.root
            for part in (Path(path).parent/Path(value)).parts:
                cur=cur/part
                if cur.is_symlink():return False
            return True
        except (ValueError,OSError):return False
    def issue(self,path,line,rule,prop,value,status='FAIL'):
        if self.partial_contract and rule in PARTIAL_COVERAGE_RULES:status='UNVERIFIED'
        value=str(value).strip(); key={'path':path,'rule':rule,'property':prop,'value':value}
        self.issues.append({**key,'line':line,'status':status,'fingerprint':digest(key)})
    def check_value(self,path,line,p,v,js=False,forced=False):
        p=get_prop(p);v=str(v).strip();types=property_types(p)
        if p.startswith('--'):
            self.declared_css_variables.add(p)
            if p in self.compiled['vars']:
                self.issue(path,line,'TOKEN_OVERRIDE',p,v);return
            # No local aliases: otherwise literals could be laundered into unknown properties.
            self.issue(path,line,'UNREGISTERED_CUSTOM_PROPERTY',p,v);return
        if p=='color-scheme' and v not in {'inherit','unset','normal'}:
            self.issue(path,line,'THEME_OVERRIDE',p,v);return
        if p=='forced-color-adjust' and v!='auto':
            self.issue(path,line,'FORCED_COLORS_REVIEW',p,v,'UNVERIFIED');return
        if types is None:
            # Surface unsupported design-bearing properties instead of silently passing them.
            if re.match(r'^(?:font-|text-stroke|text-fill|color-|shadow-|border-image|background-|mask-|outline-|stroke-|fill-|scrollbar-|animation-|transition-|backdrop-|filter-|box-shadow|text-shadow|(?:margin|padding|gap|inset|border-radius)-)',p) and p not in {'font-style','font-synthesis','font-kerning','font-optical-sizing','font-variant','text-decoration-line','background-repeat','background-attachment','background-origin','background-clip','outline-style','border-image-repeat','stroke-linecap','stroke-linejoin','fill-rule','stroke-miterlimit','scrollbar-width','animation-name','animation-direction','animation-fill-mode','animation-play-state','transition-property','border-collapse','border-style','border-top-style','border-right-style','border-bottom-style','border-left-style'}:
                self.issue(path,line,'UNSUPPORTED_DESIGN_PROPERTY',p,v,'UNVERIFIED')
            return
        if p=='content':return
        parts=css.parse_component_value_list(v,skip_comments=True)
        emitted=set()
        def bad(rule='RAW_DESIGN_VALUE',value=v,status='FAIL'):
            key=(rule,value,status)
            if key not in emitted:self.issue(path,line,rule,p,value,status);emitted.add(key)
        def walk(parts,math=False,gradient=False):
            for i,t in enumerate(parts):
                k=t.type
                if k=='whitespace':continue
                if k=='error':bad('CSS_VALUE_PARSE','invalid '+v,'UNVERIFIED');continue
                if k=='function':
                    f=t.lower_name;a=t.arguments
                    if f=='var':
                        clean=[x for x in a if x.type!='whitespace']; name=clean[0].value if clean and clean[0].type=='ident' else None
                        if name:self.referenced_css_variables.add(name)
                        n=self.compiled['vars'].get(name)
                        if not n:bad('UNKNOWN_TOKEN',v)
                        elif tier(n)=='primitive':bad('PRIMITIVE_BYPASS',v)
                        elif self.c['tokens'][n]['type'] not in types:bad('TOKEN_TYPE_MISMATCH',v)
                        if len(clean)>1:
                            if clean[1].type!='literal' or clean[1].value!=',':bad('CSS_VALUE_PARSE',v,'UNVERIFIED')
                            else:walk(clean[2:],math,gradient)
                        continue
                    if f in {'calc','min','max','clamp','minmax','fit-content','repeat'}:walk(a,True,gradient);continue
                    if f in {'linear-gradient','radial-gradient','conic-gradient','repeating-linear-gradient','repeating-radial-gradient'}:walk(a,False,True);continue
                    if f in {'translate','translatex','translatey','translate3d','scale','scalex','scaley','rotate','rotatex','rotatey','blur','drop-shadow'}:walk(a,f.startswith('scale'),False);continue
                    if f in {'rgb','rgba','hsl','hsla','hwb','lab','lch','oklab','oklch','color','color-mix','light-dark','cubic-bezier','steps'}:bad('RAW_OR_UNAPPROVED_FUNCTION',v);continue
                    if f=='url' and p in {'background','background-image'}:
                        if 'data:' in css.serialize(a).lower():bad('INLINE_ASSET_UNVERIFIED',v,'UNVERIFIED')
                        continue
                    bad('UNSUPPORTED_VALUE_FUNCTION',v,'UNVERIFIED');continue
                if k=='url' and p in {'background','background-image'}:
                    if t.value.lower().startswith('data:'):bad('INLINE_ASSET_UNVERIFIED',v,'UNVERIFIED')
                    continue
                if k=='hash' or k=='string':bad();continue
                if k=='number':
                    if t.value==0 and p not in {'font-size','font-weight','line-height'}:continue
                    if p in {'opacity','fill-opacity','stroke-opacity'} and t.value in {0,1}:continue
                    if p=='flex' and t.value>=0:continue
                    if math and p in LAYOUT:continue
                    bad();continue
                if k=='dimension':
                    unit=t.lower_unit
                    if t.value==0 and p not in {'font-size','font-weight','line-height'}:continue
                    if p in LAYOUT and unit in {'fr','vw','vh','vmin','vmax','svw','svh','dvw','dvh','lvw','lvh','cqw','cqh','cqi','cqb'}:continue
                    if gradient and unit in {'deg','turn','rad'}:continue
                    bad();continue
                if k=='percentage':
                    if p in LAYOUT or gradient:continue
                    bad();continue
                if k=='ident':
                    low=t.lower_value
                    if forced and low in COLOR_SYSTEM and 'color' in types:continue
                    if low in STRUCT:
                        if (p in {'font-family','font-size','font-weight','line-height','letter-spacing','word-spacing'} and low not in {'inherit','initial','unset','revert','revert-layer'}) or (low in {'thin','medium','thick'}):bad()
                        continue
                    if gradient and low in {'to','at','circle','ellipse','closest-side','farthest-side','closest-corner','farthest-corner'}:continue
                    if p in {'transition','animation'} and low not in {'ease','linear','ease-in','ease-out','ease-in-out'}:
                        # Transition property names and animation identifiers are structural, but timing keywords are not.
                        continue
                    bad();continue
                if k=='literal' and t.value in {',','/','+','-','*'}:continue
                if k=='() block':walk(t.content,math,gradient);continue
                bad('UNSUPPORTED_VALUE_SYNTAX',v,'UNVERIFIED')
        if not parts:bad('EMPTY_VALUE',v,'UNVERIFIED')
        else:walk(parts)
    def scan_css(self,path,source,offset=0,declarations=False):
        def rules(nodes,forced=False):
            for n in nodes:
                ln=offset+n.source_line
                if n.type=='error':self.issue(path,ln,'CSS_PARSE','css',n.message,'UNVERIFIED')
                elif n.type=='declaration':self.check_value(path,ln,n.lower_name,css.serialize(n.value),forced=forced)
                elif n.type=='qualified-rule':
                    selector=css.serialize(n.prelude)
                    classes=set(re.findall(r'\.([a-zA-Z_][\w-]*)',selector));self.local_classes.update(classes)
                    for cls in classes&set(self.c['utilities']):self.issue(path,ln,'REGISTERED_UTILITY_OVERRIDE','selector',cls)
                    rules(css.parse_blocks_contents(n.content,skip_comments=True,skip_whitespace=True),forced)
                elif n.type=='at-rule':
                    a=n.lower_at_keyword;pre=css.serialize(n.prelude)
                    if a in {'media','container'}:
                        for value in re.findall(r'(?<![\w-])(?:\d+(?:\.\d+)?|\.\d+)(?:px|rem|em)\b',pre):
                            if value not in self.c['breakpoints'].values():self.issue(path,ln,'UNREGISTERED_BREAKPOINT',a,value)
                    elif a=='import':
                        parts=[t for t in n.prelude if t.type!='whitespace'];v=parts[0].value if parts and parts[0].type in {'string','url'} else ''
                        if not self.local_reference(path,v,CSS):self.issue(path,ln,'AT_RULE_REVIEW',a,pre,'UNVERIFIED')
                    elif a=='font-face':
                        self.font_face(path,ln,n);continue
                    elif a=='theme':
                        # Tailwind 4 permits wildcard custom properties that generic CSS parsers reject.
                        # This block needs its own mapping; a generic CSS_PARSE would be misleading.
                        if n.content is not None:
                            for name in re.findall(r'(?<![\w-])(--[A-Za-z_][A-Za-z0-9_-]*)\s*:',css.serialize(n.content)):
                                self.declared_css_variables.add(name)
                        self.issue(path,ln,'TAILWIND_THEME_REVIEW',a,pre,'UNVERIFIED')
                        self.tailwind_theme_blocks+=1
                        continue
                    elif a in {'tailwind','apply','config','plugin','custom-media','custom-variant','property','supports','scope'}:
                        # @font-face is a central asset definition: font family literals elsewhere are not silently approved.
                        self.issue(path,ln,'AT_RULE_REVIEW',a,pre,'UNVERIFIED')
                    if n.content is not None:rules(css.parse_blocks_contents(n.content,skip_comments=True,skip_whitespace=True),forced or (a=='media' and bool(re.search(r'\(\s*forced-colors\s*:\s*active\s*\)',pre))))
        parser=css.parse_blocks_contents if declarations else css.parse_stylesheet
        rules(parser(source,skip_comments=True,skip_whitespace=True))
    def font_face(self,path,line,node):
        # Asset metadata is not component typography. Only explicitly registered font CSS files may declare it.
        allowed=self.c.get('font_faces',{}).get(path)
        if not allowed or node.content is None:
            self.issue(path,line,'FONT_ASSET_REVIEW','font-face','unregistered font asset CSS','UNVERIFIED');return
        families={str(self.c['tokens'][n]['value']).split(',')[0].strip().strip('\"').casefold() for n in allowed}
        seen=set();valid=True
        for d in css.parse_declaration_list(node.content,skip_comments=True,skip_whitespace=True):
            if d.type!='declaration' or d.lower_name in seen:valid=False;continue
            p=d.lower_name;seen.add(p);v=css.serialize(d.value).strip();parts=[t for t in d.value if t.type not in {'whitespace','comment'}]
            if p=='font-family':valid=valid and v.strip('\"\'').casefold() in families
            elif p=='src':
                urls=[]
                for t in parts:
                    if t.type=='url':urls.append(t.value)
                    elif t.type=='function' and t.lower_name=='url':
                        arg=[a for a in t.arguments if a.type!='whitespace'];urls.append(arg[0].value if len(arg)==1 and arg[0].type=='string' else '')
                    elif t.type=='function' and t.lower_name in {'format','tech'}:pass
                    elif t.type=='literal' and t.value==',':pass
                    else:valid=False
                valid=valid and bool(urls) and all(self.local_reference(path,u,{'.woff','.woff2','.ttf','.otf'}) for u in urls)
            elif p=='font-weight':
                nums=v.split();valid=valid and (v in {'normal','bold'} or (1<=len(nums)<=2 and all(x.isdigit() and 1<=int(x)<=1000 for x in nums) and (len(nums)==1 or int(nums[0])<=int(nums[1]))))
            elif p in {'font-style','font-display','font-stretch','unicode-range'}:pass
            else:valid=False
        if not valid or not {'font-family','src'}<=seen:self.issue(path,line,'FONT_ASSET_REVIEW','font-face','invalid or external font metadata','UNVERIFIED')
    def classes(self,path,line,v):self.class_uses.append((path,line,v))
    def finish_classes(self):
        for path,line,v in self.class_uses:
            # Split spaces outside brackets; Tailwind encodes spaces with underscores.
            for full in v.split():
                cls=re.split(r':(?![^\[]*\])',full)[-1].lstrip('!')
                if cls in self.c['utilities'] and full==cls:continue
                if STRUCT_CLASS.fullmatch(cls) and '[' not in cls:continue
                if cls.startswith('[') or '[' in cls:
                    self.issue(path,line,'ARBITRARY_UTILITY','class',full);continue
                if CLASS_VIS.match(cls) or re.fullmatch(r'(?:border|rounded|shadow|ring|outline|transition|animate|blur|italic|font-bold|font-medium|font-normal)',cls):
                    self.issue(path,line,'UNBOUND_DESIGN_UTILITY','class',full);continue
                if cls in self.local_classes and full==cls:continue
                self.issue(path,line,'UNKNOWN_CLASS','class',full,'UNVERIFIED')
    def scan_html(self,path,source):
        owner=self
        class Parser(HTMLParser):
            def __init__(self):super().__init__(convert_charrefs=True);self.kind=None;self.buf='';self.start=0
            def handle_starttag(self,tag,attrs):
                ln=self.getpos()[0];a=dict(attrs)
                if tag in {'style','script'}:
                    self.kind=tag;self.buf='';self.start=ln-1
                    if tag=='script' and a.get('src') and not owner.local_reference(path,a['src'],JS):owner.issue(path,ln,'EXTERNAL_SCRIPT_REVIEW','script',a['src'],'UNVERIFIED')
                if tag=='link' and a.get('rel')=='stylesheet' and not owner.local_reference(path,a.get('href',''),CSS):owner.issue(path,ln,'EXTERNAL_CSS_REVIEW','link',a.get('href',''),'UNVERIFIED')
                for k,v in attrs:
                    if v is None:continue
                    if k=='style':
                        for d in css.parse_declaration_list(v,skip_comments=True,skip_whitespace=True):
                            if d.type=='declaration':owner.check_value(path,ln,d.lower_name,css.serialize(d.value))
                            else:owner.issue(path,ln,'CSS_PARSE','style',v,'UNVERIFIED')
                    elif k=='class':owner.classes(path,ln,v)
                    elif k in {'fill','stroke','stroke-width','stop-color','color','bgcolor','font-size','font-family','font-weight','opacity','fill-opacity','stroke-opacity'}:owner.check_value(path,ln,k,v)
                    elif k.startswith('on'):owner.issue(path,ln,'INLINE_HANDLER_REVIEW',k,v,'UNVERIFIED')
            def handle_data(self,d):
                if self.kind:self.buf+=d
            def handle_endtag(self,tag):
                if tag==self.kind:
                    if self.kind=='style':owner.scan_css(path,self.buf,self.start)
                    elif self.buf.strip():owner.issue(path,self.start+1,'INLINE_SCRIPT_REVIEW','script','inline script (extract to JS for analysis)','UNVERIFIED')
                    self.kind=None
        p=Parser();p.feed(source);p.close()
        if p.kind:self.issue(path,p.start+1,'UNCLOSED_HTML',p.kind,'unclosed','UNVERIFIED')
    def scan_ast(self,items,node_path=None):
        if not items:return
        env=dict(os.environ)
        if node_path:env['NODE_PATH']=node_path
        try:
            proc=subprocess.run(['node',str(Path(__file__).with_name('typescript_ast.cjs'))],input=json.dumps(items),text=True,capture_output=True,timeout=60,env=env,check=True)
            result=json.loads(proc.stdout)
            req(len(result)==len(items) and [x['path'] for x in result]==[x['path'] for x in items],'incomplete AST result')
        except (OSError,ValueError,subprocess.SubprocessError) as e:
            for item in items:self.issue(item['path'],1,'AST_UNAVAILABLE','source','TypeScript compiler API unavailable or parser failed','UNVERIFIED')
            return
        for x in result:
            path=x['path'];self.graph.append({k:x[k] for k in ('path','imports','components')})
            for e in x['entries']:
                k,p,v,l=e['kind'],e['property'],e['value'],e['line'];prop=get_prop(p)
                if k=='css':self.scan_css(path,v,l-1,declarations=True)
                elif k=='class':self.classes(path,l,v)
                elif k=='unresolved':self.issue(path,l,'DYNAMIC_STYLE_REVIEW',p,v,'UNVERIFIED')
                elif k in {'dynamic-property','dynamic-jsx'}:
                    if property_types(prop) is not None or prop.startswith('--') or prop in {'color-scheme','forced-color-adjust'} or re.match(r'^(?:font-|background-|border-|text-|mask-|shadow-|outline-|animation-|transition-)',prop):
                        if k=='dynamic-jsx' and prop in {'width','height','size'}: # Still require review: can be semantic size prop or raw dimension.
                            pass
                        self.issue(path,l,'DYNAMIC_VALUE_REVIEW',prop,v,'UNVERIFIED')
                elif k in {'property','jsx-property'}:
                    if k=='jsx-property' and prop=='size' and v in {'small','medium','large','sm','md','lg','xs','xl'}:continue
                    self.check_value(path,l,prop,v,js=True)

def project_files(root):
    for base,dirs,files in os.walk(root,followlinks=False):
        dirs.sort();files.sort()
        for d in dirs[:]:
            p=Path(base)/d
            if d in SKIP:dirs.remove(d)
            elif p.is_symlink():dirs.remove(d);yield p,'symlink'
        for f in files:
            p=Path(base)/f
            if p.is_symlink():yield p,'symlink'
            elif p.suffix.lower() in JS|CSS|UNSUPPORTED|HTML:yield p,'source'
            elif p.suffix.lower() in {'.woff','.woff2','.ttf','.otf'}:yield p,'font-asset'
            elif p.name in {'package.json','package-lock.json','pnpm-lock.yaml','yarn.lock','bun.lock','tsconfig.json'}:yield p,'metadata'

def bounded_roots(root,values,label):
    if values is None:return ()
    req(isinstance(values,list) and values and len(values)<=32 and all(isinstance(v,str) and v for v in values),'invalid '+label)
    paths=[]
    for value in values:
        rel=PurePosixPath(value);req(not rel.is_absolute() and '..' not in rel.parts and '\\' not in value and rel.parts,'invalid '+label+' path')
        current=root
        for part in rel.parts:
            current=current/part;req(not current.is_symlink(),'symlink in '+label)
        req(current.is_dir() and current.resolve().is_relative_to(root),'missing/outside '+label+' path')
        paths.append(rel.as_posix().rstrip('/')+'/')
    req(len(set(paths))==len(paths),'duplicate '+label)
    return tuple(paths)

def scan_project(root,contract,compiled,node_path=None,source_roots=None,exclude_roots=None,partial_contract=False):
    root=Path(root).resolve();req(root.is_dir(),'project root missing')
    included=bounded_roots(root,source_roots,'source root');excluded=bounded_roots(root,exclude_roots,'exclude root')
    l=Linter(contract,compiled,partial_contract);l.root=root;hashes={};items=[];scanned=[];excluded_paths=[]
    expected=contract['generated_css'];found=False
    for p,kind in project_files(root):
        rel=p.relative_to(root).as_posix()
        if rel!=expected and ((included and not any(rel.startswith(x) for x in included)) or any(rel.startswith(x) for x in excluded)):
            excluded_paths.append(rel)
            continue
        if kind=='symlink':l.issue(rel,1,'SYMLINK_REVIEW','source','symlink not followed','UNVERIFIED');continue
        if not p.is_file() or p.stat().st_size>2_000_000:l.issue(rel,1,'SOURCE_UNREADABLE','source','nonregular/oversized file','UNVERIFIED');continue
        try:
            raw=p.read_bytes();hashes[rel]=hashlib.sha256(raw).hexdigest()
            if kind=='font-asset':continue
            s=raw.decode('utf-8')
        except (OSError,UnicodeError):l.issue(rel,1,'SOURCE_UNREADABLE','source','cannot read UTF-8','UNVERIFIED');continue
        if kind=='metadata':continue
        if rel==expected:
            found=True
            if s!=compiled['css']:l.issue(rel,1,'GENERATED_TOKEN_DRIFT','css','generated CSS differs from contract')
            continue
        suffix=p.suffix.lower();scanned.append(rel)
        if suffix in JS:
            if re.search(r'(?:tailwind|postcss|uno|windi)\.config\.',p.name):l.issue(rel,1,'STYLE_TOOLCHAIN_REVIEW','configuration','external utility/preprocessor mapping not verified','UNVERIFIED')
            items.append({'path':rel,'source':s})
        elif suffix in CSS:l.scan_css(rel,s)
        elif suffix in HTML:l.scan_html(rel,s)
        else:
            l.issue(rel,1,'UNSUPPORTED_LANGUAGE','source',suffix+' requires platform/preprocessor adapter','UNVERIFIED')
            # Additional candidates from known syntaxes, never a successful native/preprocessor audit.
            if suffix in {'.vue','.svelte','.astro'}:
                for block in re.finditer(r'<style(?:\s[^>]*)?>(.*?)</style\s*>',s,re.S|re.I):
                    l.scan_css(rel,block.group(1),s.count('\n',0,block.start(1)))
                for block in re.finditer(r'<script(?:\s[^>]*)?>(.*?)</script\s*>',s,re.S|re.I):
                    # Prefix lines to retain source location; TS parser is used as a candidate scanner only.
                    items.append({'path':rel+'#script.ts','source':'\n'*s.count('\n',0,block.start(1))+block.group(1)})
            elif suffix in {'.scss','.sass','.less','.styl'}:
                if suffix in {'.scss','.less'}:l.scan_css(rel,s)
            elif suffix in {'.dart','.swift','.kt','.kts','.java'}:
                patterns={'.dart':r'\b(?:Color\(0x[0-9a-fA-F]+|Colors\.[a-zA-Z]+|fontSize\s*:\s*\d+(?:\.\d+)?|fontWeight\s*:\s*FontWeight\.\w+|fontFamily\s*:\s*[\"\'][^\"\']+|EdgeInsets\.(?:all|symmetric)\(\s*\d+|BorderRadius\.circular\(\s*\d+)', '.swift':r'\.(?:foregroundColor|foregroundStyle)\(\s*\.\w+|\.system\(\s*size:\s*\d+|\.(?:padding|cornerRadius)\(\s*\d+', '.kt':r'\bColor\(0x[0-9A-Fa-f]+|\b\d+(?:\.\d+)?\.(?:dp|sp)\b|\bFontWeight\.\w+'}
                pattern=patterns.get(suffix,patterns.get('.kt') if suffix=='.kts' else None)
                if pattern:
                    for n,line in enumerate(s.splitlines(),1):
                        for match in re.finditer(pattern,line):l.issue(rel,n,'NATIVE_LITERAL_CANDIDATE','native',match.group(0),'UNVERIFIED')
    for font_path in contract.get('font_faces',{}):
        if font_path not in scanned:l.issue(font_path,1,'FONT_ASSET_REVIEW','font-face','registered font CSS missing/unscanned','UNVERIFIED')
    if not found:l.issue(expected,1,'MISSING_GENERATED_TOKENS','css','expected generated CSS missing')
    if not scanned:l.issue('.',1,'EMPTY_SCAN','source','no UI source files','UNVERIFIED')
    # Batch AST so a large repository cannot create unbounded process input.
    batch=[];size=0
    for item in items:
        if size+len(item['source'])>2_000_000 and batch:l.scan_ast(batch,node_path);batch=[];size=0
        batch.append(item);size+=len(item['source'])
    l.scan_ast(batch,node_path);l.finish_classes()
    return {'issues':l.issues,'files':scanned,'snapshot':digest(hashes),'graph':l.graph,'declared_css_variables':sorted(l.declared_css_variables),'referenced_css_variables':sorted(l.referenced_css_variables),'tailwind_theme_blocks':l.tailwind_theme_blocks,'excluded_directory_names':sorted(SKIP),'source_roots':list(included),'exclude_roots':list(excluded),'excluded_paths':excluded_paths}

def apply_exceptions(issues,policy,contract_id,today=None):
    if policy is None:return issues,[]
    fields(policy,{'schema','contract_id','exceptions'});req(policy['schema']=='fi.exceptions' and policy['contract_id']==contract_id,'exception policy contract mismatch');req(isinstance(policy['exceptions'],list),'exceptions must be list')
    today=today or datetime.date.today();entries={}
    for e in policy['exceptions']:
        fields(e,{'fingerprint','reason','owner','approved_by','ticket','expires','max_occurrences'})
        f=e['fingerprint'];req(isinstance(f,str) and re.fullmatch('[a-f0-9]{64}',f) and f not in entries,'invalid/duplicate exception fingerprint')
        req(all(isinstance(e[k],str) and e[k].strip() for k in ('owner','approved_by','ticket')) and e['owner']!=e['approved_by'] and isinstance(e['reason'],str) and len(e['reason'].strip())>=20,'exception needs distinct approver, ticket and reason')
        expiry=datetime.date.fromisoformat(e['expires']);req(today<=expiry<=today+datetime.timedelta(days=90),'expired or >90-day exception')
        req(type(e['max_occurrences']) is int and 1<=e['max_occurrences']<=50,'invalid exception count');entries[f]=e
    counts={};active=[];waived=[]
    for i in issues:
        f=i['fingerprint'];e=entries.get(f);counts[f]=counts.get(f,0)+1
        # Never waive missing coverage, unverified code, contract integrity or unknown token references.
        if e and i['rule'] in {'RAW_DESIGN_VALUE','ARBITRARY_UTILITY','UNBOUND_DESIGN_UTILITY','UNREGISTERED_BREAKPOINT'} and counts[f]<=e['max_occurrences']:waived.append({**i,'exception':e})
        else:active.append(i)
    req(set(entries)<=set(counts),'unused/stale exception')
    return active,waived
