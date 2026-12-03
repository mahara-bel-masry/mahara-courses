// dv_net: the network panel, read through the protocol: every request the page made.
const { session, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('cart.html');
  const rows = [];
  cdp.on('Network.responseReceived', m => {
    const r = m.params.response;
    rows.push({ name: r.url.split('/').pop(), type: m.params.type, status: r.status });
  });
  await cdp.send('Network.enable', {}, sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  await new Promise(r => setTimeout(r, 500));
  rows.sort((a, b) => a.name < b.name ? -1 : 1);
  for (const r of rows) console.log(r.name + ' ' + r.type.toLowerCase() + ' ' + r.status);
  console.log(rows.every(r => r.status === 200) ? 'no request failed' : 'a request failed');
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
