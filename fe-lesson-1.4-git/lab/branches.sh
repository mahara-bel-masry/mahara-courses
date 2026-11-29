. ./lib.sh
rm -rf /tmp/mahara-git2 && mkdir /tmp/mahara-git2 && cd /tmp/mahara-git2
git init -q -b main; git config user.name "Demo Learner"; git config user.email "demo@example.com"
printf '<h1>Hello</h1>\n' > index.html
git add index.html; git commit -q -m "Add index page"
run git switch -c menu
printf '<h1>Hello</h1>\n<ul><li>Bread</li></ul>\n' > index.html
run git commit -am "Add menu list"
run git log --oneline
run git switch main
run cat index.html
run git merge menu
run cat index.html
run git log --oneline
run git branch
