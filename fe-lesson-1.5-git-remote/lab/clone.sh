. ./lib.sh
W=/tmp/mahara-g5; cd $W
run git clone $W/shop.git friend
cd friend; git config user.name "Friend"; git config user.email "friend@example.com"
run git log --oneline
run git remote -v
printf '<p>Open daily</p>\n' >> index.html
run git commit -am "Add opening hours"
run git push
cd $W/me
run git status
run git fetch
run git status
run git log --oneline origin/main
run git pull
run git log --oneline
