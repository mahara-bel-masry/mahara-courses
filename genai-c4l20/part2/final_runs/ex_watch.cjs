// التجربة التالتة: متابعة متغير على ثلاث وقفات، وقراية قيمة الحقل الناقص.
const path = require('path');
const http = require('http');
const cdp = require(path.join(__dirname, '..', 'proj', 'cdp.js'));
const cfg = require(path.join(__dirname, '..', 'proj', 'config.js'));
const data = require(path.join(__dirname, '..', 'proj', 'data.json'));

function get(route) {
  return new Promise(function (res) {
    http.get({ host: cfg.host, port: cfg.port, path: route }, function (r) {
      let b = '';
      r.on('data', function (d) { b += d; });
      r.on('end', function () { res({ status: r.statusCode, body: b }); });
    });
  });
}

(async function () {
  const s = await cdp.launch();
  await s.send('Debugger.enable');
  const bp = await s.send('Debugger.setBreakpointByUrl', { lineNumber: 5, urlRegex: 'handler\\.js$' });
  const reqP = get('/sum');
  const reads = [];
  let fieldValue = 'none';
  let frameId = null;
  for (let i = 0; i < 3; i++) {
    const paused = await s.once('Debugger.paused');
    frameId = paused.callFrames[0].callFrameId;
    const v = await s.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: 'sum', returnByValue: true });
    reads.push(String(v.result.result.value));
    if (i === 2) {
      const f = await s.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: 'typeof item.value', returnByValue: true });
      fieldValue = String(f.result.result.value);
    }
    await s.send('Debugger.resume');
  }
  await s.send('Debugger.removeBreakpoint', { breakpointId: bp.result.breakpointId });
  await s.send('Debugger.resume');
  const resp = await reqP;
  const missing = data.items.filter(function (it) { return typeof it.value !== 'number'; }).length;
  console.log('exit_code=0');
  console.log('watch_reads=' + reads.length);
  console.log('watch_first=' + reads[0]);
  console.log('watch_second=' + reads[1]);
  console.log('watch_third=' + reads[2]);
  console.log('third_field_type=' + fieldValue);
  console.log('items_missing_value=' + missing);
  console.log('status=' + resp.status);
  console.log('body_total_is_null=' + (resp.body.indexOf('"total":null') >= 0 ? 'yes' : 'no'));
  s.close();
})().catch(function (e) { console.log('exit_code=1'); console.log('error=' + e.message); process.exit(0); });
