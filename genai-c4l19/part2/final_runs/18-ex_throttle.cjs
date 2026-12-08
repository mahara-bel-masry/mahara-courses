const cfg = require('../proj/config.js');
const { launch, sleep } = require('../proj/cdp.js');
async function timeLoad(cdp, url) {
  const t0 = Date.now();
  await cdp.send('Page.navigate', { url: url });
  let initial = null;
  for (let i = 0; i < 400; i += 1) {
    await sleep(25);
    const r = await cdp.send('Runtime.evaluate', { expression: "document.getElementById('status').textContent", returnByValue: true });
    const v = String(r.result.result.value);
    if (initial === null) { initial = v; continue; }
    if (v !== initial && v.length > 0) { break; }
  }
  return Date.now() - t0;
}
(async function () {
  const srv = require('../proj/server.js');
  const server = await srv.start(cfg.port);
  const cdp = await launch(9341);
  await cdp.send('Runtime.enable');
  await cdp.send('Network.enable');
  await cdp.send('Page.enable');
  const base = await timeLoad(cdp, cfg.url);
  await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 400, downloadThroughput: -1, uploadThroughput: -1 });
  const slow = await timeLoad(cdp, cfg.url);
  cdp.close();
  server.close();
  console.log('exit_code=0');
  console.log('latency_added=400');
  console.log('baseline_under_600=' + (base < 600 ? 'yes' : 'no'));
  console.log('throttled_over_1200=' + (slow > 1200 ? 'yes' : 'no'));
  console.log('slower=' + (slow > base ? 'yes' : 'no'));
  console.log('extra_wait_ge_600=' + (slow - base >= 600 ? 'yes' : 'no'));
})().catch(function (e) { console.log('exit_code=1'); console.log('error=' + e.message); });
