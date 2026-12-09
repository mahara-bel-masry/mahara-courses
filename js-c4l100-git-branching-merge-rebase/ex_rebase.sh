#!/bin/bash
. "$(dirname "$0")/lib.sh"
newrepo /tmp/w1001/rebase
commit "add app" app.js 'const rate = 10;'
commit "add total" total.js 'export const total = 0;'
git checkout -q -b feature
commit "add names" names.js 'export const names = [];'
commit "add format" format.js 'export const format = String;'
commit "add check" check.js 'export const ok = true;'
git checkout -q main
commit "add readme" README.md 'lesson one hundred'
commit "add label" label.js 'export const label = "rate";'
base_before=$(git merge-base main feature)
commits_before=$(git rev-list --count main..feature)
git checkout -q feature
git rebase -q main
base_after=$(git merge-base main feature)
echo "commits_before=$commits_before"
echo "commits_after=$(git rev-list --count main..feature)"
echo "base_moved=$([ "$base_before" != "$base_after" ] && echo true || echo false)"
echo "linear=$([ "$(git rev-list --count --merges main..feature)" = "0" ] && echo true || echo false)"
echo "main_commits=$(git rev-list --count main)"
