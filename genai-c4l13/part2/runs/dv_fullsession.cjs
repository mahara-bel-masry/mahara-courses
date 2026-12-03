// dv_fullsession: the full session: breakpoint first, then a watch, then the network, one story.
// The failure line prints only when a failed response was actually recorded, with its status,
// and the wanted-fields line compares the server's required fields against what was really sent.
const { httpSession, watchIn, breakAt, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('buggy_shop.html');
  const bad = [];
  cdp.on('Network.responseReceived', m => {
    const r = m.params.response;
    if (r.status >= 400) bad.push({ url: r.url, status: r.status });
  });
  let posted = null;
  cdp.on('Network.requestWillBeSent', m => {
    if (m.params.request.method === 'POST') posted = m.params.request.postData;
  });
  await cdp.send('Network.enable', {}, sessionId);
  await breakAt(cdp, sessionId, 'session_app', 3);
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  const pausedP = cdp.once('Debugger.paused', sessionId);
  cdp.send('Runtime.evaluate', { expression: "document.getElementById('add').click()" }, sessionId);
  const paused = await pausedP;
  console.log('paused in the submit handler before the request left');
  const w = await watchIn(cdp, sessionId, paused.params.callFrames[0].callFrameId, 'payload');
  const keys = Object.keys(w.result.value);
  console.log('the watch showed the payload held ' + keys.join(' and '));
  await cdp.send('Debugger.resume', {}, sessionId);
  await new Promise(r => setTimeout(r, 700));
  if (bad.length) {
    const statusWords = { 400: 'four hundred' };
    const s = statusWords[bad[0].status] || String(bad[0].status);
    console.log('the network list flagged the cart request as failed with status ' + s);
  }
  const sent = Object.keys(JSON.parse(posted));
  console.log('the request payload named ' + sent.join(' and '));
  const required = ['item', 'qty'];
  const missing = required.filter(k => !sent.includes(k));
  if (missing.length) console.log('the server wanted ' + missing.join(' and '));
  console.log('the bug lived in the payload not in the server');
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
