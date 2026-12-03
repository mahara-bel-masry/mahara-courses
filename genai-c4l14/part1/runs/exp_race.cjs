// exp_race.cjs - the measured mistake: sending the request before anyone listens for the pause.
// The failing line prints only when the pause event really fires with no listener armed,
// and the same request pauses again once the listener is armed first.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8143);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const line = lineOf(SRV, 'const t = total(cart.items)');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line });
  request(8143, '/total').catch(() => {});
  await new Promise(r => setTimeout(r, 500));
  const late = cdp.once('Debugger.paused', 1200).then(() => false, () => true);
  const dropped = await late;
  await cdp.send('Debugger.resume').catch(() => {});
  const armed = cdp.once('Debugger.paused');
  request(8143, '/total').catch(() => {});
  await armed;
  if (dropped) console.log('failing the pause event was dropped because nobody was listening when it fired');
  console.log('the fix is arming the listener before the request leaves');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
