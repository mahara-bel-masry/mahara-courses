. ./lib.sh
rm -rf /tmp/mahara-demo && mkdir -p /tmp/mahara-demo && cd /tmp/mahara-demo
run mkdir a b
run touch a/one.txt
run cp a/one.txt b
run ls b
run ls a
run mv a/one.txt b/two.txt
run ls a
run ls b
printf 'first\n' > a/x.txt
printf 'second\n' > b/x.txt
run cp a/x.txt b/x.txt
run cat b/x.txt
printf 'third\n' > a/y.txt
printf 'fourth\n' > b/y.txt
run mv a/y.txt b/y.txt
run cat b/y.txt
run ls a
