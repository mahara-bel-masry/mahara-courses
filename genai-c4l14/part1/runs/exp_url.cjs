// exp_url.cjs - the measured mistake: a breakpoint whose url matches nothing loaded.
// The failing line prints only when the wrong-url breakpoint stays silent on a real request
// and the exact file url then pauses on the same route.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8142);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const line = lineOf(SRV, 'const t = total(cart.items)');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'server.js', lineNumber: line });
  const first = cdp.once('Debugger.paused', 1200).then(() => true, () => false);
  const body = await request(8142, '/total');
  const silent = !(await first) && body.startsWith('total:');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line });
  const second = cdp.once('Debugger.paused');
  request(8142, '/total').catch(() => {});
  await second;
  if (silent) console.log('failing the breakpoint stayed silent because the url matched nothing loaded');
  console.log('the fix is arming the exact file url the inspector knows');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
