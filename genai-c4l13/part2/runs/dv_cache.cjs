// dv_cache: repeat requests come from the cache; the tools' disable-cache switch sends them back to the network.
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('shop.html');
  const events = [];
  cdp.on('Network.responseReceived', m => {
    const r = m.params.response;
    if (r.url.endsWith('style.css')) events.push((r.fromDiskCache || r.fromMemoryCache) ? 'from cache' : 'from network');
  });
  await cdp.send('Network.enable', {}, sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  await new Promise(r => setTimeout(r, 400));
  await cdp.send('Runtime.enable', {}, sessionId);
  await cdp.send('Runtime.evaluate', { expression: "fetch('style.css').then(r=>r.text())", awaitPromise: true }, sessionId);
  await cdp.send('Network.setCacheDisabled', { cacheDisabled: true }, sessionId);
  await cdp.send('Runtime.evaluate', { expression: "fetch('style.css').then(r=>r.text())", awaitPromise: true }, sessionId);
  await new Promise(r => setTimeout(r, 300));
  console.log('first visit style.css ' + events[0]);
  console.log('repeat request style.css ' + events[1]);
  console.log('with cache disabled style.css ' + events[2]);
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
