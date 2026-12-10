"""Deterministic policy helper; stdlib only. Does not launch agents or execute project tests."""
import argparse,json,sys
from pathlib import Path
POLICY=json.loads(Path(__file__).with_name('policy.json').read_text())
def route(tags):
    unknown=set(tags)-POLICY['domains'].keys()
    if unknown: raise ValueError(f'unknown tags: {sorted(unknown)}')
    gates=list(dict.fromkeys(POLICY['base']+[g for t in tags for g in POLICY['domains'][t]]))
    return {'required_gates':gates,'skills':list(dict.fromkeys(POLICY['skills'][g] for g in gates if g in POLICY['skills']))}
def validate(report):
    required=set(route(report['tags'])['required_gates']); errors=[]; seen=set(); failed=False; pending=False
    for g in report['gates']:
        ident=g['id']; status=g['status']; evidence=g.get('evidence',[]); reason=g.get('reason','')
        if ident in seen: errors.append('duplicate '+ident)
        seen.add(ident)
        if status not in ('PASS','FAIL','UNVERIFIED','N/A'): errors.append('invalid status '+ident)
        if status=='PASS' and not (isinstance(evidence,list) and any(isinstance(x,str) and x.strip() for x in evidence)): errors.append('missing evidence '+ident)
        if status=='N/A' and (ident in required or not reason.strip()): errors.append('invalid N/A '+ident)
        if status=='FAIL': failed=True
        if status=='UNVERIFIED' and ident in required: pending=True
    if required-seen: errors.append('missing gates: '+', '.join(sorted(required-seen)))
    return {'verdict':'INVALID' if errors else 'FAIL' if failed else 'UNVERIFIED' if pending else 'PASS','errors':errors,'note':'Structural validation only; evidence authenticity not checked.'}
def main():
    ap=argparse.ArgumentParser(); sub=ap.add_subparsers(dest='cmd',required=True); r=sub.add_parser('route');r.add_argument('tags',nargs='*');v=sub.add_parser('validate');v.add_argument('report',type=Path);a=ap.parse_args()
    out=route(a.tags) if a.cmd=='route' else validate(json.loads(a.report.read_text())); print(json.dumps(out,indent=2)); return 0 if a.cmd=='route' or out['verdict']=='PASS' else 1
if __name__=='__main__':sys.exit(main())
