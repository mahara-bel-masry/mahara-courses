export PATH=/home/sandbox/.npm/_npx/bac97da9607b7ef2/node_modules/node/bin:$PATH
. ./lib.sh
cd /tmp/mahara-vite/hello-vite
run npm run
run npm run build
setsid npm run preview -- --port 5198 --strictPort > /tmp/mahara-vite/preview.log 2>&1 &
for i in 1 2 3 4 5 6 7 8; do curl -s -o /dev/null http://127.0.0.1:5198/ && break; sleep 1; done
echo '$ npm run preview -- --port 5198 --strictPort   (in terminal 1)'
cat /tmp/mahara-vite/preview.log
echo '$ curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:5198/   (terminal 2)'
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:5198/
pkill -f 'vite preview' 2>/dev/null; sleep 1
run npm install dayjs
run cat package.json
run npm install --save-dev picocolors
run cat package.json
run npm ls
run npm uninstall dayjs picocolors
run cat package.json
