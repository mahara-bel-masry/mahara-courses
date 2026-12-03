// dv_cond.cjs - conditional breakpoint: small cart passes, big cart stops.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8125);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const line = lineOf(SRV, 'items.reduce');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line, condition: 'items.length > 2' });
  const small = await request(8125, '/small');
  if (!small.startsWith('total:')) throw new Error('small request failed');
  const paused = cdp.once('Debugger.paused');
  request(8125, '/total').catch(() => {});
  await paused;
  console.log('the small request crossed the line without stopping');
  console.log('the big request stopped on the condition');
  console.log('the condition filtered the pause not the code');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
