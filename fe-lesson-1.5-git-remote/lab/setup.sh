# prepare: a local repository with two commits (the state at the end of lesson 1.4), not logged
. ./lib.sh
W=/tmp/mahara-g5; rm -rf $W; mkdir -p $W/me && cd $W/me
git init -q -b main; git config user.name "Demo Learner"; git config user.email "demo@example.com"
printf '<h1>Hello</h1>\n' > index.html; git add index.html; git commit -q -m "Add index page"
printf '<h1>Hello</h1>\n<ul><li>Bread</li></ul>\n' > index.html; git commit -q -am "Add menu list"
