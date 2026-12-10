"""Token and Storybook integrity checks; never certifies release readiness."""
from pathlib import Path
from visual import strict_json,req,fields,digest,safe_file,validate_spec,matrix
from tokens import compile_contract
from theme import validate_theme_map,runtime_check

def check(root,contract,exceptions=None,node_path=None):
    from token_lint import scan_project,apply_exceptions
    compiled=compile_contract(contract);scan=scan_project(root,contract,compiled,node_path);active,waived=apply_exceptions(scan['issues'],exceptions,compiled['contract_id']);bad=compiled['verdict']=='FAIL' or any(i['status']=='FAIL' for i in active);pending=any(i['status']=='UNVERIFIED' for i in active)
    return {'schema':'fi.token-report','verdict':'FAIL' if bad else 'UNVERIFIED' if pending else 'STATIC_PASS','contract_id':compiled['contract_id'],'exception_policy_id':digest(exceptions) if exceptions else None,'snapshot':scan['snapshot'],'contrast':compiled['checks'],'issues':active,'exceptions_applied':waived,'files':scan['files'],'graph':scan['graph'],'excluded_directory_names':scan['excluded_directory_names'],'note':'Bounded static checks and declared opaque sRGB pairs only; not a runtime, native, complete AST, WCAG or release certification. Graph lists candidate names/import strings, not resolved call/use relationships.'}

def story_matrix(index,contract,spec):
    """Require both theme contexts for each approved story ID, exact runtime route, no fixtures."""
    fields(contract,{'schema','stories'});req(contract['schema']=='fi.storybook' and isinstance(contract['stories'],list) and contract['stories'],'nonempty required story IDs')
    ids=contract['stories'];req(all(isinstance(x,str) and __import__('re').fullmatch(r'[a-z0-9][a-z0-9_-]*',x) for x in ids) and len(ids)==len(set(ids)),'bad story IDs')
    req(isinstance(index.get('entries'),dict),'Storybook index required');validate_spec(spec);req(spec['mode']=='runtime','runtime Storybook spec required, not fixture')
    missing=[];actual={e.get('id',k) for k,e in index['entries'].items() if e.get('type')=='story'}
    for id in ids:
        if id not in actual:missing.append({'story':id,'reason':'not in Storybook story index'})
        path='/iframe.html?id='+id+'&viewMode=story';cases=[c for c in spec['cases'] if c['path']==path];keys={x for c in cases for x in c['contexts']};themes={c['theme'] for c in spec['contexts'] if c['id'] in keys};
        if themes!={'light','dark'}:missing.append({'story':id,'reason':'missing Light or Dark runtime context'})
    return {'verdict':'FAIL' if missing else 'MATRIX_PASS','missing':missing,'note':'Index and planned contexts only, not actual Storybook render or selected theme. Use visual engineering capture/verify and computed-style probes to establish theme application.'}
