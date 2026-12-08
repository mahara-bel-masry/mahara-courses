// التجربة التانية: breakpoint على سطر الجمع، وقراية frame والمتغير وقت الوقوف.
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
  const bp = await s.send('Debugger.setBreakpointByUrl', { lineNumber: 5, urlRegex: 'handler\\.js$' });
  const pausedP = s.once('Debugger.paused');
  const reqP = get('/sum');
  const paused = await pausedP;
  const frames = paused.callFrames;
  const top = frames[0];
  const sum = await s.send('Debugger.evaluateOnCallFrame', { callFrameId: top.callFrameId, expression: 'sum', returnByValue: true });
  const name = await s.send('Debugger.evaluateOnCallFrame', { callFrameId: top.callFrameId, expression: 'item.name', returnByValue: true });
  await s.send('Debugger.removeBreakpoint', { breakpointId: bp.result.breakpointId });
  await s.send('Debugger.resume');
  const resp = await reqP;
  console.log('exit_code=0');
  console.log('paused_reason=' + paused.reason);
  console.log('breakpoint_locations=' + bp.result.locations.length);
  console.log('hit_breakpoints=' + paused.hitBreakpoints.length);
  console.log('paused_line=' + (top.location.lineNumber + 1));
  console.log('call_frames=' + frames.length);
  console.log('top_function=' + top.functionName);
  console.log('sum_at_pause=' + sum.result.result.value);
  console.log('item_name=' + name.result.result.value);
  console.log('status=' + resp.status);
  console.log('body_total_is_null=' + (resp.body.indexOf('"total":null') >= 0 ? 'yes' : 'no'));
  s.close();
})().catch(function (e) { console.log('exit_code=1'); console.log('error=' + e.message); process.exit(0); });
