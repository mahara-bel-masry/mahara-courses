// exp_payload: the measured mistake: the code looked right, the payload said otherwise.
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('buggy_shop.html');
  let posted = null;
  let rejected = false;
  cdp.on('Network.requestWillBeSent', m => {
    if (m.params.request.method === 'POST') posted = m.params.request.postData;
  });
  cdp.on('Network.responseReceived', m => {
    if (m.params.response.url.endsWith('/api/cart') && m.params.response.status >= 400) rejected = true;
  });
  await cdp.send('Network.enable', {}, sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  await cdp.send('Runtime.evaluate', { expression: "document.getElementById('add').click()" }, sessionId);
  await new Promise(r => setTimeout(r, 700));
  const keys = Object.keys(JSON.parse(posted));
  if (rejected && !keys.includes('item')) console.log('failing the server rejected the cart because the payload named the wrong field');
  console.log('the fix is reading the payload in the request not the code that built it');
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
