"""Install Codex roles as regular files, preserving unrelated and edited profiles."""
import hashlib
import json
import os
from pathlib import Path
import tempfile


def digest(data):
    return hashlib.sha256(data).hexdigest()


def replace_file(path, data):
    # A same-directory rename replaces a legacy link, never its target.
    tmp = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
    staged = Path(tmp.name)
    try:
        with tmp:
            tmp.write(data)
        staged.replace(path)
    finally:
        staged.unlink(missing_ok=True)


def sync_codex(sources, home, *, check):
    directory = home / "agents"
    manifest = home / ".frontend-intelligence-agents.json"
    if directory.is_symlink() or manifest.is_symlink():
        raise ValueError("Refusing a linked agents directory or installation manifest")
    previous = json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else {}
    if not isinstance(previous, dict):
        raise ValueError("Invalid Codex installation manifest")

    expected = {}
    pending = {}
    # Preflight the entire set before changing any installed profile.
    for source in sources:
        name = source.name
        target = directory / name
        data = source.read_bytes()
        expected[name] = digest(data)
        if target.is_symlink():
            if (directory / target.readlink()).resolve() != source.resolve():
                raise ValueError(f"Unrelated link: {target}")
        elif target.is_file():
            current = digest(target.read_bytes())
            if current == expected[name]:
                continue
            if previous.get(name) != current:
                raise ValueError(f"Unmanaged or locally edited profile: {target}")
        elif target.exists():
            raise ValueError(f"Unexpected profile type: {target}")
        pending[target] = data

    obsolete = previous.keys() - expected.keys()
    if obsolete:
        raise ValueError("Review retired profiles and manifest entries: " + ", ".join(sorted(obsolete)))
    if check:
        if pending or previous != expected:
            raise ValueError("Codex installation missing, linked or outdated. Run --install-codex")
    else:
        directory.mkdir(mode=0o700, parents=True, exist_ok=True)
        for target, data in pending.items():
            replace_file(target, data)
        if previous != expected:
            replace_file(manifest, (json.dumps(expected, indent=2, sort_keys=True) + "\n").encode())
    print(f"{len(expected)} Codex profiles synchronized in {directory}")


def codex_home():
    return Path(os.environ.get("CODEX_HOME") or "~/.codex").expanduser()
