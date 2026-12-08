// الاتصال بinspector Node على العنوان المحلي بس، بـWebSocket المدمج في Node.
const { spawn } = require('child_process');
const path = require('path');

function sleep(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }

async function launch() {
  const cfg = require('./config.js');
  const child = spawn(process.execPath, ['--inspect=' + cfg.inspectPort, path.join(__dirname, cfg.entry)], { stdio: ['ignore', 'pipe', 'pipe'] });
  let url = null;
  let out = '';
  child.stdout.on('data', function (d) { out += String(d); });
  await new Promise(function (res, rej) {
    const timer = setTimeout(function () { rej(new Error('no inspector url')); }, 20000);
    child.stderr.on('data', function (d) {
      const m = String(d).match(/ws:\/\/[^\s]+/);
      if (m && !url) { url = m[0]; clearTimeout(timer); res(); }
    });
  });
  for (let i = 0; i < 100 && out.indexOf('listening') < 0; i++) await sleep(50);
  const ws = new WebSocket(url);
  let id = 0;
  const waiters = new Map();
  const queue = [];
  const eventWaiters = [];
  ws.addEventListener('message', function (ev) {
    const m = JSON.parse(ev.data);
    if (m.id && waiters.has(m.id)) { waiters.get(m.id)(m); waiters.delete(m.id); return; }
    if (!m.method) return;
    const hit = eventWaiters.findIndex(function (w) { return w.method === m.method; });
    if (hit >= 0) { const w = eventWaiters.splice(hit, 1)[0]; w.res(m.params); return; }
    queue.push(m);
  });
  await new Promise(function (r) { ws.addEventListener('open', r); });
  const send = function (method, params) {
    return new Promise(function (res) {
      const myId = ++id;
      waiters.set(myId, res);
      ws.send(JSON.stringify({ id: myId, method: method, params: params || {} }));
    });
  };
  const once = function (method) {
    const found = queue.findIndex(function (e) { return e.method === method; });
    if (found >= 0) return Promise.resolve(queue.splice(found, 1)[0].params);
    return new Promise(function (res) { eventWaiters.push({ method: method, res: res }); });
  };
  const drain = function (method) {
    const out = [];
    for (let i = queue.length - 1; i >= 0; i--) { if (queue[i].method === method) { out.push(queue[i].params); queue.splice(i, 1); } }
    return out.reverse();
  };
  return {
    url: url,
    send: send,
    once: once,
    drain: drain,
    listening: out,
    close: function () { try { ws.close(); } catch (e) {} child.kill('SIGKILL'); }
  };
}

module.exports = { launch: launch, sleep: sleep };
