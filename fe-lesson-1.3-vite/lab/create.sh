export PATH=/home/sandbox/.npm/_npx/bac97da9607b7ef2/node_modules/node/bin:$PATH
. ./lib.sh
rm -rf /tmp/mahara-vite && mkdir -p /tmp/mahara-vite && cd /tmp/mahara-vite
run npm create vite@latest hello-vite -- --template vanilla --no-interactive
cd hello-vite
run ls -a
run cat package.json
run cat index.html
