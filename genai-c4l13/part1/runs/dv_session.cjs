// dv_session: a real debugging session on the buggy page. The total on screen
// feels small; the breakpoint and two watches locate the exact line at fault.
const { session, breakAt, watchIn, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('buggy.html');
  await breakAt(cdp, sessionId, 'buggy_page\\.js$', 24);
  const pausedP = cdp.once('Debugger.paused', sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  const paused = await pausedP;
  const frame = paused.params.callFrames[0];
  const shown = await watchIn(cdp, sessionId, frame.callFrameId, 'sum');
  console.log('watch sum: ' + shown.result.value);
  const honest = await watchIn(cdp, sessionId, frame.callFrameId, 'items.reduce(function (s, it) { return s + it.price * it.qty; }, 0)');
  console.log('the data says: ' + honest.result.value);
  const factor = await watchIn(cdp, sessionId, frame.callFrameId, 'items.map(function (it) { return it.price * it.qty - it.price * (it.qty - 1); })');
  console.log('every line lost: ' + factor.result.value);
  console.log('the bug lives in the sum line');
  await cdp.send('Debugger.resume', {}, sessionId);
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
