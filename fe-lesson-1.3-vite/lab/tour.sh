export PATH=/home/sandbox/.npm/_npx/bac97da9607b7ef2/node_modules/node/bin:$PATH
. ./lib.sh
cd /tmp/mahara-vite/hello-vite
run ls src
run ls public
run head -n 3 src/main.js
run head -n 12 .gitignore
