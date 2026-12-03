// exp_guess: the wrong reflex, reading the sum from outside the function.
const { session, evaluate, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('cart.html');
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  const r = await evaluate(cdp, sessionId, 'sum');
  const failed = !!(r.exceptionDetails);
  if (!failed) { console.error('expected a reference error'); process.exit(1); }
  console.log('failing the printed guess came from outside the function so it never saw the real sum');
  console.log('the fix is a breakpoint inside the function, not a log outside it');
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
