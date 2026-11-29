. ./lib.sh
W=/tmp/mahara-g5; cd $W/me
run git init --bare -b main $W/shop.git
run git remote -v
run git remote add origin $W/shop.git
run git remote -v
run git push -u origin main
run git status
run git branch -vv
run git ls-remote origin
