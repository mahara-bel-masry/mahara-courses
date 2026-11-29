export PATH=/home/sandbox/.npm/_npx/bac97da9607b7ef2/node_modules/node/bin:$PATH
. ./lib.sh
cd /tmp/mahara-vite/hello-vite
echo '$ npm run dev -- --port 5199 --strictPort   (in terminal 1)'
setsid npm run dev -- --port 5199 --strictPort > /tmp/mahara-vite/dev.log 2>&1 &
PID=$!
for i in 1 2 3 4 5 6 7 8 9 10; do curl -s -o /dev/null http://127.0.0.1:5199/ && break; sleep 1; done
cat /tmp/mahara-vite/dev.log
echo '$ curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:5199/   (terminal 2)'
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:5199/
echo '$ curl -s http://127.0.0.1:5199/ | head -5'
curl -s http://127.0.0.1:5199/ | head -5
kill -- -$PID 2>/dev/null; pkill -f 'vite --port 5199' 2>/dev/null; sleep 1
echo '$ curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:5199/   (after stopping the server with kill, not Ctrl+C)'
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:5199/ || echo "no server (curl exit $?)"
