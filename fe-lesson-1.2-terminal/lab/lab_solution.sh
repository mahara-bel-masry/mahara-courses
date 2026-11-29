. ./lib.sh
rm -rf /tmp/mahara-demo && mkdir -p /tmp/mahara-demo && cd /tmp/mahara-demo
run mkdir lab
run cd lab
run mkdir src
run mkdir docs
run touch README.md
run touch src/index.html
run touch src/style.css
run cp src/style.css docs/style-copy.css
run mv docs/style-copy.css docs/old.css
run rm docs/old.css
run cp -r src src-backup
run ls -R
run rm -r src-backup
run ls -R
