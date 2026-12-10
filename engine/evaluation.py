"""Preregistered paired benchmark analysis; consumes recorded results, never launches models."""
from collections import defaultdict
from statistics import median,mean
from visual import *

def analyze(protocol,data):
    fields(protocol,{'schema','configurations','tasks','repeats','environment','limits'})
    req(protocol['schema']=='fi.evaluation','wrong benchmark schema')
    configs=protocol['configurations'];tasks=protocol['tasks'];n=protocol['repeats']
    req(isinstance(configs,list) and 2<=len(configs)<=8 and all(ident(c) for c in configs) and unique(configs),'invalid configurations')
    req(isinstance(tasks,list) and 1<=len(tasks)<=100 and all(ident(t) for t in tasks) and unique(tasks),'invalid tasks')
    req(type(n) is int and 2<=n<=30,'need repeated trials (2–30)')
    env=protocol['environment'];fields(env,{'model','harness','tools','budget','dataset_revision','grading_revision'})
    req(all(nonempty(v) for v in env.values()),'environment fields required')
    limits=protocol['limits'];fields(limits,{'max_median_token_ratio','max_median_time_ratio','min_success_gain','min_quality_gain'})
    req(num(limits['max_median_token_ratio'],1,100) and num(limits['max_median_time_ratio'],1,100) and num(limits['min_success_gain'],0,1) and num(limits['min_quality_gain'],0,4),'invalid limits')
    fields(data,{'protocol_id','trials'});req(data['protocol_id']==digest(protocol),'protocol digest mismatch')
    expected={(c,t,i) for c in configs for t in tasks for i in range(1,n+1)};records={}
    req(isinstance(data['trials'],list),'trials must be list')
    for r in data['trials']:
        fields(r,{'configuration','task','trial','environment','status','success','critical_pass','seconds','tokens','quality','grader','artifact_ref','activation'})
        key=(r['configuration'],r['task'],r['trial']);req(type(r['trial']) is int and key in expected and key not in records,'unknown/duplicate trial')
        req(r['environment']==env,'unmatched benchmark environment');req(r['status'] in {'COMPLETED','INFRA_ERROR','UNVERIFIED'},'invalid trial status')
        req(nonempty(r['artifact_ref']) and nonempty(r['grader']) and r['activation'] in {'observed','not-observed','not-applicable','unverified'},'missing trial reference, reviewer or skill activation')
        if r['status']=='COMPLETED':
            req(type(r['success']) is bool and type(r['critical_pass']) is bool and not(r['success'] and not r['critical_pass']),'inconsistent verdict')
            req(num(r['seconds'],0,1e9) and type(r['tokens']) is int and 0<=r['tokens']<=10**12 and num(r['quality'],0,4),'invalid trial metrics')
        else:req(all(r[k] is None for k in ('success','critical_pass','seconds','tokens','quality')),'noncompleted trial cannot contain grades')
        records[key]=r
    missing=sorted(expected-set(records));incomplete=sorted(k for k,r in records.items() if r['status']!='COMPLETED')
    if missing or incomplete:return {'verdict':'UNVERIFIED','missing':missing,'incomplete':incomplete,'note':'No dropping unsuccessful infrastructure runs or unequal denominators.'}
    out={};base=configs[0]
    for c in configs:
        rows=[records[(c,t,i)] for t in tasks for i in range(1,n+1)]
        rate=mean(r['success'] for r in rows)
        out[c]={'trials':len(rows),'success_rate':rate,'critical_failures':sum(not r['critical_pass'] for r in rows),'quality_mean':mean(r['quality'] for r in rows),'median_seconds':median(r['seconds'] for r in rows),'median_tokens':median(r['tokens'] for r in rows),'all_repeats_pass_rate':mean(all(records[(c,t,i)]['success'] for i in range(1,n+1)) for t in tasks),'any_repeat_pass_rate':mean(any(records[(c,t,i)]['success'] for i in range(1,n+1)) for t in tasks),'activation_counts':{k:sum(r['activation']==k for r in rows) for k in ['observed','not-observed','not-applicable','unverified']}}
    comp={}
    for c in configs[1:]:
        pairs=[(records[(base,t,i)],records[(c,t,i)]) for t in tasks for i in range(1,n+1)]
        critical_regressions=[(x['task'],x['trial']) for x,y in pairs if x['critical_pass'] and not y['critical_pass']]
        regressions=[(x['task'],x['trial']) for x,y in pairs if x['success'] and not y['success']]
        a,b=out[base],out[c];sg=b['success_rate']-a['success_rate'];qg=b['quality_mean']-a['quality_mean']
        token_ok=b['median_tokens']<=a['median_tokens']*limits['max_median_token_ratio'];time_ok=b['median_seconds']<=a['median_seconds']*limits['max_median_time_ratio']
        status='REGRESSION' if critical_regressions or regressions or b['critical_failures']>a['critical_failures'] else 'REVIEW_REQUIRED' if not(token_ok and time_ok and sg+1e-12>=limits['min_success_gain'] and qg+1e-12>=limits['min_quality_gain']) else 'MEETS_DECLARED_THRESHOLDS'
        comp[c]={'status':status,'critical_regressions':critical_regressions,'task_regressions':regressions,'success_gain':sg,'quality_gain':qg,'token_budget_met':token_ok,'time_budget_met':time_ok}
    return {'verdict':'REGRESSION' if any(r['status']=='REGRESSION' for r in comp.values()) else 'REVIEW_REQUIRED' if any(r['status']=='REVIEW_REQUIRED' for r in comp.values()) else 'MEETS_DECLARED_THRESHOLDS','baseline':base,'configurations':out,'comparisons':comp,'note':'Descriptive paired recorded trials. No agent execution, artifact provenance, independent grading or statistical significance verified.'}
