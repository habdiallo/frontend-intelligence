#!/usr/bin/env python3
"""Generate both agent adapters from canonical agent profiles, or check drift."""
import argparse,json,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def outputs():
    for p in sorted((ROOT/'agents').glob('*.md')):
        name=p.stem;body=p.read_text(encoding='utf-8');match=re.search(r'^Mandat:\s*(.+)$',body,re.M)
        if not match:raise ValueError(f'No mandate: {p.name}')
        desc=match.group(1).rstrip('.')
        # JSON string quoting is valid for this subset of TOML and YAML strings.
        q=lambda s:json.dumps(s,ensure_ascii=False)
        yield ROOT/'adapters'/'codex'/'agents'/f'{name}.toml', f'name = {q(name)}\ndescription = {q(desc)}\ndeveloper_instructions = {q(body)}\n'
        yield ROOT/'adapters'/'claude'/'agents'/f'{name}.md', f'---\nname: {name}\ndescription: {q(desc)}\n---\n{body}'

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--check',action='store_true');a=p.parse_args();bad=[];expected=set()
    for path,body in outputs():
        expected.add(path)
        if a.check:
            if not path.is_file() or path.read_text(encoding='utf-8')!=body:bad.append(str(path.relative_to(ROOT)))
        else:path.parent.mkdir(parents=True,exist_ok=True);path.write_text(body,encoding='utf-8')
    existing=set((ROOT/'adapters'/'codex'/'agents').glob('*.toml'))|set((ROOT/'adapters'/'claude'/'agents').glob('*.md'))
    bad.extend(str(p.relative_to(ROOT)) for p in sorted(existing-expected))
    if bad:print('Adapter drift / obsolete adapters: '+', '.join(bad),file=sys.stderr);return 1
    print(f'{len(expected)} adapters synchronized');return 0
if __name__=='__main__':sys.exit(main())
