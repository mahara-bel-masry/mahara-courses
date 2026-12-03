// node_dbg_lib.cjs - shared helpers to drive the Node inspector over the
// DevTools protocol with Node's built-in WebSocket. No external packages.
const { spawn } = require('child_process');
const http = require('http');
const fs = require('fs');
const SRV = __dirname + '/proj_srv/server.js';
const SHADOW = __dirname + '/proj_srv/shadow.js';
function launch(file, port) {
  return new Promise((resolve, reject) => {
    const env = Object.assign({}, process.env, { SRV_PORT: String(port) });
    const p = spawn(process.execPath, ['--inspect=0', file], { env, stdio: ['ignore', 'pipe', 'pipe'] });
    let buf = '';
    p.stderr.on('data', d => {
      buf += d;
      const m = buf.match(/Debugger listening on (ws:\/\/\S+)/);
      if (m) resolve({ proc: p, ws: m[1] });
    });
    p.on('error', reject);
    setTimeout(() => reject(new Error('no inspector line')), 15000);
  });
}
function launchPlain(file, port) {
  const env = Object.assign({}, process.env, { SRV_PORT: String(port) });
  return spawn(process.execPath, [file], { env, stdio: ['ignore', 'pipe', 'pipe'] });
}
class CDP {
  constructor(ws) { this.ws = ws; this.id = 0; this.pending = new Map(); this.waiters = []; }
  static async connect(url) {
    const ws = new WebSocket(url);
    await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
    const c = new CDP(ws);
    ws.onmessage = ev => c.route(JSON.parse(ev.data));
    return c;
  }
  route(m) {
    if (m.id !== undefined && this.pending.has(m.id)) { this.pending.get(m.id)(m); this.pending.delete(m.id); return; }
    for (const w of this.waiters.slice()) {
      if (w.method === m.method) { this.waiters.splice(this.waiters.indexOf(w), 1); w.resolve(m); return; }
    }
  }
  send(method, params) {
    const id = ++this.id;
    return new Promise((resolve, reject) => {
      this.pending.set(id, m => m.error ? reject(new Error(method + ': ' + (m.error.message || JSON.stringify(m.error)))) : resolve(m.result));
      this.ws.send(JSON.stringify({ id, method, params: params || {} }));
    });
  }
  once(method, ms) {
    return new Promise((resolve, reject) => {
      const w = { method, resolve };
      this.waiters.push(w);
      setTimeout(() => { const i = this.waiters.indexOf(w); if (i >= 0) { this.waiters.splice(i, 1); reject(new Error('timeout ' + method)); } }, ms || 15000);
    });
  }
}
function lineOf(file, needle) {
  const lines = fs.readFileSync(file, 'utf8').split('\n');
  const i = lines.findIndex(l => l.includes(needle));
  if (i < 0) throw new Error('needle not found: ' + needle);
  return i;
}
function request(port, path) {
  return new Promise((res, rej) => http.get({ port, path }, r => { let b = ''; r.on('data', c => b += c); r.on('end', () => res(b)); }).on('error', rej));
}
function kill(p) { try { p.kill('SIGKILL'); } catch (e) {} }
module.exports = { launch, launchPlain, CDP, lineOf, request, kill, SRV, SHADOW };
