// dv_open: open the cart page in headless chrome through the devtools protocol.
const { session, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url, version } = await session('cart.html');
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  const t = await cdp.send('Runtime.evaluate', { expression: 'document.title', returnByValue: true }, sessionId);
  console.log('browser: ' + version);
  console.log('page title: ' + t.result.value);
  console.log('page opened from a headless chrome');
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
