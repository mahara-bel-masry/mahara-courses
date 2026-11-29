export PATH=/home/sandbox/.npm/_npx/bac97da9607b7ef2/node_modules/node/bin:$PATH
. ./lib.sh
cd /tmp/mahara-vite
rm -rf empty && mkdir empty && cd empty
run npm run dev
cd /tmp/mahara-vite/hello-vite
run npm run nothing
echo '$ rm -rf node_modules   (then npm install again restores it from package-lock.json)'
rm -rf node_modules
echo '$ ls node_modules'
ls node_modules 2>&1
run npm ci
echo '$ ls node_modules | wc -l'; ls node_modules | wc -l
