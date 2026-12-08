const { spawn } = require('child_process');
function sleep(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
async function launch(port) {
  const cfg = require('./config.js');
  const chrome = spawn('google-chrome', cfg.chromeArgs.concat(['--remote-debugging-port=' + port, '--user-data-dir=/tmp/cdp-951-' + port, 'about:blank']), { stdio: 'ignore' });
  let ver = null;
  for (let i = 0; i < 80 && !ver; i++) {
    try { ver = await (await fetch('http://127.0.0.1:' + port + '/json/version')).json(); } catch (e) { await sleep(250); }
  }
  if (!ver) { chrome.kill(); throw new Error('chrome did not start'); }
  const tgt = await (await fetch('http://127.0.0.1:' + port + '/json/new?about:blank', { method: 'PUT' })).json();
  const ws = new WebSocket(tgt.webSocketDebuggerUrl);
  let id = 0; const waiters = new Map(); const events = [];
  ws.addEventListener('message', function (ev) {
    const m = JSON.parse(ev.data);
    if (m.id && waiters.has(m.id)) { waiters.get(m.id)(m); waiters.delete(m.id); } else if (m.method) { events.push(m); }
  });
  await new Promise(function (r) { ws.addEventListener('open', r); });
  const send = function (method, params) {
    return new Promise(function (res) { const myId = ++id; waiters.set(myId, res); ws.send(JSON.stringify({ id: myId, method: method, params: params || {} })); });
  };
  return { browser: ver.Browser, send: send, events: events, close: function () { try { ws.close(); } catch (e) {} chrome.kill(); } };
}
module.exports = { launch: launch, sleep: sleep };
