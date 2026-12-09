#!/bin/bash
. "$(dirname "$0")/lib.sh"
newrepo /tmp/w1001/conflict
printf 'rate = 10\nlabel = basic\n' > config.txt
stamp; git add config.txt; git commit -q -m "add config"
git checkout -q -b fast
printf 'rate = 12\nlabel = basic\n' > config.txt
stamp; git add config.txt; git commit -q -m "raise rate"
git checkout -q main
git checkout -q -b slow
printf 'rate = 15\nlabel = basic\n' > config.txt
stamp; git add config.txt; git commit -q -m "raise rate more"
git checkout -q fast
git merge slow >/dev/null 2>&1 || true
echo "conflicts=$(git diff --name-only --diff-filter=U | wc -l | tr -d ' ')"
echo "markers=$(grep -c '^<<<<<<<\|^=======\|^>>>>>>>' config.txt)"
echo "lines_in_file=$(wc -l < config.txt | tr -d ' ')"
echo "merge_in_progress=$([ -f .git/MERGE_HEAD ] && echo true || echo false)"
