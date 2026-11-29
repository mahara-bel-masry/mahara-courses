. ./lib.sh
rm -rf /tmp/mahara-demo && mkdir -p /tmp/mahara-demo && cd /tmp/mahara-demo
run mkdir my project
run ls
run mkdir "my project 2"
run ls
run cd my
run pwd
run touch Index.html
run ls
run cat index.html
run rm nothing.txt
run cd ..
run cd project
run pwd
run cd ..
echo '$ cd Project'
cd Project 2>&1 | sed "s#^.*cd:#bash: cd:#"
