// dv_headers: request and response headers of the document request, as the page saw them.
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('shop.html');
  let seen = null;
  cdp.on('Network.responseReceived', m => {
    if (m.params.type === 'Document') seen = m.params.response;
  });
  await cdp.send('Network.enable', {}, sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  await new Promise(r => setTimeout(r, 300));
  const mode = seen.headers['x-shop-mode'] || seen.headers['X-Shop-Mode'];
  const ctype = seen.headers['content-type'] || seen.headers['Content-Type'];
  console.log('the response carried content-type ' + String(ctype).split(';')[0]);
  console.log('the response carried x-shop-mode ' + mode);
  console.log('the headers traveled with the response not with the code');
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
