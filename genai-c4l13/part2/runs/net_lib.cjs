// cdp_lib.cjs - shared helpers to drive headless Chrome over the DevTools
// protocol with Node's built-in WebSocket. No external packages.
const { spawn } = require('child_process');
const http = require('http');
const fs = require('fs');
const SITE = __dirname + '/proj_net/site';
function launch() {
  return new Promise((resolve, reject) => {
    const dir = fs.mkdtempSync('/tmp/cdp-prof-');
    const p = spawn('google-chrome', ['--headless=new', '--remote-debugging-port=0', '--no-first-run', '--no-default-browser-check', '--user-data-dir=' + dir, 'about:blank'], { stdio: ['ignore', 'pipe', 'pipe'] });
    let buf = '';
    p.stderr.on('data', d => {
      buf += d;
      const m = buf.match(/DevTools listening on (ws:\/\/\S+)/);
      if (m) resolve({ proc: p, ws: m[1], dir });
    });
    p.on('error', reject);
    setTimeout(() => reject(new Error('no devtools line')), 15000);
  });
}
function getJson(url) {
  return new Promise((res, rej) => http.get(url, r => { let b = ''; r.on('data', c => b += c); r.on('end', () => res(JSON.parse(b))); }).on('error', rej));
}
class CDP {
  constructor(ws) { this.ws = ws; this.id = 0; this.pending = new Map(); this.waiters = []; this.listeners = []; }
  static async connect(url) {
    const ws = new WebSocket(url);
    await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
    const c = new CDP(ws);
    ws.onmessage = ev => c.route(JSON.parse(ev.data));
    return c;
  }
  route(m) {
    if (m.id !== undefined && this.pending.has(m.id)) { this.pending.get(m.id)(m); this.pending.delete(m.id); return; }
    for (const l of this.listeners) if (l.method === m.method) l.fn(m);
    for (const w of this.waiters.slice()) {
      if (w.method === m.method && (w.sessionId === undefined || w.sessionId === m.sessionId)) {
        this.waiters.splice(this.waiters.indexOf(w), 1); w.resolve(m); return;
      }
    }
  }
  on(method, fn) { this.listeners.push({ method, fn }); }
  send(method, params, sessionId) {
    const id = ++this.id;
    const msg = { id, method, params: params || {} };
    if (sessionId) msg.sessionId = sessionId;
    return new Promise((resolve, reject) => {
      this.pending.set(id, m => m.error ? reject(new Error(method + ': ' + (m.error.message || JSON.stringify(m.error)))) : resolve(m.result));
      this.ws.send(JSON.stringify(msg));
    });
  }
  once(method, sessionId, ms) {
    return new Promise((resolve, reject) => {
      const w = { method, sessionId, resolve };
      this.waiters.push(w);
      setTimeout(() => { const i = this.waiters.indexOf(w); if (i >= 0) { this.waiters.splice(i, 1); reject(new Error('timeout ' + method)); } }, ms || 15000);
    });
  }
}
async function session(page) {
  const { proc, ws } = await launch();
  const port = ws.match(/:(\d+)\//)[1];
  const version = (await getJson('http://127.0.0.1:' + port + '/json/version')).Browser;
  const cdp = await CDP.connect(ws);
  const { targetId } = await cdp.send('Target.createTarget', { url: 'about:blank' });
  const { sessionId } = await cdp.send('Target.attachToTarget', { targetId, flatten: true });
  await cdp.send('Page.enable', {}, sessionId);
  await cdp.send('Runtime.enable', {}, sessionId);
  const url = 'file://' + SITE + '/' + page;
  return { proc, cdp, sessionId, url, version };
}
async function evaluate(cdp, sid, expr) {
  const r = await cdp.send('Runtime.evaluate', { expression: expr, returnByValue: true }, sid);
  return r;
}
async function watch(cdp, frameId, expr) {
  const r = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: expr, returnByValue: true }, sid0);
  return r;
}
let sid0 = null;
async function watchIn(cdp, sid, frameId, expr) {
  return cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: expr, returnByValue: true }, sid);
}
async function breakAt(cdp, sid, fileRe, line0) {
  await cdp.send('Debugger.enable', {}, sid);
  await cdp.send('Debugger.setBreakpointByUrl', { lineNumber: line0, urlRegex: fileRe }, sid);
}
function done(proc, code) {
  try { proc.kill('SIGKILL'); } catch (e) {}
  console.log('exit ' + code);
  process.exit(code);
}

// tiny fixture server: serves the site dir and answers POST /api/cart.
// Fixture plumbing only; the lesson content is the browser's network view.
function serve() {
  return new Promise((resolve) => {
    const mime = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css' };
    const srv = http.createServer((req, res) => {
      if (req.method === 'POST' && req.url === '/api/cart') {
        let body = '';
        req.on('data', c => body += c);
        req.on('end', () => {
          let ok = false;
          try { const j = JSON.parse(body); ok = j.item !== undefined && j.qty !== undefined; } catch (e) {}
          res.writeHead(ok ? 200 : 400, { 'Content-Type': 'application/json', 'X-Shop-Mode': 'training' });
          res.end(ok ? '{"ok":true}' : '{"ok":false,"reason":"bad fields"}');
        });
        return;
      }
      const name = req.url === '/' ? '/shop.html' : req.url.split('?')[0];
      if (name === '/favicon.ico') { res.writeHead(200, { 'Content-Type': 'image/x-icon' }); res.end(); return; }
      const fp = SITE + name;
      fs.readFile(fp, (err, data) => {
        if (err) { res.writeHead(404, { 'Content-Type': 'text/plain' }); res.end('not found'); return; }
        const ext = name.slice(name.lastIndexOf('.'));
        res.writeHead(200, { 'Content-Type': mime[ext] || 'text/plain', 'X-Shop-Mode': 'training', 'Cache-Control': 'max-age=3600', 'Last-Modified': 'Mon, 01 Jan 2024 00:00:00 GMT' });
        res.end(data);
      });
    });
    srv.listen(0, '127.0.0.1', () => resolve({ srv, port: srv.address().port }));
  });
}
async function httpSession(page) {
  const { srv, port } = await serve();
  const s = await session(page);
  s.url = 'http://127.0.0.1:' + port + '/' + page;
  s.srv = srv;
  return s;
}
function doneAll(proc, srv, code) {
  try { srv.close(); } catch (e) {}
  done(proc, code);
}
module.exports = { session, httpSession, evaluate, watchIn, breakAt, done, doneAll };
