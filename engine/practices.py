"""Route the canonical practice table and check decisions in the single mission report."""
from copy import deepcopy
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GATE = 'ui-practices'
FIELDS = ('id', 'level', 'triggers', 'context', 'do', 'avoid', 'why', 'limit', 'verify', 'sources')


def read_practices(text):
    catalog = {}
    owner = skill = None
    for line in text.splitlines():
        if line.startswith('## '):
            owner, skill = line[3:].split(' · ')
            if not all(re.fullmatch('[a-z0-9-]+', name) for name in (owner, skill)):
                raise ValueError('invalid owner or skill')
            if not (ROOT / 'agents' / (owner + '.md')).is_file() or not (ROOT / 'skills' / skill / 'SKILL.md').is_file():
                raise ValueError('unknown agent or skill')
        elif line.startswith('|') and not line.startswith(('| ID |', '|---')):
            values = [part.strip() for part in line.strip('|').split('|')]
            if len(values) != len(FIELDS) or not all(values) or not owner:
                raise ValueError('incomplete UI practice')
            row = dict(zip(FIELDS, values))
            key = row.pop('id')
            if not re.fullmatch('[A-Z]{2,3}-[0-9]{2}', key) or key in catalog:
                raise ValueError('invalid or duplicate UI practice ' + key)
            if row['level'] not in {'N', 'B', 'C', 'E'}:
                raise ValueError('unknown UI practice level ' + key)
            row['sources'] = re.findall(r'\((https://[^)\s]+)\)', row['sources'])
            if not row['sources']:
                raise ValueError('missing source for ' + key)
            row['triggers'] = row['triggers'].split()
            catalog[key] = dict(row, owner=owner, skill=skill)
    if not catalog:
        raise ValueError('UI practice register is empty')
    return catalog


CATALOG = read_practices((ROOT / 'knowledge/ui-practices.md').read_text(encoding='utf-8'))


def select_practices(tags, platform):
    selected = {}
    for key, row in CATALOG.items():
        if not tags.intersection(row['triggers']):
            continue
        if platform == 'web' and row['skill'] == 'mobile-platform':
            continue
        if platform == 'native' and row['skill'] in {'responsive-web', 'accessibility'}:
            # The accessibility rows here are scoped to web semantics or WCAG Web.
            # The existing native accessibility gate remains mandatory.
            continue
        selected[key] = deepcopy(row)
    return selected


def draft_decisions(plan):
    return {key: {'status': 'UNVERIFIED', 'reason': '', 'paths': []}
            for key in plan['practices']}


def check_decisions(plan, gate):
    """Match every decision to the retained plan and checked artifacts, never infer visual quality."""
    rows = gate.get('decisions')
    if not isinstance(rows, dict) or rows.keys() != plan['practices'].keys():
        raise ValueError('missing or unexpected UI practices')
    available = {e['path'] for e in gate['evidence']}
    statuses = {status: 0 for status in ('PASS', 'FAIL', 'ADAPTED', 'OUT_OF_SCOPE', 'UNVERIFIED')}
    for key, row in rows.items():
        if not isinstance(row, dict) or set(row) != {'status', 'reason', 'paths'}:
            raise ValueError('invalid decision ' + key)
        status, paths = row['status'], row['paths']
        level = plan['practices'][key]['level']
        if status not in {'PASS', 'FAIL', 'ADAPTED', 'OUT_OF_SCOPE', 'UNVERIFIED'}:
            raise ValueError('invalid practice status ' + key)
        if level == 'N' and status == 'ADAPTED':
            raise ValueError('normative criterion cannot be waived ' + key)
        if level == 'E' and status == 'FAIL':
            raise ValueError('aesthetic preference alone cannot block ' + key)
        if not isinstance(row['reason'], str) or (status != 'UNVERIFIED' and not row['reason'].strip()):
            raise ValueError('decision rationale required ' + key)
        if (not isinstance(paths, list) or not all(isinstance(p, str) for p in paths)
                or len(paths) != len(set(paths)) or set(paths) - available
                or (status != 'UNVERIFIED' and not paths)):
            raise ValueError('invalid decision evidence ' + key)
        statuses[status] += 1
    expected = 'FAIL' if statuses['FAIL'] else 'UNVERIFIED' if statuses['UNVERIFIED'] else 'PASS'
    if gate['status'] != expected:
        raise ValueError('UI practice gate must reflect its decisions: ' + expected)

    return {'planned': len(rows), 'in_scope': len(rows) - statuses['OUT_OF_SCOPE'], 'by_status': statuses}
