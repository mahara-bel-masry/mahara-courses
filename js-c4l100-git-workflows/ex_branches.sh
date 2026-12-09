#!/bin/bash
. "$(dirname "$0")/lib.sh"
newrepo /tmp/w1001/branches
commit "add app" app.js 'const rate = 10;'
commit "add total" total.js 'export const total = 0;'
git checkout -q -b feature
commit "add names" names.js 'export const names = [];'
commit "add format" format.js 'export const format = String;'
commit "add check" check.js 'export const ok = true;'
git checkout -q main
commit "add readme" README.md 'lesson one hundred'
git checkout -q -b hotfix
commit "fix rate" rate.js 'export const rate = 12;'
commit "fix label" label.js 'export const label = "rate";'
git checkout -q main
echo "branches=$(git branch --format='%(refname:short)' | wc -l | tr -d ' ')"
echo "main_commits=$(git rev-list --count main)"
echo "feature_only=$(git rev-list --count main..feature)"
echo "hotfix_only=$(git rev-list --count main..hotfix)"
echo "files_on_main=$(git ls-tree --name-only main | wc -l | tr -d ' ')"
echo "total_commits=$(git rev-list --count --all)"
