"""Regression tests for the explicit Codex install and upgrade path."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CodexProfilesTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.home = self.root / "codex"
        self.dest = self.home / "agents"
        self.sources = self.root / "adapters/codex/agents"
        for name in ("tooling", "agents", "adapters"):
            shutil.copytree(ROOT / name, self.root / name)

    def cli(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, "-B", "tooling/sync_adapters.py", *args],
            cwd=self.root, env=dict(os.environ, CODEX_HOME=str(self.home)),
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0 if success else 1, result.stderr)
        return result.stderr

    def test_explicit_migration_and_nofollow_read(self):
        self.cli("--check")
        self.cli("--check", "--install-codex", success=False)
        self.assertFalse(self.home.exists())
        self.dest.mkdir(parents=True)
        profiles = list(self.sources.glob("*.toml"))
        self.assertTrue(profiles)
        for src in profiles:
            (self.dest / src.name).symlink_to(src)
        self.cli("--install-codex", "--check", success=False)
        self.cli("--install-codex")
        self.cli("--install-codex", "--check")
        for src in profiles:
            path = self.dest / src.name
            self.assertFalse(path.is_symlink())
            with os.fdopen(os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)), "rb") as f:
                self.assertEqual(f.read(), src.read_bytes())
        self.cli("--check")

    def test_update_after_profile_change_and_idempotence(self):
        self.cli("--install-codex")
        profile = next((self.root / "agents").glob("*.md"))
        target = self.dest / (profile.stem + ".toml")
        original = target.read_bytes()
        profile.write_bytes(profile.read_bytes() + b"\nNew mandate\n")
        self.cli("--install-codex", success=False)
        self.cli()
        self.cli("--install-codex", "--check", success=False)
        self.assertEqual(target.read_bytes(), original)
        self.cli("--install-codex")
        self.assertIn(b"New mandate", target.read_bytes())
        before = target.stat().st_ino
        self.cli("--install-codex")
        self.assertEqual(target.stat().st_ino, before)
        self.cli("--install-codex", "--check")

    def test_no_partial_migration_or_clobber(self):
        self.dest.mkdir(parents=True)
        first, *_, last = sorted(self.sources.glob("*.toml"))
        link = self.dest / first.name
        link.symlink_to(first)
        conflict = self.dest / last.name
        foreign = self.dest / "unrelated.toml"
        foreign.write_bytes(b"custom")
        conflict.symlink_to(foreign)
        self.cli("--install-codex", success=False)
        self.assertTrue(link.is_symlink())
        self.assertTrue(conflict.is_symlink())
        conflict.unlink()
        conflict.write_bytes(b"private")
        self.cli("--install-codex", success=False)
        self.assertEqual(conflict.read_bytes(), b"private")
        conflict.unlink()
        self.cli("--install-codex")
        conflict.write_bytes(b"edited")
        self.cli("--install-codex", success=False)
        self.assertEqual(conflict.read_bytes(), b"edited")
        self.assertEqual(foreign.read_bytes(), b"custom")

    def test_reject_linked_destination(self):
        self.home.mkdir()
        self.dest.symlink_to(self.sources, target_is_directory=True)
        self.cli("--install-codex", success=False)
        self.cli("--check")
