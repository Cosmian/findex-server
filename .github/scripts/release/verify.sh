#!/usr/bin/env bash
set -euo pipefail

python3 .github/scripts/release/version.py verify
cargo metadata --locked --format-version 1 >/dev/null
