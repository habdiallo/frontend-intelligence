"""Declared product palettes and the OS preferences used to exercise them."""
import os
from pathlib import Path

from visual import req, strict_json

DEFAULT = 'multi-theme'
PALETTES = {'light-only': ('light',), 'dark-only': ('dark',), DEFAULT: ('light', 'dark')}


def validate_policy(value):
    req(isinstance(value, str) and value in PALETTES,
        'theme_policy must be light-only, dark-only or multi-theme')
    return value


def policy_of(contract):
    # A missing palette is never evidence that a product supports one theme.
    return validate_policy(contract.get('theme_policy', DEFAULT))


def project_policy(root, requested=None):
    """Only a user-owned, external preference or explicit input can opt in."""
    config = Path(os.environ.get('XDG_CONFIG_HOME') or Path.home() / '.config')
    if not config.is_absolute():
        config = Path.home() / '.config'
    path = config / 'frontend-intelligence' / 'theme-policies.json'
    if requested is not None:
        validate_policy(requested)
    if path.exists():
        choices = strict_json(path)
        req(isinstance(choices, dict), 'theme-policies.json must map absolute project roots to policies')
        key = str(Path(root).resolve())
        if key in choices:
            pinned = validate_policy(choices[key])
            req(requested is None or requested == pinned, 'project theme policy mismatch')
            return pinned
    return requested if requested is not None else DEFAULT


def palette_for(policy, preference):
    modes = PALETTES[validate_policy(policy)]
    req(preference in ('light', 'dark'), 'unknown OS color preference')
    return modes[0] if len(modes) == 1 else preference


def has_coverage(policy, contexts):
    """Each viewport and state needs all supported palettes under matching settings."""
    required = set(PALETTES[validate_policy(policy)])
    groups = {}
    for context in contexts:
        key = tuple(context[k] for k in ('width', 'height', 'locale', 'touch', 'motion'))
        groups.setdefault(key, set()).add(context['theme'])
    return bool(groups) and all(required <= prefs for prefs in groups.values())
