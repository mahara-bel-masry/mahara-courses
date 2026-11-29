. ./lib.sh
rm -rf /tmp/mahara-git && mkdir /tmp/mahara-git && cd /tmp/mahara-git
run git --version
run git init -b main
run git config user.name "Demo Learner"
run git config user.email "demo@example.com"
printf '<h1>Hello</h1>\n' > index.html
run git status
run git add index.html
run git status
run git commit -m "Add index page"
run git log --oneline
printf '<h1>Hello</h1>\n<p>Second line</p>\n' > index.html
run git diff
run git status
run git restore index.html
run git status
printf 'node_modules\n' > .gitignore
mkdir node_modules && touch node_modules/x.js
run git status --short
run git add .gitignore
run git commit -m "Ignore node_modules"
run git status --short
run git log --oneline
