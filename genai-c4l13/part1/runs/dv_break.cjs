// dv_break: a breakpoint on the sum line pauses the page mid-render.
const { session, breakAt, watchIn, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('cart.html');
  await breakAt(cdp, sessionId, 'cart_page\\.js$', 24);
  const pausedP = cdp.once('Debugger.paused', sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  const paused = await pausedP;
  const frame = paused.params.callFrames[0];
  console.log('paused in ' + (frame.functionName || 'the top level') + ' at the sum line');
  const sum = await watchIn(cdp, sessionId, frame.callFrameId, 'sum');
  console.log('watch sum: ' + sum.result.value);
  await cdp.send('Debugger.resume', {}, sessionId);
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
