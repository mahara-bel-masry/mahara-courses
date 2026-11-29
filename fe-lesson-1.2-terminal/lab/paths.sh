. ./lib.sh
rm -rf /tmp/mahara-demo && mkdir -p /tmp/mahara-demo && cd /tmp/mahara-demo
mkdir -p shop/src/css shop/docs/notes shop/public
touch shop/src/css/style.css shop/docs/notes/ideas.txt shop/public/logo.svg
cd shop/src/css
run pwd
run ls
run cd ..
run pwd
run cd css
run cd ../../docs
run pwd
run ls
run cd notes
run ls
run cd ../../public
run pwd
run ls
run cd /tmp/mahara-demo/shop/src
run pwd
run cd /tmp/mahara-demo/shop/docs/notes
run pwd
run cat ../../public/logo.svg
run_eval() { printf '$ %s\n' "$1"; eval "$1"; }
run_eval 'cd ~'
run pwd
