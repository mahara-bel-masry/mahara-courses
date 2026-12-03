// dv_watch: watch expressions and the scope panel, both read on the paused frame.
const { session, breakAt, watchIn, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('cart.html');
  await breakAt(cdp, sessionId, 'cart_page\\.js$', 24);
  const pausedP = cdp.once('Debugger.paused', sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  const paused = await pausedP;
  const frame = paused.params.callFrames[0];
  const exprs = ['sum', 'items.length', 'items[0].name', 'money(sum)', 'empty.hidden'];
  for (const e of exprs) {
    const r = await watchIn(cdp, sessionId, frame.callFrameId, e);
    console.log('watch ' + e + ': ' + r.result.value);
  }
  for (const want of ['local', 'closure']) {
    const sc = frame.scopeChain.find(s => s.type === want);
    if (!sc) continue;
    const props = await cdp.send('Runtime.getProperties', { objectId: sc.object.objectId }, sessionId);
    const names = props.result.filter(p => p.enumerable).map(p => p.name).sort();
    console.log(want + ' scope: ' + names.join(', '));
  }
  await cdp.send('Debugger.resume', {}, sessionId);
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
