"""V4.3 token governance CLI. Recomputes static verdict, never releases a product."""
import argparse,json,sys
from pathlib import Path
from visual42 import strict_json,req,fields,digest,safe_file,validate_spec,matrix
from token43 import compile_contract
from lint43 import scan_project,apply_exceptions
from theme43 import validate_theme_map,runtime_check

def check(root,contract,exceptions=None,node_path=None):
    compiled=compile_contract(contract);scan=scan_project(root,contract,compiled,node_path);active,waived=apply_exceptions(scan['issues'],exceptions,compiled['contract_id']);bad=compiled['verdict']=='FAIL' or any(i['status']=='FAIL' for i in active);pending=any(i['status']=='UNVERIFIED' for i in active)
    return {'schema':'4.3','verdict':'FAIL' if bad else 'UNVERIFIED' if pending else 'STATIC_PASS','contract_id':compiled['contract_id'],'exception_policy_id':digest(exceptions) if exceptions else None,'snapshot':scan['snapshot'],'contrast':compiled['checks'],'issues':active,'exceptions_applied':waived,'files':scan['files'],'graph':scan['graph'],'excluded_directory_names':scan['excluded_directory_names'],'note':'Bounded static checks and declared opaque sRGB pairs only; not a runtime, native, complete AST, WCAG or release certification. Graph lists candidate names/import strings, not resolved call/use relationships.'}

def story_matrix(index,contract,spec):
    """Require both theme contexts for each approved story ID, exact runtime route, no fixtures."""
    fields(contract,{'schema','stories'});req(contract['schema']=='4.3' and isinstance(contract['stories'],list) and contract['stories'],'nonempty required story IDs')
    ids=contract['stories'];req(all(isinstance(x,str) and __import__('re').fullmatch(r'[a-z0-9][a-z0-9_-]*',x) for x in ids) and len(ids)==len(set(ids)),'bad story IDs')
    req(isinstance(index.get('entries'),dict),'Storybook index required');validate_spec(spec);req(spec['mode']=='runtime','runtime Storybook spec required, not fixture')
    missing=[];actual={e.get('id',k) for k,e in index['entries'].items() if e.get('type')=='story'}
    for id in ids:
        if id not in actual:missing.append({'story':id,'reason':'not in Storybook story index'})
        path='/iframe.html?id='+id+'&viewMode=story';cases=[c for c in spec['cases'] if c['path']==path];keys={x for c in cases for x in c['contexts']};themes={c['theme'] for c in spec['contexts'] if c['id'] in keys};
        if themes!={'light','dark'}:missing.append({'story':id,'reason':'missing Light or Dark runtime context'})
    return {'verdict':'FAIL' if missing else 'MATRIX_PASS','missing':missing,'note':'Index and planned contexts only, not actual Storybook render or selected theme. Use V4.2 capture/verify and computed-style probes to establish theme application.'}

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='cmd',required=True)
    c=sub.add_parser('contract');c.add_argument('contract');c=sub.add_parser('css');c.add_argument('contract')
    c=sub.add_parser('check');c.add_argument('project');c.add_argument('contract');c.add_argument('--exceptions');c.add_argument('--node-path',help='trusted TypeScript installation directory, never project code')
    c=sub.add_parser('theme-plan');c.add_argument('contract');c.add_argument('spec');c.add_argument('theme_map')
    c=sub.add_parser('theme-runtime');c.add_argument('project');c.add_argument('contract');c.add_argument('spec');c.add_argument('theme_map');c.add_argument('capture_dir')
    c=sub.add_parser('assess');c.add_argument('project');c.add_argument('contract');c.add_argument('spec');c.add_argument('theme_map');c.add_argument('capture_dir');c.add_argument('parent_plan');c.add_argument('v41_report');c.add_argument('evidence_root');c.add_argument('--exceptions');c.add_argument('--node-path')
    c=sub.add_parser('storybook-matrix');c.add_argument('index');c.add_argument('contract');c.add_argument('spec')
    a=p.parse_args()
    try:
        if a.cmd=='css':
            v=compile_contract(strict_json(a.contract));req(v['verdict']=='PASS','contrast failure; no CSS generated');sys.stdout.write(v['css']);return 0
        if a.cmd=='contract':
            v=compile_contract(strict_json(a.contract));out={k:v[k] for k in ('contract_id','checks','verdict','resolved')}
        elif a.cmd=='check':out=check(a.project,strict_json(a.contract),strict_json(a.exceptions) if a.exceptions else None,a.node_path)
        elif a.cmd in {'theme-plan','theme-runtime','assess'}:
            contract=strict_json(a.contract);compiled=compile_contract(contract);spec=strict_json(a.spec);mapping=strict_json(a.theme_map)
            if a.cmd=='theme-plan':
                validate_theme_map(contract,compiled,spec,mapping);out={'verdict':'FAIL' if compiled['verdict']=='FAIL' else 'MATRIX_PASS','note':'Contract check only; no runtime executed'}
            elif a.cmd=='theme-runtime':out=runtime_check(a.project,contract,compiled,spec,mapping,a.capture_dir)
            else:
                from review42 import assess
                static=check(a.project,contract,strict_json(a.exceptions) if a.exceptions else None,a.node_path)
                theme=runtime_check(a.project,contract,compiled,spec,mapping,a.capture_dir)
                old=assess(a.project,spec,a.capture_dir,strict_json(a.parent_plan),strict_json(a.v41_report),a.evidence_root)
                states={static['verdict'],theme['verdict'],old['verdict']}
                out={'verdict':'INVALID' if 'INVALID' in states else 'FAIL' if 'FAIL' in states else 'V43_CHECKS_PASS' if states=={'STATIC_PASS','THEME_OBSERVED_PASS','STRUCTURAL_AND_OBSERVED_PASS'} else 'UNVERIFIED','static':static,'theme':theme,'previous':old,'note':'Only combined declared static and observed gates. Storybook, persistence, accessibility, native and release approval remain separate when required.'}
        else:out=story_matrix(strict_json(a.index),strict_json(a.contract),strict_json(a.spec))
    except (ValueError,TypeError,KeyError,AttributeError,OSError,ImportError,RuntimeError,OverflowError) as e:out={'verdict':'INVALID','errors':[str(e)]}
    print(json.dumps(out,indent=2,ensure_ascii=False,allow_nan=False));return 0 if out['verdict'] in {'PASS','STATIC_PASS','MATRIX_PASS','THEME_OBSERVED_PASS','V43_CHECKS_PASS'} else 1
if __name__=='__main__':sys.exit(main())
