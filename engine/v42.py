"""Frontend Intelligence V4.2 CLI. Explicit paths, offline engines, opt-in browser."""
import argparse,sys,json
from visual42 import *
from review42 import packet,evidence_refs,mapping_check,assess
from evals42 import analyze

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='command',required=True)
    a=s.add_parser('plan');a.add_argument('spec')
    a=s.add_parser('capture');a.add_argument('project');a.add_argument('spec');a.add_argument('out');a.add_argument('--origin');a.add_argument('--executable');a.add_argument('--font-environment',required=True);a.add_argument('--authorize-test',action='store_true')
    a=s.add_parser('verify');a.add_argument('project');a.add_argument('spec');a.add_argument('capture_dir')
    a=s.add_parser('compare');a.add_argument('spec');a.add_argument('before');a.add_argument('after');a.add_argument('out')
    a=s.add_parser('packet');a.add_argument('spec');a.add_argument('capture_dir');a.add_argument('out');a.add_argument('--before')
    a=s.add_parser('evidence');a.add_argument('spec');a.add_argument('capture_dir')
    a=s.add_parser('mapping');a.add_argument('mapping');a.add_argument('registry');a.add_argument('index')
    a=s.add_parser('benchmark');a.add_argument('protocol');a.add_argument('trials')
    a=s.add_parser('assess');a.add_argument('project');a.add_argument('spec');a.add_argument('capture_dir');a.add_argument('parent_plan');a.add_argument('v41_report');a.add_argument('evidence_root')
    args=p.parse_args(argv);cmd=args.command
    try:
        if cmd in {'plan','capture','verify','compare','packet','evidence','assess'}:spec=validate_spec(strict_json(args.spec))
        if cmd=='plan':out={'verdict':'VALID_PLAN','plan_id':plan_id(spec),'mode':spec['mode'],'matrix_size':len(matrix(spec)),'note':'Reviewed and frozen input contract required; no tests executed.'}
        elif cmd=='capture':
            from observe42 import capture
            out=capture(args.project,spec,args.out,args.origin,args.executable,args.font_environment,args.authorize_test)
        elif cmd=='verify':out=verdict_capture(args.capture_dir,spec,strict_json(Path(args.capture_dir)/'capture.json'),args.project)
        elif cmd=='compare':out=compare(spec,args.before,args.after,args.out)
        elif cmd=='packet':out=packet(spec,args.capture_dir,args.out,args.before)
        elif cmd=='evidence':out=evidence_refs(spec,args.capture_dir)
        elif cmd=='mapping':out=mapping_check(strict_json(args.mapping),strict_json(args.registry),strict_json(args.index))
        elif cmd=='benchmark':out=analyze(strict_json(args.protocol),strict_json(args.trials))
        else:out=assess(args.project,spec,args.capture_dir,strict_json(args.parent_plan),strict_json(args.v41_report),args.evidence_root)
    except (ValueError,TypeError,KeyError,OSError,AttributeError,ImportError,RuntimeError,OverflowError) as e:out={'verdict':'INVALID','errors':[str(e)]}
    print(json.dumps(out,indent=2,ensure_ascii=False,allow_nan=False))
    return 0 if out.get('verdict','PASS') in {'PASS','VALID_PLAN','OBSERVED_PASS','WITHIN_TOLERANCE','REFERENCE_CHECK_PASS','MEETS_DECLARED_THRESHOLDS','STRUCTURAL_AND_OBSERVED_PASS'} else 1
if __name__=='__main__':sys.exit(main())
