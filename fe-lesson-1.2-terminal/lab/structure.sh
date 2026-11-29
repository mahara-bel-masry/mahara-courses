. ./lib.sh
rm -rf /tmp/mahara-demo && mkdir -p /tmp/mahara-demo && cd /tmp/mahara-demo
run mkdir nile-shop
run cd nile-shop
run mkdir src
run mkdir public
run mkdir docs
run touch README.md
run touch src/index.html
run touch src/style.css
run touch src/app.js
run cp src/style.css public/style.css
run mv src/app.js src/main.js
run ls -R
