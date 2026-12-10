import copy,datetime,json,os,subprocess,tempfile,unittest,shutil
from pathlib import Path
from tokens import compile_contract,contrast,varname
from token_lint import Linter,scan_project,apply_exceptions
from token_audit import check,story_matrix
from theme import validate_theme_map,observed_colors
from visual import strict_json
ROOT=Path(__file__).resolve().parents[1];FIX=ROOT/'fixtures/tokens';BASE=strict_json(FIX/'contract.json')
NODE_PATH=os.environ.get('FI_TYPESCRIPT_NODE_PATH') or os.environ.get('NODE_PATH')
def contract():return copy.deepcopy(BASE)
def lint(source,kind='css'):
    c=contract();l=Linter(c,compile_contract(c))
    if kind=='html':l.scan_html('src/a.html',source)
    else:l.scan_css('src/a.css',source)
    l.finish_classes();return l.issues
def rules(source,kind='css'):return {i['rule'] for i in lint(source,kind)}
class TokenTests(unittest.TestCase):
    def test_valid(self):self.assertEqual(compile_contract(contract())['verdict'],'PASS')
    def test_contrast_black_white(self):self.assertAlmostEqual(contrast('#000000','#FFFFFF'),21)
    def test_contrast_identical(self):self.assertEqual(contrast('#FFFFFF','#FFFFFF'),1)
    def test_low_contrast_dark(self):
        c=contract();c['themes']['dark']['semantic.color.text']='{primitive.color.night}';v=compile_contract(c);self.assertEqual(v['verdict'],'FAIL');self.assertTrue(any(x['pair']=='body' and x['mode']=='dark' and x['status']=='FAIL' for x in v['checks']))
    def test_unrounded_threshold(self):
        # #777777 on white is 4.478... and must not be rounded to 4.5 for acceptance.
        self.assertLess(contrast('#777777','#FFFFFF'),4.5)
    def test_missing_dark(self):
        c=contract();del c['themes']['dark'];self.assertRaises(ValueError,compile_contract,c)
    def test_missing_theme_role(self):
        c=contract();del c['themes']['dark']['semantic.color.text'];self.assertRaises(ValueError,compile_contract,c)
    def test_extra_theme_role(self):
        c=contract();c['themes']['dark']['semantic.color.other']='{primitive.color.white}';self.assertRaises(ValueError,compile_contract,c)
    def test_theme_noncolor_override(self):
        c=contract();c['themes']['dark']['semantic.font-weight.body']='{primitive.weight.medium}';c['themes']['light']['semantic.font-weight.body']='{primitive.weight.regular}';self.assertEqual(compile_contract(c)['resolved']['dark']['semantic.font-weight.body'],600)
    def test_theme_noncolor_parity(self):
        c=contract();c['themes']['dark']['semantic.font-weight.body']='{primitive.weight.medium}';self.assertRaises(ValueError,compile_contract,c)
    def test_semantic_literal(self):
        c=contract();c['tokens']['semantic.color.text']['value']='#000000';self.assertRaises(ValueError,compile_contract,c)
    def test_type_mismatch(self):
        c=contract();c['tokens']['semantic.color.text']['value']='{primitive.weight.medium}';self.assertRaises(ValueError,compile_contract,c)
    def test_alias_missing(self):
        c=contract();c['tokens']['semantic.color.text']['value']='{primitive.color.unknown}';self.assertRaises(ValueError,compile_contract,c)
    def test_base_cycle_even_if_overridden(self):
        c=contract();c['tokens']['semantic.color.text']['value']='{semantic.color.text-muted}';c['tokens']['semantic.color.text-muted']['value']='{semantic.color.text}';self.assertRaises(ValueError,compile_contract,c)
    def test_theme_cycle(self):
        c=contract();c['themes']['dark']['semantic.color.text']='{semantic.color.text-muted}';c['themes']['dark']['semantic.color.text-muted']='{semantic.color.text}';self.assertRaises(ValueError,compile_contract,c)
    def test_upward_alias(self):
        c=contract();c['tokens']['primitive.color.forest']['value']='{semantic.color.action}';self.assertRaises(ValueError,compile_contract,c)
    def test_collision(self):
        c=contract();c['tokens']['primitive.font-size.label']={'type':'dimension','value':'1rem'};c['tokens']['primitive.font.size-label']={'type':'dimension','value':'1rem'};self.assertRaises(ValueError,compile_contract,c)
    def test_css_injection(self):
        c=contract();c['tokens']['primitive.font.ui']['value']='Arial; } body { color: red';self.assertRaises(ValueError,compile_contract,c)
    def test_theme_raw(self):
        c=contract();c['themes']['light']['semantic.color.text']='#000000';self.assertRaises(ValueError,compile_contract,c)
    def test_missing_required_pair(self):
        c=contract();c['contrast_pairs']=[p for p in c['contrast_pairs'] if p['id']!='body'];self.assertRaises(ValueError,compile_contract,c)
    def test_decorative_exemption_cannot_remove_core_pair(self):
        c=contract();c['contrast_pairs']=[p for p in c['contrast_pairs'] if p['id']!='danger'];c['color_exemptions']['semantic.color.danger']='Decorative only (not actually true)';self.assertRaises(ValueError,compile_contract,c)
    def test_pair_roles_uncovered(self):
        c=contract();c['tokens']['semantic.color.extra']={'type':'color','value':'{primitive.color.ink}'}
        for m in c['themes'].values():m['semantic.color.extra']='{primitive.color.ink}'
        self.assertRaises(ValueError,compile_contract,c)
    def test_bad_utility(self):
        c=contract();c['utilities']['fi-bad']={'color':'primitive.color.white'};self.assertRaises(ValueError,compile_contract,c)
    def test_existing_css_names(self):
        c=contract();c['css_variables']={'semantic.color.text':'--foreground'};v=compile_contract(c);self.assertEqual(v['vars']['--foreground'],'semantic.color.text');self.assertIn('--foreground:',v['css'])
    def test_existing_css_names_collision(self):
        c=contract();c['css_variables']={'semantic.color.text':'--same','semantic.color.surface':'--same'};self.assertRaises(ValueError,compile_contract,c)
    def test_registered_existing_utility(self):
        c=contract();c['utilities']['text-foreground']={'color':'semantic.color.text'};self.assertIn('.text-foreground',compile_contract(c)['css'])
    def test_bad_css_path(self):
        c=contract();c['generated_css']='../outside.css';self.assertRaises(ValueError,compile_contract,c)
    def test_negative_breakpoint(self):
        c=contract();c['breakpoints']['wide']='-1rem';self.assertRaises(ValueError,compile_contract,c)
    def test_generation_modes(self):
        css=compile_contract(contract())['css'];self.assertIn(':root[data-theme="dark"]',css);self.assertIn('prefers-color-scheme: dark',css);self.assertIn('.fi-label {',css)
    def test_generation_deterministic(self):self.assertEqual(compile_contract(contract())['css'],compile_contract(contract())['css'])
class CssTests(unittest.TestCase):
    def test_all_raw_colors(self):
        for value in ('#fff','#aabbccdd','red','rgb(0 0 0 / 80%)','hsl(0 0% 50%)','oklch(50% 0.1 40)','color(display-p3 1 0 0)','light-dark(white,black)'):
            with self.subTest(value=value):self.assertTrue(lint('.a { color: '+value+' }'))
    def test_all_visual_properties(self):
        for prop,val in [('font-family','Arial'),('font-size','12px'),('font-weight','600'),('line-height','1.5'),('letter-spacing','0.02em'),('gap','12px'),('padding','8px'),('margin','2rem'),('border-radius','4px'),('border-width','1px'),('box-shadow','0 4px 8px #000'),('opacity','.6'),('z-index','99'),('width','16px'),('transition-duration','150ms'),('transition-timing-function','ease'),('stroke-width','2px'),('font-variation-settings','"wght" 650')]:
            with self.subTest(prop=prop):self.assertTrue(lint('.a { '+prop+': '+val+' }'))
    def test_semantic(self):self.assertEqual(lint('.a {color:var(--fi-semantic-color-text);font-size:var(--fi-semantic-font-size-body)}'),[])
    def test_structural(self):self.assertEqual(lint('.a {width:100%;height:auto;flex:1;grid-template-columns:repeat(3,1fr);padding:0;gap:0;opacity:0;}'),[])
    def test_fallback_raw(self):self.assertIn('RAW_DESIGN_VALUE',rules('.a {color:var(--fi-semantic-color-text, #fff)}'))
    def test_fallback_token(self):self.assertEqual(lint('.a {color:var(--fi-semantic-color-text, var(--fi-semantic-color-text-muted))}'),[])
    def test_unknown_var(self):self.assertIn('UNKNOWN_TOKEN',rules('.a {color:var(--missing)}'))
    def test_primitive_bypass(self):self.assertIn('PRIMITIVE_BYPASS',rules('.a {color:var(--fi-primitive-color-forest)}'))
    def test_wrong_token_type(self):self.assertIn('TOKEN_TYPE_MISMATCH',rules('.a {font-size:var(--fi-semantic-color-text)}'))
    def test_override(self):self.assertIn('TOKEN_OVERRIDE',rules('.a {--fi-semantic-color-text: #fff;}'))
    def test_local_alias(self):self.assertIn('UNREGISTERED_CUSTOM_PROPERTY',rules('.a {--color: #fff;color:var(--color)}'))
    def test_calc_raw(self):self.assertIn('RAW_DESIGN_VALUE',rules('.a {width:calc(100% - 13px)}'))
    def test_calc_token(self):self.assertEqual(lint('.a {width:calc(100% - var(--fi-semantic-space-small))}'),[])
    def test_gradient_raw(self):self.assertIn('RAW_DESIGN_VALUE',rules('.a {background:linear-gradient(90deg, red, var(--fi-semantic-color-text))}'))
    def test_registered_breakpoint(self):self.assertEqual(lint('@media(min-width:48rem){.a{width:100%}}'),[])
    def test_unregistered_breakpoint(self):self.assertIn('UNREGISTERED_BREAKPOINT',rules('@container (min-width:731px){.a{width:100%}}'))
    def test_forced_colors(self):self.assertEqual(lint('@media (forced-colors: active){.a{color:CanvasText}}'),[])
    def test_theme_override(self):self.assertIn('THEME_OVERRIDE',rules('.a {color-scheme:dark}'))
    def test_html_svg(self):self.assertIn('RAW_DESIGN_VALUE',rules('<svg fill="#fff" stroke-width="2"><path d="M0 0"/></svg>','html'))
    def test_html_inline_style(self):self.assertIn('RAW_DESIGN_VALUE',rules('<button style="font-size:12px">OK</button>','html'))
    def test_tailwind(self):self.assertIn('UNBOUND_DESIGN_UTILITY',rules('<div class="text-sm font-bold bg-red-500 p-4"></div>','html'))
    def test_tailwind_arbitrary(self):self.assertIn('ARBITRARY_UTILITY',rules('<div class="dark:bg-[#000] text-[13px]"></div>','html'))
    def test_registered_utility(self):self.assertEqual(lint('<button class="fi-label fi-action flex w-full">OK</button>','html'),[])
    def test_unknown_class(self):self.assertIn('UNKNOWN_CLASS',rules('<button class="unknown-class">OK</button>','html'))
    def test_utility_override(self):self.assertIn('REGISTERED_UTILITY_OVERRIDE',rules('.fi-label {font-size:var(--fi-semantic-font-size-body)}'))
    def test_comments_not_code(self):self.assertEqual(lint('/* color: #fff */ .a {width:100%}'),[])
    def test_tailwind_theme_wildcard(self):
        issues=lint('@theme { --breakpoint-*: initial; --color-primary: #123456; }')
        self.assertIn('TAILWIND_THEME_REVIEW',{i['rule'] for i in issues})
        self.assertNotIn('CSS_PARSE',{i['rule'] for i in issues})
class ProjectTests(unittest.TestCase):
    def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.c=contract();(self.root/'src').mkdir();self.css=self.root/self.c['generated_css'];self.css.write_text(compile_contract(self.c)['css']);(self.root/'src/ui.css').write_text('.button { color: var(--fi-semantic-color-text); }')
    def tearDown(self):self.tmp.cleanup()
    def run_check(self):return check(self.root,self.c,node_path=NODE_PATH)
    def test_css_project(self):self.assertEqual(self.run_check()['verdict'],'STATIC_PASS')
    def test_generated_drift(self):self.css.write_text(self.css.read_text()+'/* drift */');self.assertIn('GENERATED_TOKEN_DRIFT',{i['rule'] for i in self.run_check()['issues']})
    def test_missing_generated(self):self.css.unlink();self.assertEqual(self.run_check()['verdict'],'FAIL')
    def test_snapshot_changes(self):
        before=self.run_check()['snapshot'];(self.root/'src/ui.css').write_text('.button {color: red}');self.assertNotEqual(before,self.run_check()['snapshot'])
    def test_symlink(self):
        (self.root/'src/linked.css').symlink_to(self.css);self.assertEqual(self.run_check()['verdict'],'UNVERIFIED')
    def test_native_unverified(self):
        (self.root/'src/App.dart').write_text('TextStyle(fontSize: 14, color: Colors.red)');r=self.run_check();self.assertEqual(r['verdict'],'UNVERIFIED');self.assertIn('NATIVE_LITERAL_CANDIDATE',{x['rule'] for x in r['issues']})
    def test_vue_candidate(self):
        (self.root/'src/Foo.vue').write_text('<template/><style>.a{color:red}</style>');r=self.run_check();self.assertEqual(r['verdict'],'FAIL');self.assertIn('UNSUPPORTED_LANGUAGE',{x['rule'] for x in r['issues']})
    def test_local_import(self):
        (self.root/'src/import.css').write_text('@import "./tokens.generated.css";');self.assertEqual(self.run_check()['verdict'],'STATIC_PASS')
    def test_external_import(self):
        (self.root/'src/import.css').write_text('@import "https://example.com/style.css";');self.assertEqual(self.run_check()['verdict'],'UNVERIFIED')
    def test_registered_font_metadata(self):
        self.c['font_faces']={'src/fonts.css':['primitive.font.ui']};self.css.write_text(compile_contract(self.c)['css']);(self.root/'src/dummy.woff2').write_bytes(b'test placeholder not a font');(self.root/'src/fonts.css').write_text('@font-face {font-family: \"Arial\";src:url(\"dummy.woff2\") format(\"woff2\");font-weight:100 900;font-display:swap;}');self.assertEqual(self.run_check()['verdict'],'STATIC_PASS')
    def test_unregistered_font_metadata(self):
        (self.root/'src/fonts.css').write_text('@font-face {font-family: Arial;src:url(\"x.woff2\");}');self.assertEqual(self.run_check()['verdict'],'UNVERIFIED')
    def test_excluded_vendor(self):
        (self.root/'node_modules').mkdir();(self.root/'node_modules/v.css').write_text('.a{color:red}');self.assertEqual(self.run_check()['verdict'],'STATIC_PASS')
    def test_ast_good(self):
        (self.root/'src/Foo.tsx').write_text('export const Foo=()=> <button className="button" style={{fontWeight:"var(--fi-semantic-font-weight-body)"}}>OK</button>;');r=self.run_check();self.assertEqual(r['verdict'],'STATIC_PASS',r['issues']);self.assertTrue(r['graph'][0]['components'])
    def test_ast_bad(self):
        (self.root/'src/Foo.tsx').write_text('const Foo=()=> <button style={{fontSize:14,fontWeight:700,color:"red"}}>OK</button>;');self.assertEqual(self.run_check()['verdict'],'FAIL')
    def test_ast_dynamic(self):
        (self.root/'src/Foo.tsx').write_text('const Foo=({style}:any)=> <button style={style}>OK</button>;');self.assertEqual(self.run_check()['verdict'],'UNVERIFIED')
    def test_ast_spread(self):
        (self.root/'src/Foo.tsx').write_text('const Foo=({props}:any)=> <button {...props}>OK</button>;');self.assertEqual(self.run_check()['verdict'],'UNVERIFIED')
    def test_ast_template(self):
        (self.root/'src/Foo.ts').write_text('const Button=styled.button`color: #fff; padding: 8px;`;');r=self.run_check();self.assertEqual(r['verdict'],'FAIL');self.assertIn('RAW_DESIGN_VALUE',{i['rule'] for i in r['issues']})
    def test_ast_dynamic_template(self):
        (self.root/'src/Foo.ts').write_text('const Button=styled.button`color: ${theme.color};`;');self.assertEqual(self.run_check()['verdict'],'UNVERIFIED')
    def test_ast_dom_override(self):
        (self.root/'src/Foo.ts').write_text('el.style.setProperty("--fi-semantic-color-text", "red");');r=self.run_check();self.assertEqual(r['verdict'],'FAIL');self.assertIn('TOKEN_OVERRIDE',{i['rule'] for i in r['issues']})
    def test_ast_parse_failure(self):
        (self.root/'src/Foo.ts').write_text('const = ');self.assertEqual(self.run_check()['verdict'],'UNVERIFIED')
    def test_ast_class_conditional(self):
        (self.root/'src/Foo.tsx').write_text('const Foo=()=> <div className={x ? "fi-label" : "bg-[#123456]"}/>;');self.assertEqual(self.run_check()['verdict'],'FAIL')
    def test_fixture_pair(self):
        self.assertEqual(check(FIX/'good',self.c,node_path=NODE_PATH)['verdict'],'STATIC_PASS');self.assertEqual(check(FIX/'bad',self.c,node_path=NODE_PATH)['verdict'],'FAIL')
    def test_partial_contract_coverage(self):
        (self.root/'src/ui.css').write_text('.button { color: var(--app-ink); }')
        partial=check(self.root,self.c,node_path=NODE_PATH,partial_contract=True)
        self.assertEqual(partial['verdict'],'UNVERIFIED')
        self.assertEqual(partial['coverage_mode'],'partial')
        self.assertEqual(partial['contract_coverage']['referenced_css_variables'],1)
        self.assertEqual(partial['contract_coverage']['bound_referenced_variables'],0)
        self.assertEqual(partial['contract_coverage']['unbound_referenced_variables'],1)
        self.assertEqual(next(i['status'] for i in partial['issues'] if i['rule']=='UNKNOWN_TOKEN'),'UNVERIFIED')
        complete=check(self.root,self.c,node_path=NODE_PATH)
        self.assertEqual(complete['verdict'],'FAIL')
        self.assertEqual(next(i['status'] for i in complete['issues'] if i['rule']=='UNKNOWN_TOKEN'),'FAIL')
        (self.root/'src/ui.css').write_text('.button { color: #123456; }')
        raw=check(self.root,self.c,node_path=NODE_PATH,partial_contract=True)
        self.assertEqual(raw['verdict'],'FAIL')
        self.assertIn('RAW_DESIGN_VALUE',{i['rule'] for i in raw['issues']})
    def test_partial_generated_css_drift(self):
        self.css.write_text(self.css.read_text()+'/* locally maintained mirror */')
        partial=check(self.root,self.c,node_path=NODE_PATH,partial_contract=True)
        self.assertEqual(partial['verdict'],'UNVERIFIED')
        self.assertEqual(next(i['status'] for i in partial['issues'] if i['rule']=='GENERATED_TOKEN_DRIFT'),'UNVERIFIED')
        self.assertEqual(self.run_check()['verdict'],'FAIL')
    def test_tailwind_theme_coverage_counts(self):
        (self.root/'src/ui.css').write_text('@theme { --breakpoint-*: initial; --color-primary: #123456; }')
        report=check(self.root,self.c,node_path=NODE_PATH,partial_contract=True)
        self.assertEqual(report['contract_coverage']['declared_css_variables'],1)
        self.assertEqual(report['contract_coverage']['tailwind_theme_blocks_not_analyzed'],1)
    def test_source_roots_exclude_generated_and_config(self):
        (self.root/'eslint.config.js').write_text('const config={globals:{browser:true}};')
        (self.root/'src/generated').mkdir()
        (self.root/'src/generated/client.tsx').write_text('export const X=()=> <div style={{color:"red"}}/>;')
        (self.root/'src/ui.css').write_text('.button { color: #123456; }')
        result=check(self.root,self.c,node_path=NODE_PATH,source_roots=['src'],exclude_roots=['src/generated'])
        self.assertEqual(result['verdict'],'FAIL')
        self.assertEqual(result['source_roots'],['src/'])
        self.assertIn('src/generated/client.tsx',result['excluded_paths'])
        self.assertIn('eslint.config.js',result['excluded_paths'])
        self.assertEqual({i['path'] for i in result['issues']},{'src/ui.css'})
    def test_generic_object_is_not_style(self):
        (self.root/'src/config.ts').write_text('const config={globals:{browser:true},navigation:{width:12}};')
        result=self.run_check()
        self.assertEqual(result['verdict'],'STATIC_PASS',result['issues'])
        self.assertFalse(any(i['path']=='src/config.ts' for i in result['issues']))
class ExceptionsTests(unittest.TestCase):
    def setUp(self):self.c=compile_contract(contract());self.i=lint('.a{color:#fff}')[0];self.now=datetime.date(2026,1,1);self.e={'schema':'fi.exceptions','contract_id':self.c['contract_id'],'exceptions':[{'fingerprint':self.i['fingerprint'],'reason':'Logo requires approved fixed brand ink','owner':'builder','approved_by':'reviewer','ticket':'UI-10','expires':'2026-02-01','max_occurrences':1}]}
    def apply(self,items):return apply_exceptions(items,self.e,self.c['contract_id'],self.now)
    def test_exact_waiver(self):a,w=self.apply([self.i]);self.assertEqual(len(a),0);self.assertEqual(len(w),1)
    def test_occurrence_budget(self):a,w=self.apply([self.i,self.i]);self.assertEqual(len(a),1);self.assertEqual(len(w),1)
    def test_expired(self):self.e['exceptions'][0]['expires']='2025-12-31';self.assertRaises(ValueError,self.apply,[self.i])
    def test_self_approval(self):self.e['exceptions'][0]['approved_by']='builder';self.assertRaises(ValueError,self.apply,[self.i])
    def test_waiver_no_unknown(self):
        i=lint('.a{color:var(--unknown)}')[0];self.e['exceptions'][0]['fingerprint']=i['fingerprint'];a,w=self.apply([i]);self.assertEqual(len(a),1);self.assertFalse(w)
    def test_stale(self):self.assertRaises(ValueError,self.apply,[])
class ThemeTests(unittest.TestCase):
    def setUp(self):self.c=contract();self.comp=compile_contract(self.c);self.spec=strict_json(FIX/'runtime-spec.example.json');self.map=strict_json(FIX/'theme-map.example.json')
    def test_plan(self):self.assertEqual(validate_theme_map(self.c,self.comp,self.spec,self.map),self.map)
    def test_missing_pair(self):self.spec['cases'][0]['contexts'].pop();self.assertRaises(ValueError,validate_theme_map,self.c,self.comp,self.spec,self.map)
    def test_missing_case(self):self.map['cases'].pop('settings');self.assertRaises(ValueError,validate_theme_map,self.c,self.comp,self.spec,self.map)
    def test_wrong_contract(self):self.map['token_contract_id']='wrong';self.assertRaises(ValueError,validate_theme_map,self.c,self.comp,self.spec,self.map)
    def test_missing_color_probe(self):del self.map['cases']['settings']['primary']['color'];self.assertRaises(ValueError,validate_theme_map,self.c,self.comp,self.spec,self.map)
    def test_missing_observations(self):self.assertTrue(all(x['status']=='UNVERIFIED' for x in observed_colors(self.comp,self.spec,self.map,{})))
    def test_observed_mismatch(self):
        row={('settings','mobile-dark'):{'status':'PASS','probes':{'primary':{'color':'rgb(255, 255, 255)','background-color':'rgb(36, 93, 73)'}}}};self.assertIn('FAIL',{x['status'] for x in observed_colors(self.comp,self.spec,self.map,row)})
    def test_story_matrix(self):self.assertEqual(story_matrix(strict_json(FIX/'storybook-index.example.json'),strict_json(FIX/'storybook-contract.json'),self.spec)['verdict'],'MATRIX_PASS')
    def test_story_matrix_missing(self):
        c=strict_json(FIX/'storybook-contract.json');c['stories'].append('missing');self.assertEqual(story_matrix(strict_json(FIX/'storybook-index.example.json'),c,self.spec)['verdict'],'FAIL')
if __name__=='__main__':unittest.main()
