const cfg = require('../proj/config.js');
const { launch, sleep } = require('../proj/cdp.js');

let seen = 0;
async function runLoop(cdp, calls) {
  let done = false;
  const p = cdp.send('Runtime.evaluate', {
    expression: 'for (let i = 0; i < ' + calls + '; i += 1) { window.bump(i); }',
    awaitPromise: true
  });
  p.then(function () { done = true; });
  let pauses = 0;
  let firstN = 'none';
  let firstLine = 0;
  let firstFn = 'none';
  for (let guard = 0; guard < 400 && !done; guard += 1) {
    const evs = cdp.events.filter(function (e) { return e.method === 'Debugger.paused'; });
    while (seen < evs.length) {
      const ev = evs[seen];
      seen += 1;
      pauses += 1;
      if (pauses === 1) {
        const frame = ev.params.callFrames[0];
        firstFn = frame.functionName || 'anonymous';
        firstLine = frame.location.lineNumber + 1;
        const a = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frame.callFrameId, expression: 'n', returnByValue: true });
        firstN = String(a.result.result.value);
      }
      await cdp.send('Debugger.resume');
    }
    await sleep(25);
  }
  await p;
  return { pauses: pauses, n: firstN, line: firstLine, fn: firstFn };
}

(async function () {
  const srv = require('../proj/server.js');
  const server = await srv.start(cfg.port);
  const cdp = await launch(9337);
  await cdp.send('Runtime.enable');
  await cdp.send('Debugger.enable');
  await cdp.send('Page.enable');
  await cdp.send('Page.navigate', { url: cfg.url });
  await sleep(800);

  const cond = await cdp.send('Debugger.setBreakpointByUrl', { lineNumber: cfg.breakLine, urlRegex: 'app\\.js', condition: 'n === 15' });
  const a = await runLoop(cdp, 20);
  await cdp.send('Debugger.removeBreakpoint', { breakpointId: cond.result.breakpointId });

  const plain = await cdp.send('Debugger.setBreakpointByUrl', { lineNumber: cfg.breakLine, urlRegex: 'app\\.js' });
  const b = await runLoop(cdp, 20);
  await cdp.send('Debugger.removeBreakpoint', { breakpointId: plain.result.breakpointId });

  const dom = await cdp.send('Runtime.evaluate', { expression: "document.getElementById('count').textContent", returnByValue: true });
  cdp.close();
  server.close();
  console.log('exit_code=0');
  console.log('calls=20');
  console.log('cond_pauses=' + a.pauses);
  console.log('cond_n=' + a.n);
  console.log('cond_line=' + a.line);
  console.log('cond_fn=' + a.fn);
  console.log('plain_pauses=' + b.pauses);
  console.log('dom_count=' + dom.result.result.value);
  console.log('browser=' + cdp.browser);
})().catch(function (e) { console.log('exit_code=1'); console.log('error=' + e.message); });
