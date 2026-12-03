// dv_fail: the failing request: a script that never arrives, caught from the network side.
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('broken.html');
  const fails = [];
  cdp.on('Network.responseReceived', m => {
    if (m.params.response.status >= 400) fails.push(m.params.response.url.split('/').pop() + ' ' + m.params.response.status);
  });
  await cdp.send('Network.enable', {}, sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  await new Promise(r => setTimeout(r, 500));
  for (const f of fails) console.log('failed request: ' + f);
  console.log('the button stayed dead because its file never arrived');
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
