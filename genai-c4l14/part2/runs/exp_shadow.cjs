// exp_shadow.cjs - the edited handler never runs because an older route matches first.
// The failing line prints only when the old handler really answered this run.
const { launch, CDP, lineOf, request, kill, SHADOW } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SHADOW, 8146);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const edited = lineOf(SHADOW, "res.end('new pay')");
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SHADOW, lineNumber: edited });
  const body = await request(8146, '/pay');
  if (body === 'legacy pay') console.log('failing the edited handler never ran because an older route matched first');
  const entry = lineOf(SHADOW, 'req.url.startsWith(path)');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SHADOW, lineNumber: entry });
  const paused = cdp.once('Debugger.paused');
  request(8146, '/pay').catch(() => {});
  const ev = await paused;
  if (ev.params.callFrames.length === 0) throw new Error('no frame at the matching entry');
  if (ev.params.callFrames[0].location.lineNumber !== entry) throw new Error('paused off the matching entry');
  console.log('the fix is a breakpoint where matching starts, not deeper in the wrong handler');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
