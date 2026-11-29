export PATH=/home/sandbox/.npm/_npx/bac97da9607b7ef2/node_modules/node/bin:$PATH
cd /downloads/fe-c1l1; mkdir -p run2
node --version > run2/versions.log; echo "playwright: $(node -e "console.log(require('./node_modules/playwright/package.json').version)")" >> run2/versions.log; google-chrome --version >> run2/versions.log
run(){ scn=$1; site=$2; shift 2; for i in 1 2 3; do env "$@" PORT=8099 node assets/server.mjs $site > run2/server_${scn}_run$i.out 2>&1 & sp=$!; sleep 1; cp assets/timeline.mjs ./timeline.mjs; node timeline.mjs http://127.0.0.1:8099/ > run2/timeline_${scn}_run$i.out 2>run2/err_$scn$i.txt; kill $sp; sleep 0.5; done; }
run normal site X=1
run slow_css site DELAY_CSS=1500
run head_blocking site_head DELAY_JS=1500
run head_defer site_defer DELAY_JS=1500
run body_script_delay site DELAY_JS=1500
echo FINISHED > run2/done.txt
