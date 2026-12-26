"""Theme observation contract; consumes verified visual engineering runtime captures."""
from pathlib import Path
import re
from visual import digest,req,fields,validate_spec,strict_json,validate_capture,verdict_capture
from tokens import tier
from theme_policy import has_coverage, palette_for, policy_of, project_policy
COLOR_PROPS={'color','background-color','border-color'}

def validate_theme_map(contract,compiled,spec,mapping):
    fields(mapping, {'schema', 'token_contract_id', 'cases'})
    req(mapping['schema'] == 'fi.theme-map' and
        mapping['token_contract_id'] == compiled['contract_id'] == digest(contract),
        'theme map token contract mismatch')
    validate_spec(spec)
    req(spec['mode'] == 'runtime', 'runtime required; fixture cannot prove application theme')
    cases={c['id']:c for c in spec['cases']};bind=mapping['cases'];req(isinstance(bind,dict) and set(bind)==set(cases),'every case needs a theme binding')
    contexts={c['id']:c for c in spec['contexts']}
    for cid,probes in bind.items():
        c = cases[cid]
        req(has_coverage(policy_of(contract), (contexts[x] for x in c['contexts'])),
            'missing policy-required context for ' + cid)
        available={p['id']:p['properties'] for p in c['probes']}
        req(isinstance(probes,dict) and probes and set(probes)<=set(available),'missing/unknown probe binding '+cid)
        req(any(isinstance(props,dict) and {'color','background-color'}<=set(props) for props in probes.values()),'at least one paired text/surface probe required '+cid)
        for probe,props in probes.items():
            req(isinstance(props,dict) and props and set(props)<=COLOR_PROPS&set(available[probe]),'unsupported/missing probe properties '+probe)
            for n in props.values():req(n in contract['tokens'] and contract['tokens'][n]['type']=='color' and tier(n)!='primitive','must bind to semantic/component color '+str(n))
    return mapping

def observed_colors(compiled,spec,mapping,rows):
    by={c['id']:c for c in spec['contexts']};checks=[]
    for case in spec['cases']:
        cid=case['id']
        for ctxid in case['contexts']:
            preference = by[ctxid]['theme']
            mode = palette_for(compiled['theme_policy'], preference)
            row = rows.get((cid,ctxid),{})
            for probe,props in mapping['cases'][cid].items():
                for prop,token in props.items():
                    val=compiled['resolved'][mode][token];want='rgb('+', '.join(str(int(val[i:i+2],16)) for i in (1,3,5))+')';actual=row.get('probes',{}).get(probe,{}).get(prop)
                    checks.append({'case':cid,'context':ctxid,'preference':preference,'theme':mode,'probe':probe,'property':prop,'token':token,'expected':want,'actual':actual,'status':'UNVERIFIED' if row.get('status')!='PASS' or actual is None else 'PASS' if actual==want else 'FAIL'})
    return checks

def runtime_check(project,contract,compiled,spec,mapping,capture_dir):
    project_policy(project, policy_of(contract))
    validate_theme_map(contract,compiled,spec,mapping);r=strict_json(Path(capture_dir)/'capture.json');v=verdict_capture(capture_dir,spec,r,project);rows,_=validate_capture(capture_dir,spec,r);checks=observed_colors(compiled,spec,mapping,rows);statuses={x['status'] for x in checks}
    verdict='INVALID' if v['verdict']=='INVALID' else 'FAIL' if compiled['verdict']=='FAIL' or v['verdict']=='FAIL' or 'FAIL' in statuses else 'UNVERIFIED' if v['verdict']!='OBSERVED_PASS' or 'UNVERIFIED' in statuses else 'THEME_OBSERVED_PASS'
    return {'verdict':verdict,'capture':v,'checks':checks,'note':'Computed sRGB colors on declared preference contexts only; no proof of theme preference storage, CSS source provenance, full accessibility or native rendering.'}
