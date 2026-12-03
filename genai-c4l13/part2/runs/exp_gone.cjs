// exp_gone: the measured mistake: blaming the code while the network list had the answer.
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('broken.html');
  const fails = [];
  cdp.on('Network.responseReceived', m => {
    if (m.params.response.status >= 400) fails.push(m.params.response.url.split('/').pop());
  });
  await cdp.send('Network.enable', {}, sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  await new Promise(r => setTimeout(r, 500));
  if (fails.length) console.log('failing the button stayed dead because its script returned not found');
  console.log('the fix is reading the network list before blaming the code');
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
