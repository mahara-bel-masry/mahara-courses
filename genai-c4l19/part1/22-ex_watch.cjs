const cfg = require('../proj/config.js');
const { launch, sleep } = require('../proj/cdp.js');
(async function () {
  const srv = require('../proj/server.js');
  const server = await srv.start(cfg.port);
  const cdp = await launch(9337);
  await cdp.send('Runtime.enable');
  await cdp.send('Debugger.enable');
  await cdp.send('Page.enable');
  await cdp.send('Debugger.setBreakpointByUrl', { lineNumber: cfg.breakLine, urlRegex: 'app\\.js' });
  await cdp.send('Page.navigate', { url: cfg.url });
  let paused = [];
  for (let i = 0; i < 50 && !paused.length; i++) {
    await sleep(100);
    paused = cdp.events.filter(function (e) { return e.method === 'Debugger.paused'; });
  }
  const out = [];
  if (paused.length) {
    const frame = paused[0].params.callFrames[0];
    const exprs = [cfg.watchExpr, 'n', 'typeof n', 'document.title'];
    for (const ex of exprs) {
      const r = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frame.callFrameId, expression: ex, returnByValue: true });
      out.push({ expr: ex, value: r.result.result.value, type: r.result.result.type });
    }
    await cdp.send('Debugger.resume');
  }
  cdp.close();
  server.close();
  console.log('exit_code=0');
  console.log('watch_count=' + out.length);
  out.forEach(function (o, i) {
    console.log('watch_' + (i + 1) + '_expr=' + o.expr);
    console.log('watch_' + (i + 1) + '_value=' + String(o.value));
    console.log('watch_' + (i + 1) + '_type=' + o.type);
  });
})().catch(function (e) { console.log('exit_code=1'); console.log('error=' + e.message); });
