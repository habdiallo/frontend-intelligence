#!/usr/bin/env python3
"""Frontend Intelligence — current command line. No legacy CLI or schema support."""
import argparse
import json
import sys
from pathlib import Path
from discovery import scan, coverage
from workflow import make_plan, check_plan, draft_report, brief_template, check_brief, critique, validate_all, SCOPES
from visual import strict_json as load, validate_spec, plan_id, matrix, verdict_capture, compare, req
from visual_review import packet, evidence_refs, mapping_check
from token_audit import check, story_matrix
from tokens import compile_contract
from theme_policy import policy_of, PALETTES
from theme import validate_theme_map, runtime_check
from dtcg import token_check
from evaluation import analyze


def assess(root, plan, report, evidence_root, *, token_contract=None, visual_spec=None, capture_dir=None,
           theme_map=None, exceptions=None, node_path=None, storybook_index=None, storybook_contract=None,
           storybook_spec=None, storybook_capture_dir=None, storybook_theme_map=None,
           token_root=None, token_source_roots=None, token_exclude_roots=None, partial_token_contract=False):
    """Recompute applicable deterministic checks against the retained current plan.

    This is not a release certificate, even when every supplied check succeeds.
    Missing required inputs never become a PASS. Report evidence for external/manual
    gates remains structural and must be reviewed separately.
    """
    structural=validate_all(root,plan,report,evidence_root)
    results={'workflow':structural}
    if structural['verdict']=='INVALID':return {'verdict':'INVALID','checks':results}
    for contract in (token_contract, storybook_contract):
        if contract is not None:
            req(policy_of(contract) == plan['theme_policy'], 'plan and contract theme policy mismatch')
    gates=set(plan['gates'])
    def missing(what):return {'verdict':'UNVERIFIED','reason':what+' required by plan'}
    if 'token-contract' in gates:
        if token_contract is None:results['token-contract']=missing('approved token contract')
        else:
            compiled=compile_contract(token_contract)
            results['token-contract']={k:compiled[k] for k in ('verdict','theme_policy','contract_id','checks')}
    if 'token-integrity' in gates:
        project=Path(root).resolve()
        if token_root is not None:
            project=Path(token_root).resolve()
            req(project.is_dir() and project.is_relative_to(Path(root).resolve()),'token root must be within the planned project root')
        results['token-integrity']=missing('approved token contract') if token_contract is None else check(project,token_contract,exceptions,node_path,token_source_roots,token_exclude_roots,partial_token_contract)
    if 'runtime-observation' in gates:
        if visual_spec is None or capture_dir is None:results['runtime-observation']=missing('linked runtime spec and capture')
        else:
            validate_spec(visual_spec)
            req(visual_spec['mode']=='runtime' and visual_spec.get('parent_plan_id')==plan['id'],'runtime spec parent_plan_id must equal the retained plan id; run visual plan --plan PLAN --root PROJECT before capture')
            req(len({c['width'] for _,c in matrix(visual_spec).values()})>=plan['design']['web_contexts_required'],'visual matrix below plan viewport requirement')
            results['runtime-observation']=verdict_capture(capture_dir,visual_spec,load(Path(capture_dir)/'capture.json'),root)
    if 'theme-runtime' in gates:
        if any(x is None for x in (token_contract,visual_spec,capture_dir,theme_map)):results['theme-runtime']=missing('token contract, linked spec, capture and theme mapping')
        else:
            req(visual_spec.get('parent_plan_id')==plan['id'],'theme observation must link to current plan')
            results['theme-runtime']=runtime_check(root,token_contract,compile_contract(token_contract),visual_spec,theme_map,capture_dir)
    if 'storybook' in gates and plan['mode']!='design' and plan['platform'] in {'web','both'}:
        # Do not pretend index coverage alone proves story rendering.
        if any(x is None for x in (storybook_index,storybook_contract,storybook_spec,storybook_capture_dir,storybook_theme_map,token_contract)):
            results['storybook-matrix']=missing('built story index, approved story matrix, separate runtime capture and theme mapping')
        else:
            results['storybook-matrix']=story_matrix(storybook_index,storybook_contract,storybook_spec)
            req(storybook_spec.get('parent_plan_id')==plan['id'],'storybook spec must link to current plan')
            results['storybook-render']=runtime_check(root,token_contract,compile_contract(token_contract),storybook_spec,storybook_theme_map,storybook_capture_dir)
    states={v['verdict'] for v in results.values()}
    ok={'STRUCTURAL_PASS','PASS','STATIC_PASS','OBSERVED_PASS','THEME_OBSERVED_PASS','MATRIX_PASS'}
    verdict='INVALID' if 'INVALID' in states else 'FAIL' if 'FAIL' in states else 'CHECKS_PASS' if states<=ok else 'UNVERIFIED'
    return {'verdict':verdict,'checks':results,'note':'Current structural and sampled deterministic checks only; externally verified usability, accessibility, native behavior, theme persistence, comparison approval and release decision remain separate.'}


def add(sub,name,*pos):
    p=sub.add_parser(name)
    for arg in pos:p.add_argument(arg)
    return p


def linked_visual_plan(root, plan, spec):
    """Reject plan/spec/root mismatches before a costly browser capture."""
    try:snapshot=check_plan(root,plan)
    except ValueError as error:raise ValueError('visual project root does not match the retained plan: '+str(error)+'; use the same root for plan, capture, verify and assess') from error
    req(spec['mode']=='runtime','linked visual plan requires a runtime spec')
    req(spec.get('parent_plan_id')==plan['id'],'visual spec parent_plan_id must equal the retained plan id; set it before capture')
    return {'parent_plan_id':plan['id'],'project_snapshot':snapshot}


def parser():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--version',action='version',version=Path(__file__).resolve().parents[1].joinpath('VERSION').read_text().strip())
    sub=p.add_subparsers(dest='cmd',required=True)
    add(sub,'scan','root')
    x=add(sub,'plan','root');x.add_argument('--mode',choices=['audit','design','implement'],required=True);x.add_argument('--platform',choices=['web','native','both'],required=True);x.add_argument('--risk',choices=['S','M','L'],required=True);x.add_argument('--profile',default='existing');x.add_argument('--design-scope',choices=['auto']+SCOPES,default='auto');x.add_argument('tags',nargs='*')
    x.add_argument('--theme-policy',choices=tuple(PALETTES),help='Product palettes. Defaults to multi-theme unless pinned for this project root.')
    x=add(sub,'draft','root','plan');x.add_argument('--builder',required=True)
    add(sub,'brief-template','root','plan');add(sub,'brief','root','plan','brief')
    x=add(sub,'critique','root','plan','review');x.add_argument('--evidence-root',required=True)
    x=add(sub,'validate','root','plan','report');x.add_argument('--evidence-root',required=True)
    x=add(sub,'assess','root','plan','report');x.add_argument('--evidence-root',required=True)
    for opt in ('token-contract','visual-spec','capture-dir','theme-map','exceptions','node-path','storybook-index','storybook-contract','storybook-spec','storybook-capture-dir','storybook-theme-map'):x.add_argument('--'+opt)
    x.add_argument('--token-root');x.add_argument('--token-source-root',action='append');x.add_argument('--token-exclude-root',action='append');x.add_argument('--partial-token-contract',action='store_true')
    t=add(sub,'tokens').add_subparsers(dest='action',required=True)
    add(t,'contract','contract');add(t,'css','contract');add(t,'aliases','file')
    x=add(t,'check','project','contract');x.add_argument('--exceptions');x.add_argument('--node-path');x.add_argument('--source-root',action='append');x.add_argument('--exclude-root',action='append');x.add_argument('--partial-contract',action='store_true')
    add(t,'theme-plan','contract','spec','theme_map');add(t,'theme-runtime','project','contract','spec','theme_map','capture_dir')
    v=add(sub,'visual').add_subparsers(dest='action',required=True)
    x=add(v,'plan','spec');x.add_argument('--plan');x.add_argument('--root')
    x=add(v,'capture','project','spec','out');x.add_argument('--origin');x.add_argument('--executable');x.add_argument('--font-environment',required=True);x.add_argument('--authorize-test',action='store_true');x.add_argument('--plan')
    x=add(v,'verify','project','spec','capture_dir');x.add_argument('--plan')
    add(v,'compare','spec','before','after','out');x=add(v,'packet','spec','capture_dir','out');x.add_argument('--before');add(v,'evidence','spec','capture_dir');add(v,'mapping','mapping','registry','index')
    s=add(sub,'storybook').add_subparsers(dest='action',required=True);add(s,'coverage','index','contract');add(s,'matrix','index','contract','spec')
    add(sub,'evaluate','protocol','trials')
    return p


def dispatch(a):
    def optional(p):return load(p) if p is not None else None
    if a.cmd=='scan':return scan(a.root)
    if a.cmd=='plan':return make_plan(a.root,a.mode,a.platform,a.risk,a.profile,a.tags,a.design_scope,a.theme_policy)
    if a.cmd in {'draft','brief-template','brief','critique','validate','assess'}:
        p=load(a.plan);snap=check_plan(a.root,p)
        if a.cmd=='draft':return draft_report(a.root,p,a.builder)
        if a.cmd=='brief-template':return brief_template(p)
        if a.cmd=='brief':return check_brief(p,load(a.brief))
        if a.cmd=='critique':return critique(p,load(a.review),a.evidence_root,snap)
        if a.cmd=='validate':return validate_all(a.root,p,load(a.report),a.evidence_root)
        return assess(a.root,p,load(a.report),a.evidence_root,token_contract=optional(a.token_contract),visual_spec=optional(a.visual_spec),capture_dir=a.capture_dir,theme_map=optional(a.theme_map),exceptions=optional(a.exceptions),node_path=a.node_path,storybook_index=optional(a.storybook_index),storybook_contract=optional(a.storybook_contract),storybook_spec=optional(a.storybook_spec),storybook_capture_dir=a.storybook_capture_dir,storybook_theme_map=optional(a.storybook_theme_map),token_root=a.token_root,token_source_roots=a.token_source_root,token_exclude_roots=a.token_exclude_root,partial_token_contract=a.partial_token_contract)
    if a.cmd=='tokens':
        if a.action=='aliases':return token_check(load(a.file))
        contract=load(a.contract)
        if a.action=='check':return check(a.project,contract,optional(a.exceptions),a.node_path,a.source_root,a.exclude_root,a.partial_contract)
        c=compile_contract(contract)
        if a.action=='contract':return {k:c[k] for k in ('theme_policy','contract_id','checks','verdict','resolved')}
        if a.action=='css':req(c['verdict']=='PASS','contrast failure; no CSS generated');return c['css']
        spec=load(a.spec);mapping=load(a.theme_map)
        if a.action=='theme-plan':validate_theme_map(contract,c,spec,mapping);return {'verdict':'FAIL' if c['verdict']=='FAIL' else 'MATRIX_PASS','note':'Contract check only; no runtime executed'}
        return runtime_check(a.project,contract,c,spec,mapping,a.capture_dir)
    if a.cmd=='visual':
        if a.action=='mapping':return mapping_check(load(a.mapping),load(a.registry),load(a.index))
        spec=validate_spec(load(a.spec))
        if a.action=='plan':
            req(bool(a.plan)==bool(a.root),'visual plan requires --plan and --root together')
            linked=linked_visual_plan(a.root,load(a.plan),spec) if a.plan else {}
            return {'verdict':'VALID_PLAN','plan_id':plan_id(spec),'mode':spec['mode'],'matrix_size':len(matrix(spec)),**linked,'note':'Reviewed and frozen input contract required; no tests executed. For assess, pass --plan and --root before capture.'}
        if a.action=='capture':
            if a.plan:linked_visual_plan(a.project,load(a.plan),spec)
            from observation import capture
            return capture(a.project,spec,a.out,a.origin,a.executable,a.font_environment,a.authorize_test)
        if a.action=='verify':
            if a.plan:linked_visual_plan(a.project,load(a.plan),spec)
            return verdict_capture(a.capture_dir,spec,load(Path(a.capture_dir)/'capture.json'),a.project)
        if a.action=='compare':return compare(spec,a.before,a.after,a.out)
        if a.action=='packet':return packet(spec,a.capture_dir,a.out,a.before)
        return evidence_refs(spec,a.capture_dir)
    if a.cmd=='storybook':
        return coverage(load(a.index),load(a.contract)) if a.action=='coverage' else story_matrix(load(a.index),load(a.contract),load(a.spec))
    return analyze(load(a.protocol),load(a.trials))


def main(argv=None):
    try:
        a=parser().parse_args(argv);out=dispatch(a)
        if isinstance(out,str):sys.stdout.write(out);return 0
    except (ValueError,TypeError,KeyError,AttributeError,OSError,ImportError,RuntimeError,OverflowError) as e:
        out={'verdict':'INVALID','errors':[str(e)]}
    print(json.dumps(out,indent=2,ensure_ascii=False,allow_nan=False))
    return 0 if out.get('verdict','PASS') in {'PASS','STATIC_PASS','STRUCTURAL_PASS','CHECKS_PASS','VALID_PLAN','OBSERVED_PASS','WITHIN_TOLERANCE','REFERENCE_CHECK_PASS','MEETS_DECLARED_THRESHOLDS','MATRIX_PASS','THEME_OBSERVED_PASS'} else 1

if __name__=='__main__':sys.exit(main())
