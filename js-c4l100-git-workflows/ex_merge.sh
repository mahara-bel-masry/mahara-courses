#!/bin/bash
. "$(dirname "$0")/lib.sh"
newrepo /tmp/w1001/merge
commit "add app" app.js 'const rate = 10;'
commit "add total" total.js 'export const total = 0;'
git checkout -q -b feature
commit "add names" names.js 'export const names = [];'
commit "add format" format.js 'export const format = String;'
git checkout -q main
commit "add readme" README.md 'lesson one hundred'
before=$(git rev-list --count main)
git merge -q --no-ff -m "merge feature" feature
after=$(git rev-list --count main)
echo "merge_commits=$(git rev-list --count --merges main)"
echo "commits_before=$before"
echo "commits_after=$after"
echo "commits_added=$((after-before))"
echo "files_after=$(git ls-tree --name-only main | wc -l | tr -d ' ')"
