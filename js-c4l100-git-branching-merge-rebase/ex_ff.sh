#!/bin/bash
. "$(dirname "$0")/lib.sh"
newrepo /tmp/w1001/ff
commit "add app" app.js 'const rate = 10;'
commit "add total" total.js 'export const total = 0;'
git checkout -q -b topic
commit "add names" names.js 'export const names = [];'
git checkout -q main
before=$(git rev-list --count main)
git merge -q --ff-only topic
after=$(git rev-list --count main)
echo "commits_before=$before"
echo "commits_after=$after"
echo "commits_added=$((after-before))"
echo "merge_commits=$(git rev-list --count --merges main)"
