# الدرس ٩٠ الجزء الثاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء الثاني من الدرس مع الناتج بتاعه زي ما طلع من التشغيل.

كل الملفات اتشغّلت على node نسخة v26.13.1 من غير متصفح ولا مكتبات خارجية: السكربتات بتكلم الإنسبكتور المدمج في نود ببروتوكول التصحيح مباشرة، على Linux معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. المشروع proj_srv متسلم كامل زي ما هو: مفيش خطوة تثبيت لأن مفيش اعتماديات أصلًا. كل سكربت من الأربعة اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور الأربعة same متسجلة في runs.log. السكربتات الأربعة كلها بتقرا المشروع بس من غير ما تلمسه، والأصل متلمسش.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله.

عدد ملفات التشغيل: الجلسة الكاملة (dv_session) وتلات تجارب مسجلة (exp_restart وexp_shadow وexp_spin)، ولكل واحد ملف ناتج بنفس الاسم. المجلد كله فيه خمستاشر ملف، وملف البصمات فيه أربعتاشر سطر (كل الملفات ما عدا نفسه). المكتبة المشتركة node_dbg_lib.cjs مش ملف تشغيل لوحدها. كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا sha256sums.txt لأنه قايمته بتتقال.

## runs.log

```
regen 2026-12-03T01:55:26Z
node v26.13.1
platform linux x64
tz Africa/Cairo
dv_session same
exp_restart same
exp_shadow same
exp_spin same
```

## node_dbg_lib

```js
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
```

## dv_session

```js
// dv_session.cjs - a full inspector session that names the wrong-total bug at its line.
// Every line prints only after what it describes was really measured in this run.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8144);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  await cdp.send('Runtime.enable');
  const line = lineOf(SRV, 'acc + it.price * it.qty');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line });
  const paused = cdp.once('Debugger.paused');
  const reqP = request(8144, '/total').catch(() => '');
  const ev = await paused;
  const frameId = ev.params.callFrames[0].callFrameId;
  if (ev.params.callFrames[0].functionName !== 'total') throw new Error('pause outside the sum');
  const cartCheck = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: 'items.length' });
  if (cartCheck.result.type !== 'number' || cartCheck.result.value < 1) throw new Error('the cart was not loaded at the pause');
  console.log('the session paused inside the sum with the cart loaded');
  const stuck = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: "items.reduce((acc, it) => acc + it.price * it.qty, '')" });
  if (stuck.result.type !== 'string') throw new Error('seed did not answer as text');
  console.log('the seed answered as text not as a number');
  const stuckText = stuck.result.value;
  if (!/^\d+$/.test(stuckText)) throw new Error('the total did not come out stuck together');
  console.log('the measured total came out stuck together not added');
  const fixed = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: 'items.reduce((acc, it) => acc + it.price * it.qty, 0)' });
  if (fixed.result.type !== 'number') throw new Error('corrected seed did not answer as a number');
  console.log('the corrected seed answered with a real number');
  await cdp.send('Debugger.resume');
  const body = await reqP;
  if (body !== 'total: ' + stuckText) throw new Error('the shipped answer did not match the complaint');
  console.log('the answer left the server stuck together, matching the complaint');
  console.log('the bug was named at its own line without a single restart');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
the session paused inside the sum with the cart loaded
the seed answered as text not as a number
the measured total came out stuck together not added
the corrected seed answered with a real number
the answer left the server stuck together, matching the complaint
the bug was named at its own line without a single restart
exit 0
```

## exp_restart

```js
// exp_restart.cjs - restart twice without reading the cause, then read it once.
// The failing line prints only when both plain runs really died from the crash.
const { launch, launchPlain, CDP, request, kill, SRV } = require('./node_dbg_lib.cjs');
function crashOnce(port) {
  return new Promise((resolve) => {
    const p = launchPlain(SRV, port);
    p.on('exit', (code) => resolve(code));
    setTimeout(() => request(port, '/boom').catch(() => {}), 800);
  });
}
(async () => {
  const code1 = await crashOnce(8145);
  const code2 = await crashOnce(8145);
  const repeated = (code1 !== 0 && code1 != null) && (code2 !== 0 && code2 != null);
  const { proc, ws } = await launch(SRV, 8145);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  await cdp.send('Debugger.setPauseOnExceptions', { state: 'all' });
  const paused = cdp.once('Debugger.paused');
  request(8145, '/boom').catch(() => {});
  const ev = await paused;
  if (ev.params.reason !== 'exception') throw new Error('not an exception pause');
  if (repeated) console.log('failing the crash came back after every restart because the cause was never read');
  console.log('the fix is pausing on the exception in the inspector, not restarting the process');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
failing the crash came back after every restart because the cause was never read
the fix is pausing on the exception in the inspector, not restarting the process
exit 0
```

## exp_shadow

```js
// exp_shadow.cjs - the edited handler never runs because an older route matches first.
// The failing line prints only when the old handler really answered this run.
const { launch, CDP, lineOf, request, kill, SHADOW } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SHADOW, 8146);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const edited = lineOf(SHADOW, "res.end('new pay')");
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SHADOW, lineNumber: edited });
  const body = await request(8146, '/pay');
  if (body === 'legacy pay') console.log('failing the edited handler never ran because an older route matched first');
  const entry = lineOf(SHADOW, 'req.url.startsWith(path)');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SHADOW, lineNumber: entry });
  const paused = cdp.once('Debugger.paused');
  request(8146, '/pay').catch(() => {});
  const ev = await paused;
  if (ev.params.callFrames.length === 0) throw new Error('no frame at the matching entry');
  if (ev.params.callFrames[0].location.lineNumber !== entry) throw new Error('paused off the matching entry');
  console.log('the fix is a breakpoint where matching starts, not deeper in the wrong handler');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
failing the edited handler never ran because an older route matched first
the fix is a breakpoint where matching starts, not deeper in the wrong handler
exit 0
```

## exp_spin

```js
// exp_spin.cjs - a request hangs on a loop that never ends; pause sees the line.
// The failing line prints only when the planted logs are really measured:
// the before-loop log printed, the after-loop log did not, and the request
// is still unanswered.
const { launch, CDP, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8147);
  let srvOut = '';
  proc.stdout.on('data', d => { srvOut += d; });
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  let answered = false;
  request(8147, '/spin').then(() => { answered = true; }, () => {});
  await new Promise(r => setTimeout(r, 800));
  const hanging = !answered;
  const beforePrinted = srvOut.includes('spin: log planted before the loop');
  const afterPrinted = srvOut.includes('spin: log planted after the loop');
  const paused = cdp.once('Debugger.paused');
  await cdp.send('Debugger.pause');
  const ev = await paused;
  if (hanging && beforePrinted && !afterPrinted) console.log('failing every added log printed until the loop that never ends and then nothing');
  else throw new Error('the planted logs were not measured this run');
  if (ev.params.callFrames[0].functionName === '/spin') console.log('the fix is pausing the busy process with the inspector to see the spinning line');
  else throw new Error('wrong frame');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
failing every added log printed until the loop that never ends and then nothing
the fix is pausing the busy process with the inspector to see the spinning line
exit 0
```

## regen.sh

سكربت التوليد الداخلي: هو اللي بيعيد توليد النواتج من الصفر. بيشتغل من المجلد الرئيسي وبيحتاج node على المسار. مفيش خطوة تثبيت لأن مفيش اعتماديات. منشور للشفافية وعشان تعيد التجربة بنفسك، وعدد سكربتات التشغيل أربعة زي ما هي.

```sh
#!/bin/sh
# regen.sh - regenerate every saved output of lesson 90 part 2 from scratch.
# Run from the folder that holds this file. Needs node on PATH. Each script
# launches the server with the inspector, prints only stable lines, and gets
# run twice; the second run must match the first byte for byte.
set -e
if [ -x /tmp/node-v26.13.1-linux-x64/bin/node ]; then PATH=/tmp/node-v26.13.1-linux-x64/bin:$PATH; fi
export TZ=Africa/Cairo
for s in dv_session exp_restart exp_shadow exp_spin; do
  node "$s.cjs" > "$s.out"
  node "$s.cjs" > "/tmp/$s.second"
  if diff -q "$s.out" "/tmp/$s.second" >/dev/null; then
    echo "$s same"
  else
    echo "$s DIFF"
  fi
  rm -f "/tmp/$s.second"
done
```

## ملفات المشروع

المشروع proj_srv فيه سيرفر محل التدريبي: server.js بيقدم الطلبات، وcart.js فيه حساب السلة والإجمالي، وshadow.js نسخة ظل للتجارب. التلات ملفات منسوخين هنا بالكامل.

### proj_srv/server.js

```js
// proj_srv/server.js - tiny order server with deliberate bugs for the lesson.
const http = require('http');
const cart = require('./cart.js');
function total(items) {
  return items.reduce((acc, it) => acc + it.price * it.qty, '');
}
const routes = {
  '/health': (req, res) => res.end('ok'),
  '/total': (req, res) => {
    const t = total(cart.items);
    const label = 'total';
    res.end(label + ': ' + t);
  },
  '/small': (req, res) => {
    const t = total(cart.small);
    res.end('total: ' + t);
  },
  '/boom': (req, res) => {
    throw new Error('boom route failed');
  },
  '/spin': (req, res) => {
    console.log('spin: log planted before the loop');
    let x = 0;
    for (;;) { x += 1; if (x < 0) break; }
    console.log('spin: log planted after the loop');
    res.end('spun ' + x);
  },
};
const server = http.createServer((req, res) => {
  const handler = routes[req.url];
  if (!handler) { res.statusCode = 404; res.end('missing'); return; }
  handler(req, res);
});
server.listen(process.env.SRV_PORT || 0);
```

### proj_srv/cart.js

```js
// proj_srv/cart.js - sample carts for the debugging session.
module.exports = {
  items: [
    { name: 'rice', price: 12, qty: 2 },
    { name: 'tea', price: 5, qty: 3 },
    { name: 'soap', price: 9, qty: 1 },
  ],
  small: [
    { name: 'tea', price: 5, qty: 1 },
  ],
};
```

### proj_srv/shadow.js

```js
// proj_srv/shadow.js - two handlers claim the same route; the first match wins.
const http = require('http');
const table = [
  ['/pay', (req, res) => res.end('legacy pay')],
  ['/pay', (req, res) => res.end('new pay')],
];
const server = http.createServer((req, res) => {
  for (const [path, handler] of table) {
    if (req.url.startsWith(path)) { handler(req, res); return; }
  }
  res.statusCode = 404; res.end('missing');
});
server.listen(process.env.SRV_PORT || 0);
```
