"""Compare recorded trials; no agent execution and no subjective grading."""
import argparse,json,statistics,sys
from pathlib import Path

def compare(data):
    groups={}; keys=set(); expected=None
    for r in data['trials']:
        k=(r['configuration'],r['task'],r['trial']);
        if k in keys:raise ValueError('duplicate trial')
        keys.add(k)
        if not isinstance(r['critical_pass'],bool) or not isinstance(r['success'],bool):raise ValueError('invalid verdict')
        if r['success'] and not r['critical_pass']:raise ValueError('success with critical failure')
        if any(not isinstance(r[x],(int,float)) or isinstance(r[x],bool) or not 0<=r[x]<float('inf') for x in ('seconds','tokens')):raise ValueError('invalid metric')
        groups.setdefault(r['configuration'],[]).append(r)
    if len(groups)<2:raise ValueError('need at least two configurations')
    out={}
    for name,rows in groups.items():
        pairs={(r['task'],r['trial']) for r in rows}
        if expected is None:expected=pairs
        elif pairs!=expected:raise ValueError('unmatched trial sets')
        out[name]={'trials':len(rows),'success_rate':sum(r['success'] for r in rows)/len(rows),'critical_failures':sum(not r['critical_pass'] for r in rows),'median_seconds':statistics.median(r['seconds'] for r in rows),'median_tokens':statistics.median(r['tokens'] for r in rows)}
    return {'configurations':out,'note':'Descriptive recorded trial comparison; no statistical significance or provenance verification.'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('file');a=p.parse_args()
 try:print(json.dumps(compare(json.loads(Path(a.file).read_text())),indent=2))
 except (ValueError,TypeError,KeyError,OSError) as e:print(json.dumps({'verdict':'INVALID','error':str(e)}));sys.exit(1)
