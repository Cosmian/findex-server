#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prepare and validate Findex release version references."""

import os
import re
import sys
import tomllib
from pathlib import Path

MANIFESTS = {
    'crate/cli/Cargo.toml': ('cosmian_findex_client', 'cosmian_findex_structs'),
    'crate/findex_client/Cargo.toml': ('cosmian_findex_structs',),
    'crate/server/Cargo.toml': ('cosmian_findex_structs',),
    'crate/structs/Cargo.toml': (),
    'crate/test_findex_server/Cargo.toml': (
        'cosmian_findex_client',
        'cosmian_findex_server',
    ),
}
DOWNLOAD_MARKERS = (
    'package.cosmian.com/findex-server/',
    'cosmian-findex-server_',
    'cosmian_findex_server-',
)


def manifest(path):
    with Path(path).open('rb') as file:
        return tomllib.load(file)


def replace(path, pattern, old, new):
    file = Path(path)
    text = file.read_text()
    pattern = pattern.replace('OLD_VERSION', re.escape(old))
    changed, count = re.subn(
        pattern, lambda match: match.group(1) + new + match.group(2), text
    )
    if count != 1:
        sys.exit(f'Expected exactly one version reference in {path}, found {count}.')
    file.write_text(changed)


def prepare(old, new):
    if manifest('Cargo.toml')['workspace']['package']['version'] != old:
        sys.exit('Workspace version does not match the current version.')
    replace(
        'Cargo.toml',
        r'(?ms)^(\[workspace\.package\][ \t]*\n(?:(?!\[)[^\n]*\n)*?version = ")OLD_VERSION(")$',
        old,
        new,
    )
    for path, dependencies in MANIFESTS.items():
        if path != 'crate/test_findex_server/Cargo.toml':
            replace(
                path,
                r'(?ms)^(\[package\][ \t]*\n(?:(?!\[)[^\n]*\n)*?version = ")OLD_VERSION(")$',
                old,
                new,
            )
        for dependency in dependencies:
            pattern = (
                rf'(?ms)^({dependency}\s*=\s*\{{[^}}]*?\bversion\s*=\s*")OLD_VERSION(")'
            )
            replace(path, pattern, old, new)
    replace('Dockerfile', r'(?m)^(LABEL version=")OLD_VERSION(")$', old, new)
    path = Path('documentation/docs/quick_start.md')
    lines = path.read_text().splitlines(keepends=True)
    changed = [
        (
            line.replace(old, new)
            if any(marker in line for marker in DOWNLOAD_MARKERS)
            else line
        )
        for line in lines
    ]
    if changed == lines:
        sys.exit('No Findex download references were updated.')
    path.write_text(''.join(changed))


def verify(version):
    if manifest('Cargo.toml')['workspace']['package']['version'] != version:
        sys.exit('Workspace version does not match the release version.')
    expected_names = set()
    for path, dependencies in MANIFESTS.items():
        data = manifest(path)
        package = data['package']
        expected_names.add(package['name'])
        expected = (
            {'workspace': True}
            if path == 'crate/test_findex_server/Cargo.toml'
            else version
        )
        if package['version'] != expected:
            sys.exit(f'{path} package version does not match.')
        for dependency in dependencies:
            if data['dependencies'][dependency]['version'] != version:
                sys.exit(f'{path} dependency {dependency} version does not match.')
    packages = manifest('Cargo.lock')['package']
    if any(
        not any(p['name'] == name and p['version'] == version for p in packages)
        for name in expected_names
    ):
        sys.exit('Cargo.lock workspace versions do not match.')
    if f'LABEL version="{version}"' not in Path('Dockerfile').read_text().splitlines():
        sys.exit('Dockerfile version does not match.')
    lines = [
        line
        for line in Path('documentation/docs/quick_start.md').read_text().splitlines()
        if any(marker in line for marker in DOWNLOAD_MARKERS)
    ]
    versions = [
        item
        for line in lines
        for item in re.findall(r'(?<![\d.])\d+\.\d+\.\d+(?![\d.])', line)
    ]
    if not versions or any(item != version for item in versions):
        sys.exit('Findex download versions do not match.')
    changelog = Path('CHANGELOG.md').read_text()
    if not changelog.startswith('# Changelog\n'):
        sys.exit('CHANGELOG.md must start with the "# Changelog" title.')
    heading = re.search(r'(?m)^## \[([^\]]+)\]', changelog)
    if not heading or heading.group(1) != version:
        sys.exit('The latest changelog entry does not match the release version.')


if __name__ == '__main__':
    action = sys.argv[1]
    new_version = os.environ['NEW_VERSION']
    if action == 'prepare':
        prepare(os.environ['OLD_VERSION'], new_version)
    elif action == 'verify':
        verify(new_version)
    else:
        sys.exit(f'Unknown action: {action}')
