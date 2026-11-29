. ./lib.sh
W=/tmp/mahara-g5
cd $W/friend; sed -i 's#<h1>Hello</h1>#<h1>Hello from Friend</h1>#' index.html; git commit -q -am "Change title (friend)"; run git push
cd $W/me; sed -i 's#<h1>Hello</h1>#<h1>Hello from me</h1>#' index.html; git commit -q -am "Change title (me)"
run git push
run git pull --no-rebase
run git status --short
run cat index.html
printf '<h1>Hello from both</h1>\n<ul><li>Bread</li></ul>\n<p>Open daily</p>\n' > index.html
run git add index.html
run git commit -m "Merge the two titles"
run git push
run git log --oneline --graph
