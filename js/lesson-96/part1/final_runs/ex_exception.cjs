// التجربة الرابعة: الوقوف على exception غير الملتقط وقراية نوعه وسلسلة frames.
const path = require('path');
const http = require('http');
const cdp = require(path.join(__dirname, '..', 'proj', 'cdp.js'));
const cfg = require(path.join(__dirname, '..', 'proj', 'config.js'));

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
  await s.send('Debugger.setPauseOnExceptions', { state: 'all' });
  const pausedP = s.once('Debugger.paused');
  const reqP = get('/ratio');
  const paused = await pausedP;
  if (!paused) { console.log('exit_code=1'); console.log('error=no pause'); s.close(); return; }
  const det = paused.data || {};
  const frames = paused.callFrames || [];
  const top = frames[0] || { functionName: 'none' };
  await s.send('Debugger.setPauseOnExceptions', { state: 'none' });
  await s.send('Debugger.resume');
  const resp = await reqP;
  console.log('exit_code=0');
  console.log('paused_reason=' + paused.reason);
  console.log('exception_class=' + (det.className || 'none'));
  console.log('exception_text=' + String(det.description || '').split('\n')[0]);
  console.log('frames=' + frames.length);
  console.log('top_function=' + top.functionName);
  console.log('status=' + resp.status);
  console.log('body_error=' + (resp.body.indexOf('divisor is zero') >= 0 ? 'yes' : 'no'));
  s.close();
})().catch(function (e) { console.log('exit_code=1'); console.log('error=' + e.message); process.exit(0); });
