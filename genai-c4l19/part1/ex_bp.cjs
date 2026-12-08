const cfg = require('../proj/config.js');
const exp = require('../proj/expected.json');
const { launch, sleep } = require('../proj/cdp.js');
(async function () {
  const srv = require('../proj/server.js');
  const server = await srv.start(cfg.port);
  const cdp = await launch(9336);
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
  let fn = 'none', line = 0, argN = 'none', nextV = 'none';
  if (paused.length) {
    const frame = paused[0].params.callFrames[0];
    fn = frame.functionName || 'anonymous';
    line = frame.location.lineNumber + 1;
    const a = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frame.callFrameId, expression: 'n', returnByValue: true });
    argN = String(a.result.result.value);
    const b = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frame.callFrameId, expression: cfg.watchExpr, returnByValue: true });
    nextV = String(b.result.result.value);
    await cdp.send('Debugger.resume');
  }
  await sleep(500);
  const dom = await cdp.send('Runtime.evaluate', { expression: "document.getElementById('count').textContent", returnByValue: true });
  cdp.close();
  server.close();
  console.log('exit_code=0');
  console.log('paused=' + paused.length);
  console.log('frame_fn=' + fn);
  console.log('pause_line=' + line);
  console.log('arg_n=' + argN);
  console.log('next_value=' + nextV);
  console.log('expected_next=' + exp.next);
  console.log('dom_count=' + dom.result.result.value);
  console.log('browser=' + cdp.browser);
})().catch(function (e) { console.log('exit_code=1'); console.log('error=' + e.message); });
