. ./lib.sh
W=/tmp/mahara-g5; cd $W/me
run git switch -c offers
printf '<p>Offer</p>\n' >> index.html
run git commit -am "Add offer"
run git push -u origin offers
run git branch -r
run git branch -vv
cd $W/friend
run git fetch
run git branch -r
run git switch offers
run git log --oneline -1
