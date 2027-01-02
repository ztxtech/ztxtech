#!/usr/bin/env bash
set -euo pipefail
cd output
for asset in "$@"; do
  test -s "$asset"
done
git add -f -- "$@"
if git diff --cached --quiet; then
  exit 0
fi
git config user.name 'github-actions[bot]'
git config user.email '41898282+github-actions[bot]@users.noreply.github.com'
git commit -m "Refresh $GITHUB_WORKFLOW [skip ci]"
git push origin HEAD:refs/heads/output
