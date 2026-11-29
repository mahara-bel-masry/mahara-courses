export PATH=/home/sandbox/.npm/_npx/bac97da9607b7ef2/node_modules/node/bin:$PATH
. ./lib.sh
cd /tmp/mahara-vite/hello-vite
cp src/main.js /tmp/main.js.orig
setsid npm run dev -- --port 5197 --strictPort > /tmp/mahara-vite/dev2.log 2>&1 &
for i in 1 2 3 4 5 6 7 8 9 10; do curl -s -o /dev/null http://127.0.0.1:5197/ && break; sleep 1; done
echo '$ curl -s http://127.0.0.1:5197/src/main.js | grep "Get started"   (before the edit)'
curl -s http://127.0.0.1:5197/src/main.js | grep -c "Get started"
echo '$ (edit in the code editor: the text Get started becomes Hello Nile Bakery; here done with sed)'
sed -i 's/Get started/Hello Nile Bakery/' src/main.js
sleep 1
echo '$ curl -s http://127.0.0.1:5197/src/main.js | grep "Hello Nile Bakery"   (after the edit, no restart)'
curl -s http://127.0.0.1:5197/src/main.js | grep -o "Hello Nile Bakery" | head -1
echo '$ curl -s http://127.0.0.1:5197/src/main.js | grep "Get started"   (after the edit)'
curl -s http://127.0.0.1:5197/src/main.js | grep -c "Get started"
pkill -f 'vite --port 5197' 2>/dev/null; sleep 1
cp /tmp/main.js.orig src/main.js
run npm run build
echo '$ ls dist/assets   (third build, same code as the first)'
ls dist/assets
