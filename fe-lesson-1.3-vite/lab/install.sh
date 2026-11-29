export PATH=/home/sandbox/.npm/_npx/bac97da9607b7ef2/node_modules/node/bin:$PATH
. ./lib.sh
cd /tmp/mahara-vite/hello-vite
run ls
run npm install
run ls
echo '$ ls node_modules | wc -l'; ls node_modules | wc -l
run head -c 420 package-lock.json
echo
run npm ls
run cat package.json
