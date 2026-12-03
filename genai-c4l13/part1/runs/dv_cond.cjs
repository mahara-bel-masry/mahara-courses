// dv_cond: a conditional breakpoint inside the render loop pauses only when the
// price passes the bar, so tea is skipped and rice and soap are seen.
const { session, watchIn, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('cart.html');
  await cdp.send('Debugger.enable', {}, sessionId);
  await cdp.send('Debugger.setBreakpointByUrl', { lineNumber: 20, urlRegex: 'cart_page\\.js$', condition: 'it.price > 12' }, sessionId);
  const seen = [];
  await cdp.send('Page.navigate', { url }, sessionId);
  for (let i = 0; i < 3; i++) {
    try {
      const p = await cdp.once('Debugger.paused', sessionId, 4000);
      const r = await watchIn(cdp, sessionId, p.params.callFrames[0].callFrameId, 'it.name');
      seen.push(r.result.value);
      await cdp.send('Debugger.resume', {}, sessionId);
    } catch (e) { break; }
  }
  for (const n of seen) console.log('paused for ' + n);
  console.log(seen.join(' ') === 'rice soap' ? 'tea skipped by the condition' : 'condition misbehaved: ' + seen.join(','));
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
