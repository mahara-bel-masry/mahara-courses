#!/bin/bash
. "$(dirname "$0")/lib.sh"
newrepo /tmp/w1001/cherry
commit "add app" app.js 'const rate = 10;'
commit "add total" total.js 'export const total = 0;'
git checkout -q -b feature
commit "add names" names.js 'export const names = [];'
commit "add format" format.js 'export const format = String;'
commit "add check" check.js 'export const ok = true;'
git checkout -q main
before=$(git rev-list --count main)
pick=$(git log feature --grep="add format" --format=%H -n 1)
git cherry-pick "$pick" >/dev/null 2>&1
after=$(git rev-list --count main)
echo "commits_before=$before"
echo "commits_after=$after"
echo "commits_added=$((after-before))"
echo "feature_commits=$(git rev-list --count main..feature)"
echo "picked_files=$(git show --name-only --format= "$pick" | wc -l | tr -d ' ')"
