. ./lib.sh
rm -rf /tmp/mahara-git4 && mkdir /tmp/mahara-git4 && cd /tmp/mahara-git4
git init -q -b main; git config user.name "Demo Learner"; git config user.email "demo@example.com"
printf 'line one\nline two\n' > notes.txt
git add notes.txt; git commit -q -m "Add notes"
run git log
printf 'line one\nline two\nline three\n' > notes.txt
run git add notes.txt
printf 'line one\nline two\nline three\nline four\n' > notes.txt
run git status
run git diff
run git diff --staged
run git restore --staged notes.txt
run git status --short
printf 'line one\nline three\n' > notes.txt
run git diff
git checkout -q notes.txt 2>/dev/null
printf 'x\n' > keep.log
git add keep.log; git commit -q -m "Track keep.log"
printf '*.log\n' > .gitignore
printf 'y\n' > keep.log
printf 'z\n' > new.log
run git status --short
run git restore new.log
run git switch nobranch
run git merge main
run git branch
