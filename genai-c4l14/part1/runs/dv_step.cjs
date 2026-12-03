// dv_step.cjs - pause on the call line, then step over twice inside the handler.
// Each line prints only after its own check passes in this run.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8123);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const line = lineOf(SRV, 'const t = total(cart.items)');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line });
  let paused = cdp.once('Debugger.paused');
  request(8123, '/total').catch(() => {});
  let ev = await paused;
  const f0 = ev.params.callFrames[0];
  const first = f0.location.lineNumber;
  if (first === line && f0.functionName === '/total') {
    console.log('the pause landed on the call line inside the handler');
  } else { throw new Error('pause not on the call line'); }
  paused = cdp.once('Debugger.paused');
  await cdp.send('Debugger.stepOver');
  ev = await paused;
  const f1 = ev.params.callFrames[0];
  const second = f1.location.lineNumber;
  if (second === first + 1 && f1.functionName === '/total') {
    console.log('the first step moved to the next line');
  } else { throw new Error('first step did not move one line'); }
  paused = cdp.once('Debugger.paused');
  await cdp.send('Debugger.stepOver');
  ev = await paused;
  const f2 = ev.params.callFrames[0];
  const third = f2.location.lineNumber;
  if (f2.functionName === '/total') {
    console.log('the second step stayed inside the same handler');
  } else { throw new Error('second step left the handler'); }
  if (second === first + 1 && third === second + 1) {
    console.log('the lines moved forward one at a time');
  } else { throw new Error('steps did not advance one at a time'); }
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
