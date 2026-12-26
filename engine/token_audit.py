"""Token and Storybook integrity checks; never certifies release readiness."""
from pathlib import Path
from visual import strict_json,req,fields,digest,safe_file,validate_spec,matrix
from tokens import compile_contract
from theme import validate_theme_map,runtime_check
from theme_policy import has_coverage, policy_of, project_policy

def check(root,contract,exceptions=None,node_path=None,source_roots=None,exclude_roots=None,partial_contract=False):
    from token_lint import scan_project,apply_exceptions
    project_policy(root, policy_of(contract))
    compiled=compile_contract(contract);scan=scan_project(root,contract,compiled,node_path,source_roots,exclude_roots,partial_contract);active,waived=apply_exceptions(scan['issues'],exceptions,compiled['contract_id']);bad=compiled['verdict']=='FAIL' or any(i['status']=='FAIL' for i in active);pending=partial_contract or any(i['status']=='UNVERIFIED' for i in active)
    counts={}
    for issue in active:counts[issue['rule']]=counts.get(issue['rule'],0)+1
    referenced=set(scan['referenced_css_variables']);bound=set(compiled['vars'])
    coverage={'contract_bound_variables':len(bound),'declared_css_variables':len(scan['declared_css_variables']),
              'referenced_css_variables':len(referenced),'bound_referenced_variables':len(referenced&bound),
              'unbound_referenced_variables':len(referenced-bound),
              'unbound_utilities':counts.get('UNBOUND_DESIGN_UTILITY',0),
              'tailwind_theme_blocks_not_analyzed':scan['tailwind_theme_blocks'],
              'generated_css':'UNVERIFIED' if partial_contract else 'checked'}
    return {'schema':'fi.token-report','theme_policy':compiled['theme_policy'],'verdict':'FAIL' if bad else 'UNVERIFIED' if pending else 'STATIC_PASS','contract_id':compiled['contract_id'],'exception_policy_id':digest(exceptions) if exceptions else None,'snapshot':scan['snapshot'],'contrast':compiled['checks'],'coverage_mode':'partial' if partial_contract else 'complete','contract_coverage':coverage,'issue_summary':counts,'issues':active,'exceptions_applied':waived,'files':scan['files'],'graph':scan['graph'],'source_roots':scan['source_roots'],'exclude_roots':scan['exclude_roots'],'excluded_paths':scan['excluded_paths'],'excluded_directory_names':scan['excluded_directory_names'],'note':'Bounded static checks and declared opaque sRGB pairs only; a partial contract leaves global coverage UNVERIFIED while independent local failures still FAIL. Not runtime, native, WCAG or release certification.'}

def story_matrix(index,contract,spec):
    """Require the declared product palettes for each approved story ID, exact runtime route, no fixtures."""
    fields(contract,{'schema','stories'},{'theme_policy'});req(contract['schema']=='fi.storybook' and isinstance(contract['stories'],list) and contract['stories'],'nonempty required story IDs')
    ids=contract['stories'];req(all(isinstance(x,str) and __import__('re').fullmatch(r'[a-z0-9][a-z0-9_-]*',x) for x in ids) and len(ids)==len(set(ids)),'bad story IDs')
    req(isinstance(index.get('entries'),dict),'Storybook index required');validate_spec(spec);req(spec['mode']=='runtime','runtime Storybook spec required, not fixture')
    missing=[];actual={e.get('id',k) for k,e in index['entries'].items() if e.get('type')=='story'}
    policy = policy_of(contract)
    contexts = {c['id']: c for c in spec['contexts']}
    for story in ids:
        if story not in actual:
            missing.append({'story': story, 'reason': 'not in Storybook story index'})
        path = '/iframe.html?id=' + story + '&viewMode=story'
        cases = [c for c in spec['cases'] if c['path'] == path]
        if not cases or not all(has_coverage(policy, (contexts[x] for x in c['contexts'])) for c in cases):
            missing.append({'story': story, 'reason': 'missing contexts for ' + policy})
    return {'theme_policy':policy,'verdict':'FAIL' if missing else 'MATRIX_PASS','missing':missing,'note':'Index and planned contexts only, not actual Storybook render or selected theme. Use visual engineering capture/verify and computed-style probes to establish theme application.'}
