#!/usr/bin/env bash
# One-time setup for a fresh clone: turn on the repo's git hooks.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
git config core.hooksPath .githooks
echo "Hooks enabled (core.hooksPath=.githooks)."
command -v gitleaks >/dev/null 2>&1 || echo "Note: gitleaks not found. The pre-commit hook will run scripts/leak-scan.py only."
[ -f .leak-denylist ] || echo "Note: no .leak-denylist. Add private terms (one per line) that must never be committed; the file is git-ignored."
