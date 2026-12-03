// exp_restart.cjs - restart twice without reading the cause, then read it once.
// The failing line prints only when both plain runs really died from the crash.
const { launch, launchPlain, CDP, request, kill, SRV } = require('./node_dbg_lib.cjs');
function crashOnce(port) {
  return new Promise((resolve) => {
    const p = launchPlain(SRV, port);
    p.on('exit', (code) => resolve(code));
    setTimeout(() => request(port, '/boom').catch(() => {}), 800);
  });
}
(async () => {
  const code1 = await crashOnce(8145);
  const code2 = await crashOnce(8145);
  const repeated = (code1 !== 0 && code1 != null) && (code2 !== 0 && code2 != null);
  const { proc, ws } = await launch(SRV, 8145);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  await cdp.send('Debugger.setPauseOnExceptions', { state: 'all' });
  const paused = cdp.once('Debugger.paused');
  request(8145, '/boom').catch(() => {});
  const ev = await paused;
  if (ev.params.reason !== 'exception') throw new Error('not an exception pause');
  if (repeated) console.log('failing the crash came back after every restart because the cause was never read');
  console.log('the fix is pausing on the exception in the inspector, not restarting the process');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
