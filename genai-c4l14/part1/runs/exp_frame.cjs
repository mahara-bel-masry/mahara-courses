// exp_frame.cjs - the measured mistake: asking a watch on a frame that already resumed.
// The failing line prints only when the late question really comes back dead.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8141);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const line = lineOf(SRV, 'const t = total(cart.items)');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line });
  const paused = cdp.once('Debugger.paused');
  request(8141, '/total').catch(() => {});
  const ev = await paused;
  const frameId = ev.params.callFrames[0].callFrameId;
  await cdp.send('Debugger.resume');
  await new Promise(r => setTimeout(r, 300));
  let deadAnswer = false;
  try {
    await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: 'cart.items.length' });
  } catch (e) {
    deadAnswer = true;
  }
  if (deadAnswer) console.log('failing the watch asked on a frame that was already gone');
  console.log('the fix is asking while the pause is still alive');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
