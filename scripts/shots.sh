#!/usr/bin/env bash
# Build the site with pages in review shown, then take phone screenshots of
# one page, light and dark, into site/.shots/<kind>-<slug>/ (ignored by git).
#
#   scripts/shots.sh decisions/add-a-cache
#
# A lock makes concurrent runs wait for each other, since they share site/dist.
set -euo pipefail
page="${1:?usage: scripts/shots.sh decisions/<slug> | drills/<slug>}"
cd "$(dirname "$0")/../site"
if [ -z "${LB_CHROMIUM:-}" ]; then
  found="$(ls -d "$HOME"/.cache/ms-playwright/chromium-*/chrome-linux*/chrome 2>/dev/null | sort | tail -1 || true)"
  [ -n "$found" ] && export LB_CHROMIUM="$found"
fi
exec 9>.build.lock
flock 9
LB_SHOW_DRAFTS=1 npm run -s build >/dev/null
node scripts/shots.mjs "$page"
node scripts/shots.mjs "$page" --dark
