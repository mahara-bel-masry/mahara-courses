// exp_cache: the measured mistake: an edit that never ran because the cache kept the old file.
// The script edits app.js between two requests, reads fromCache and the served body on the
// second request, and prints the failing line only when the old copy is what actually came back.
const fs = require('fs');
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('shop.html');
  const appFile = __dirname + '/proj_net/site/app.js';
  const original = fs.readFileSync(appFile, 'utf8');
  const edited = original + '\n// edited while the tools watched\n';
  const hits = [];
  cdp.on('Network.responseReceived', m => {
    const r = m.params.response;
    if (r.url.endsWith('/app.js')) hits.push((r.fromDiskCache || r.fromMemoryCache) ? 'from cache' : 'from network');
  });
  try {
    await cdp.send('Network.enable', {}, sessionId);
    await cdp.send('Page.navigate', { url }, sessionId);
    await cdp.once('Page.loadEventFired', sessionId);
    await new Promise(r => setTimeout(r, 300));
    fs.writeFileSync(appFile, edited);
    const r2 = await cdp.send('Runtime.evaluate', { expression: "fetch('app.js').then(r=>r.text())", awaitPromise: true, returnByValue: true }, sessionId);
    const oldServed = hits[hits.length - 1] === 'from cache' && r2.result.value === original;
    if (oldServed) {
      console.log('second request from cache with the old copy');
      console.log('failing the edited script never ran because the cache kept serving the old one');
    }
    await cdp.send('Network.setCacheDisabled', { cacheDisabled: true }, sessionId);
    const r3 = await cdp.send('Runtime.evaluate', { expression: "fetch('app.js').then(r=>r.text())", awaitPromise: true, returnByValue: true }, sessionId);
    const newServed = hits[hits.length - 1] === 'from network' && r3.result.value === edited;
    if (newServed) console.log('with cache disabled the request came from network with the new copy');
    console.log('the fix is disabling the cache while the tools are open');
  } finally {
    fs.writeFileSync(appFile, original);
  }
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
