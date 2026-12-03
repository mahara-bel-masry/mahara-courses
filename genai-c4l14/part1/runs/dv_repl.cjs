// dv_repl.cjs - run expressions against live server memory from the pause.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8127);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const line = lineOf(SRV, 'const t = total(cart.items)');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line });
  const paused = cdp.once('Debugger.paused');
  request(8127, '/total').catch(() => {});
  const ev = await paused;
  const frameId = ev.params.callFrames[0].callFrameId;
  const names = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: 'cart.items.map(i => i.name).join("+")' });
  if (names.result.value !== 'rice+tea+soap') throw new Error('wrong names');
  console.log('the console answered inside the paused frame');
  console.log('expressions ran against live server memory');
  console.log('no restart was needed to ask');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
