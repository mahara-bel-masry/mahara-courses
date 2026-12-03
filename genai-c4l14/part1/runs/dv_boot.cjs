// dv_boot.cjs - start the server with the inspector and connect a debugger.
const { launch, CDP, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8121);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  await cdp.send('Runtime.enable');
  console.log('the server started with the inspector on a hidden port');
  console.log('the debugger attached without restarting anything');
  console.log('both domains answered enable');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
