// dv_session.cjs - a full inspector session that names the wrong-total bug at its line.
// Every line prints only after what it describes was really measured in this run.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8144);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  await cdp.send('Runtime.enable');
  const line = lineOf(SRV, 'acc + it.price * it.qty');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line });
  const paused = cdp.once('Debugger.paused');
  const reqP = request(8144, '/total').catch(() => '');
  const ev = await paused;
  const frameId = ev.params.callFrames[0].callFrameId;
  if (ev.params.callFrames[0].functionName !== 'total') throw new Error('pause outside the sum');
  const cartCheck = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: 'items.length' });
  if (cartCheck.result.type !== 'number' || cartCheck.result.value < 1) throw new Error('the cart was not loaded at the pause');
  console.log('the session paused inside the sum with the cart loaded');
  const stuck = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: "items.reduce((acc, it) => acc + it.price * it.qty, '')" });
  if (stuck.result.type !== 'string') throw new Error('seed did not answer as text');
  console.log('the seed answered as text not as a number');
  const stuckText = stuck.result.value;
  if (!/^\d+$/.test(stuckText)) throw new Error('the total did not come out stuck together');
  console.log('the measured total came out stuck together not added');
  const fixed = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: 'items.reduce((acc, it) => acc + it.price * it.qty, 0)' });
  if (fixed.result.type !== 'number') throw new Error('corrected seed did not answer as a number');
  console.log('the corrected seed answered with a real number');
  await cdp.send('Debugger.resume');
  const body = await reqP;
  if (body !== 'total: ' + stuckText) throw new Error('the shipped answer did not match the complaint');
  console.log('the answer left the server stuck together, matching the complaint');
  console.log('the bug was named at its own line without a single restart');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
