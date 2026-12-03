// dv_exc: console lines and the uncaught exception, read live from the protocol.
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('buggy2.html');
  const logs = [];
  cdp.on('Runtime.consoleAPICalled', m => {
    logs.push(m.params.args.map(a => a.value).join(' '));
  });
  let exc = null;
  cdp.on('Runtime.exceptionThrown', m => { exc = m.params.exceptionDetails; });
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  await new Promise(r => setTimeout(r, 500));
  console.log('console said: ' + logs[0]);
  console.log('the exception said: ' + exc.exception.description.split('\n')[0].replace('Uncaught TypeError: ', ''));
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
