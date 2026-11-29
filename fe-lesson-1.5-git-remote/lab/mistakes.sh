. ./lib.sh
W=/tmp/mahara-g5; rm -rf $W/m1 && mkdir $W/m1 && cd $W/m1
git init -q -b main; git config user.name "Demo Learner"; git config user.email "demo@example.com"
printf 'a\n' > a.txt; git add a.txt; git commit -q -m "First"
run git push origin main
run git remote add origin $W/shop.git
run git push origin main
cd $W; rm -rf m2; mkdir m2; printf 'x\n' > m2/x.txt
run git clone $W/shop.git m2
run git clone $W/nothing.git m3
cd $W/me
run git remote remove origin
run git remote -v
run git push
