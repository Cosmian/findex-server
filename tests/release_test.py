# -*- coding: utf-8 -*-
"""Tests for Findex release version preparation and validation."""

import os
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / '.github/scripts/release/version.py'
FILES = (
    'Cargo.toml',
    'Cargo.lock',
    'CHANGELOG.md',
    'Dockerfile',
    'crate/cli/Cargo.toml',
    'crate/findex_client/Cargo.toml',
    'crate/server/Cargo.toml',
    'crate/structs/Cargo.toml',
    'crate/test_findex_server/Cargo.toml',
    'documentation/docs/quick_start.md',
)


class ReleaseTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in FILES:
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
        with (self.root / 'Cargo.toml').open('rb') as file:
            self.old = tomllib.load(file)['workspace']['package']['version']
        major, minor, patch = self.old.split('.')
        self.new = f'{major}.{minor}.{int(patch) + 1}'

    def run_version(self, action, old=None, new=None):
        return subprocess.run(
            [sys.executable, str(SCRIPT), action],
            cwd=self.root,
            env=os.environ
            | {'OLD_VERSION': old or self.old, 'NEW_VERSION': new or self.new},
            text=True,
            capture_output=True,
        )

    def finish_metadata(self):
        for name in ('Cargo.lock', 'CHANGELOG.md'):
            path = self.root / name
            path.write_text(path.read_text().replace(self.old, self.new))

    def test_prepare_and_verify_preserves_unrelated_dependencies(self):
        path = self.root / 'crate/structs/Cargo.toml'
        path.write_text(
            path.read_text()
            + f'\n[dev-dependencies.unrelated]\nversion = "{self.old}"\n'
        )
        result = self.run_version('prepare')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(f'version = "{self.old}"', path.read_text())
        self.finish_metadata()
        result = self.run_version('verify')
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_rejects_wrong_current_version(self):
        self.assertNotEqual(self.run_version('prepare', old='0.0.0').returncode, 0)

    def test_rejects_stale_lockfile_and_changelog(self):
        self.assertEqual(self.run_version('prepare').returncode, 0)
        self.assertNotEqual(self.run_version('verify').returncode, 0)
        self.finish_metadata()
        path = self.root / 'CHANGELOG.md'
        path.write_text(path.read_text().replace(self.new, self.old))
        self.assertNotEqual(self.run_version('verify').returncode, 0)

    def test_rejects_partial_download_version(self):
        self.assertEqual(self.run_version('prepare').returncode, 0)
        self.finish_metadata()
        path = self.root / 'documentation/docs/quick_start.md'
        text = path.read_text().replace(f'_{self.new}-1', f'_{self.old}-1', 1)
        path.write_text(text)
        self.assertNotEqual(self.run_version('verify').returncode, 0)

    def test_already_prepared_release_verifies_without_prepare(self):
        result = self.run_version('verify', new=self.old)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_rejects_changelog_entry_above_title(self):
        self.assertEqual(self.run_version('prepare').returncode, 0)
        self.finish_metadata()
        path = self.root / 'CHANGELOG.md'
        text = path.read_text()
        title, entries = text.split('\n## [', 1)
        path.write_text(f'## [{entries}\n{title}\n')
        result = self.run_version('verify')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('# Changelog', result.stderr)

    def test_prepare_script_is_a_no_op_when_already_prepared(self):
        result = subprocess.run(
            ['bash', str(SCRIPT.with_name('prepare.sh'))],
            cwd=self.root,
            env=os.environ | {'OLD_VERSION': self.old, 'NEW_VERSION': self.old},
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        for name in FILES:
            self.assertEqual(
                (self.root / name).read_bytes(), (ROOT / name).read_bytes(), name
            )


if __name__ == '__main__':
    unittest.main()
