// exp_line: a breakpoint on a line that never runs stays silent forever.
const { session, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('cart.html');
  await cdp.send('Debugger.enable', {}, sessionId);
  await cdp.send('Debugger.setBreakpointByUrl', { lineNumber: 30, urlRegex: 'cart_page\\.js$' }, sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  let paused = false;
  try { await cdp.once('Debugger.paused', sessionId, 3000); paused = true; } catch (e) {}
  if (paused) { console.error('unexpected pause'); process.exit(1); }
  console.log('failing the breakpoint sat on a line that never ran so the debugger stayed silent');
  console.log('the fix is a line on the path that actually runs');
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
