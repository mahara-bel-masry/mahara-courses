// exp_resume: a saved frame handle dies when the page resumes.
const { session, breakAt, watchIn, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('cart.html');
  await breakAt(cdp, sessionId, 'cart_page\\.js$', 24);
  const pausedP = cdp.once('Debugger.paused', sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  const paused = await pausedP;
  const frameId = paused.params.callFrames[0].callFrameId;
  await cdp.send('Debugger.resume', {}, sessionId);
  let stale = false;
  try { await watchIn(cdp, sessionId, frameId, 'sum'); } catch (e) { stale = true; }
  if (!stale) { console.error('expected a stale frame error'); process.exit(1); }
  console.log('failing the saved frame died with the resume so the old watch handle went stale');
  console.log('the fix is to evaluate while paused or after the next pause');
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
