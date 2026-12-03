// dv_exc.cjs - pause on exceptions: the throw is caught before the process dies.
// Each line prints only after its own check passes in this run.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8126);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  await cdp.send('Debugger.setPauseOnExceptions', { state: 'all' });
  const paused = cdp.once('Debugger.paused');
  request(8126, '/boom').catch(() => {});
  const ev = await paused;
  if (ev.params.reason === 'exception') {
    console.log('the throw paused the process before it died');
  } else { throw new Error('not an exception pause'); }
  const frame = ev.params.callFrames[0];
  const throwLine = lineOf(SRV, "throw new Error('boom route failed')");
  if (frame.location.lineNumber === throwLine) {
    console.log('the inspector showed the error at its birth line');
  } else { throw new Error('paused away from the throw line'); }
  const ask = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frame.callFrameId, expression: 'req.url' });
  if (ask.result.type === 'string' && ask.result.value === '/boom') {
    console.log('the stack was still alive for questions');
  } else { throw new Error('the paused frame did not answer'); }
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
