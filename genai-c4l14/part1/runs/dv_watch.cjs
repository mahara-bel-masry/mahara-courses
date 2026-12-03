// dv_watch.cjs - evaluate two expressions on the paused frame.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8124);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const line = lineOf(SRV, 'const t = total(cart.items)');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line });
  const paused = cdp.once('Debugger.paused');
  request(8124, '/total').catch(() => {});
  const ev = await paused;
  const frameId = ev.params.callFrames[0].callFrameId;
  const size = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: 'cart.items.length' });
  if (size.result.value !== 3) throw new Error('wrong size');
  const name = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: 'cart.items[0].name' });
  if (name.result.value !== 'rice') throw new Error('wrong name');
  console.log('the watch answered the size of the cart while paused');
  console.log('the watch read the name of the first item');
  console.log('every answer came from the paused frame');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
