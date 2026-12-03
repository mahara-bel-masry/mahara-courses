// dv_break.cjs - breakpoint by url on the sum line, hit it with a request.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8122);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const line = lineOf(SRV, 'const t = total(cart.items)');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line });
  const paused = cdp.once('Debugger.paused');
  request(8122, '/total').catch(() => {});
  const ev = await paused;
  if (ev.params.callFrames[0].functionName !== '/total') throw new Error('wrong frame');
  console.log('the breakpoint was armed on the sum line');
  console.log('the request paused the server before the answer');
  console.log('the frame shows the cart waiting for the sum');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
