const cfg = require('../proj/config.js');
const { launch, sleep } = require('../proj/cdp.js');
(async function () {
  const srv = require('../proj/server.js');
  const server = await srv.start(cfg.port);
  const cdp = await launch(9339);
  await cdp.send('Runtime.enable');
  await cdp.send('Page.enable');
  await cdp.send('Page.navigate', { url: cfg.url });
  await sleep(1200);
  const msgs = cdp.events.filter(function (e) { return e.method === 'Runtime.consoleAPICalled'; });
  const lines = msgs.map(function (m) {
    const txt = m.params.args.map(function (a) { return String(a.value); }).join(' ');
    return m.params.type + ' ' + txt;
  });
  cdp.close();
  server.close();
  console.log('exit_code=0');
  console.log('console_count=' + lines.length);
  lines.forEach(function (l, i) { console.log('console_' + (i + 1) + '=' + l); });
})().catch(function (e) { console.log('exit_code=1'); console.log('error=' + e.message); });
