"""Bounded DTCG alias graph inspection; not the strict project token contract."""
import re
def token_check(data):
    tokens={}; errors=[]
    def walk(obj,path=()):
        if not isinstance(obj,dict): return
        if '$value' in obj: tokens['.'.join(path)]=obj['$value']; return
        for k,v in obj.items():
            if not k.startswith('$'): walk(v,path+(k,))
    walk(data)
    edges={k:[] for k in tokens}
    def aliases(v):
        if isinstance(v,str): return re.findall(r'\{([^{}]+)\}',v)
        if isinstance(v,dict): return [a for x in v.values() for a in aliases(x)]
        if isinstance(v,list): return [a for x in v for a in aliases(x)]
        return []
    for k,v in tokens.items():
        for a in aliases(v):
            if a not in tokens: errors.append(f'{k}: missing {a}')
            else: edges[k].append(a)
    active=set(); done=set()
    def visit(k):
        if k in active: errors.append('cycle: '+k); return
        if k in done:return
        active.add(k)
        for a in edges[k]:visit(a)
        active.remove(k);done.add(k)
    for k in tokens:visit(k)
    if not tokens:errors.append('no tokens found')
    return {'verdict':'FAIL' if errors else 'PASS','tokens':len(tokens),'errors':errors,'note':'Subset check: alias existence and cycles; not full DTCG validation or contrast testing.'}
