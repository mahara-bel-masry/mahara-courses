export PATH=/home/sandbox/.npm/_npx/bac97da9607b7ef2/node_modules/node/bin:$PATH
. ./lib.sh
cd /tmp/mahara-vite/hello-vite
rm -rf node_modules
echo '$ rm -rf node_modules   (then npm install, with package-lock.json present)'
echo '$ ls node_modules'; ls node_modules 2>&1
run npm install
echo '$ ls node_modules | wc -l'; ls node_modules | wc -l
echo '$ ls node_modules | grep lightningcss'; ls node_modules | grep lightningcss
