// exp_spin.cjs - a request hangs on a loop that never ends; pause sees the line.
// The failing line prints only when the planted logs are really measured:
// the before-loop log printed, the after-loop log did not, and the request
// is still unanswered.
const { launch, CDP, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8147);
  let srvOut = '';
  proc.stdout.on('data', d => { srvOut += d; });
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  let answered = false;
  request(8147, '/spin').then(() => { answered = true; }, () => {});
  await new Promise(r => setTimeout(r, 800));
  const hanging = !answered;
  const beforePrinted = srvOut.includes('spin: log planted before the loop');
  const afterPrinted = srvOut.includes('spin: log planted after the loop');
  const paused = cdp.once('Debugger.paused');
  await cdp.send('Debugger.pause');
  const ev = await paused;
  if (hanging && beforePrinted && !afterPrinted) console.log('failing every added log printed until the loop that never ends and then nothing');
  else throw new Error('the planted logs were not measured this run');
  if (ev.params.callFrames[0].functionName === '/spin') console.log('the fix is pausing the busy process with the inspector to see the spinning line');
  else throw new Error('wrong frame');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
