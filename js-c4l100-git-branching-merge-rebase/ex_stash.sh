#!/bin/bash
. "$(dirname "$0")/lib.sh"
newrepo /tmp/w1001/stash
commit "add app" app.js 'const rate = 10;'
commit "add total" total.js 'export const total = 0;'
printf 'const rate = 12;\n' > app.js
git stash -q
echo "stash_count=$(git stash list | wc -l | tr -d ' ')"
echo "dirty_after_stash=$(git status --porcelain | wc -l | tr -d ' ')"
git stash pop -q
echo "restored_lines=$(git diff --numstat | awk '{s+=$1} END {print s+0}')"
echo "stash_after_pop=$(git stash list | wc -l | tr -d ' ')"
echo "files_changed=$(git status --porcelain | wc -l | tr -d ' ')"
