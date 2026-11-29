. ./lib.sh
rm -rf /tmp/mahara-git3 && mkdir /tmp/mahara-git3 && cd /tmp/mahara-git3
run git status
run git init -b main
git config user.name "Demo Learner"; git config user.email "demo@example.com"
run git commit -m "nothing here"
printf 'a\n' > a.txt
run git commit -m "forgot to add"
run git add b.txt
git add a.txt; git commit -q -m "First"
printf 'b\n' > a.txt
run git commit -am "Second"
run git restore --source=HEAD~1 a.txt
run cat a.txt
run git status --short
