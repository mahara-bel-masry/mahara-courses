// dv_payload: the POST body the page sent, read from the network stream itself.
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('shop.html');
  let posted = null;
  cdp.on('Network.requestWillBeSent', m => {
    if (m.params.request.method === 'POST') posted = m.params.request.postData;
  });
  await cdp.send('Network.enable', {}, sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  await cdp.send('Runtime.evaluate', { expression: "document.getElementById('add').click()" }, sessionId);
  await new Promise(r => setTimeout(r, 700));
  const j = JSON.parse(posted);
  console.log('the network tab saw a post to /api/cart');
  console.log('the payload carried item ' + j.item);
  console.log('the payload carried qty ' + (j.qty === 2 ? 'two' : j.qty));
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
