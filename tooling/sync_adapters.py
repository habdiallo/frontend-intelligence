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
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Verify without writing')
    parser.add_argument('--install-codex', action='store_true',
                        help='Install or check regular profile files under CODEX_HOME')
    args = parser.parse_args()
    expected = dict(outputs())
    codex = ROOT / 'adapters' / 'codex' / 'agents'
    claude = ROOT / 'adapters' / 'claude' / 'agents'
    existing = set(codex.glob('*.toml')) | set(claude.glob('*.md'))
    bad = existing - expected.keys()
    for path, body in expected.items():
        if path.is_symlink():
            bad.add(path)
        elif args.check or args.install_codex:
            if not path.is_file() or path.read_text(encoding='utf-8') != body:
                bad.add(path)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body, encoding='utf-8')
    if bad or not expected:
        print('Adapter drift / obsolete adapters: ' +
              ', '.join(str(path.relative_to(ROOT)) for path in sorted(bad)), file=sys.stderr)
        return 1
    print(f'{len(expected)} adapters synchronized')
    if args.install_codex:
        from codex_profiles import codex_home, sync_codex
        try:
            sync_codex([path for path in expected if path.parent == codex],
                       codex_home(), check=args.check)
        except (OSError, ValueError, RuntimeError) as error:
            print(error, file=sys.stderr)
            return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
