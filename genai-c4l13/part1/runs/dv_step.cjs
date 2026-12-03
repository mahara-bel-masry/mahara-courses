// dv_step: stepping over from the sum line walks the render line by line.
const { session, breakAt, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('cart.html');
  await breakAt(cdp, sessionId, 'cart_page\\.js$', 24);
  const pausedP = cdp.once('Debugger.paused', sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  await pausedP;
  const p2 = cdp.once('Debugger.paused', sessionId);
  await cdp.send('Debugger.stepOver', {}, sessionId);
  const s1 = await p2;
  console.log('step one moved to line ' + (s1.params.callFrames[0].location.lineNumber + 1));
  const p3 = cdp.once('Debugger.paused', sessionId);
  await cdp.send('Debugger.stepOver', {}, sessionId);
  const s2 = await p3;
  console.log('step two moved to line ' + (s2.params.callFrames[0].location.lineNumber + 1));
  await cdp.send('Debugger.resume', {}, sessionId);
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
