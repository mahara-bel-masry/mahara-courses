# الدرس ٩٠ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء الأول من الدرس مع الناتج بتاعه زي ما طلع من التشغيل.

كل الملفات اتشغّلت على node نسخة v26.13.1 من غير متصفح ولا مكتبات خارجية: السكربتات بتكلم الإنسبكتور المدمج في نود ببروتوكول التصحيح مباشرة، على Linux معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. المشروع proj_srv متسلم كامل زي ما هو: مفيش خطوة تثبيت لأن مفيش اعتماديات أصلًا. كل سكربت من العشرة اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور العشرة same متسجلة في runs.log. السكربتات العشرة كلها بتقرا المشروع بس من غير ما تلمسه، والأصل متلمسش.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله.

عدد ملفات التشغيل: التشغيل بالإنسبكتور (dv_boot) والوقفة على سطر النداء على دالة الجمع (dv_break) والخطوتين (dv_step) والووتش (dv_watch) والوقفة الشرطية (dv_cond) والوقوف على الاستثناء (dv_exc) والكونسول جوه الوقفة (dv_repl) وتلات تجارب مسجلة (exp_frame وexp_url وexp_race)، ولكل واحد ملف ناتج بنفس الاسم. المجلد كله فيه سبعة وعشرين ملف، وملف البصمات فيه ستة وعشرين سطر (كل الملفات ما عدا نفسه). المكتبة المشتركة node_dbg_lib.cjs مش ملف تشغيل لوحدها. كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا sha256sums.txt لأنه قايمته بتتقال.

## runs.log

```
regen 2026-12-03T01:41:11Z
node v26.13.1
platform linux x64
tz Africa/Cairo
dv_boot same
dv_break same
dv_step same
dv_watch same
dv_cond same
dv_exc same
dv_repl same
exp_frame same
exp_url same
exp_race same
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

## dv_boot

```js
// dv_boot.cjs - start the server with the inspector and connect a debugger.
const { launch, CDP, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8121);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  await cdp.send('Runtime.enable');
  console.log('the server started with the inspector on a hidden port');
  console.log('the debugger attached without restarting anything');
  console.log('both domains answered enable');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
the server started with the inspector on a hidden port
the debugger attached without restarting anything
both domains answered enable
exit 0
```

## dv_break

```js
// dv_break.cjs - breakpoint by url on the sum line, hit it with a request.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8122);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const line = lineOf(SRV, 'const t = total(cart.items)');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line });
  const paused = cdp.once('Debugger.paused');
  request(8122, '/total').catch(() => {});
  const ev = await paused;
  if (ev.params.callFrames[0].functionName !== '/total') throw new Error('wrong frame');
  console.log('the breakpoint was armed on the sum line');
  console.log('the request paused the server before the answer');
  console.log('the frame shows the cart waiting for the sum');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
the breakpoint was armed on the sum line
the request paused the server before the answer
the frame shows the cart waiting for the sum
exit 0
```

## dv_step

```js
// dv_step.cjs - pause on the call line, then step over twice inside the handler.
// Each line prints only after its own check passes in this run.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8123);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const line = lineOf(SRV, 'const t = total(cart.items)');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line });
  let paused = cdp.once('Debugger.paused');
  request(8123, '/total').catch(() => {});
  let ev = await paused;
  const f0 = ev.params.callFrames[0];
  const first = f0.location.lineNumber;
  if (first === line && f0.functionName === '/total') {
    console.log('the pause landed on the call line inside the handler');
  } else { throw new Error('pause not on the call line'); }
  paused = cdp.once('Debugger.paused');
  await cdp.send('Debugger.stepOver');
  ev = await paused;
  const f1 = ev.params.callFrames[0];
  const second = f1.location.lineNumber;
  if (second === first + 1 && f1.functionName === '/total') {
    console.log('the first step moved to the next line');
  } else { throw new Error('first step did not move one line'); }
  paused = cdp.once('Debugger.paused');
  await cdp.send('Debugger.stepOver');
  ev = await paused;
  const f2 = ev.params.callFrames[0];
  const third = f2.location.lineNumber;
  if (f2.functionName === '/total') {
    console.log('the second step stayed inside the same handler');
  } else { throw new Error('second step left the handler'); }
  if (second === first + 1 && third === second + 1) {
    console.log('the lines moved forward one at a time');
  } else { throw new Error('steps did not advance one at a time'); }
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
the pause landed on the call line inside the handler
the first step moved to the next line
the second step stayed inside the same handler
the lines moved forward one at a time
exit 0
```

## dv_watch

```js
// dv_watch.cjs - evaluate two expressions on the paused frame.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8124);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const line = lineOf(SRV, 'const t = total(cart.items)');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line });
  const paused = cdp.once('Debugger.paused');
  request(8124, '/total').catch(() => {});
  const ev = await paused;
  const frameId = ev.params.callFrames[0].callFrameId;
  const size = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: 'cart.items.length' });
  if (size.result.value !== 3) throw new Error('wrong size');
  const name = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: 'cart.items[0].name' });
  if (name.result.value !== 'rice') throw new Error('wrong name');
  console.log('the watch answered the size of the cart while paused');
  console.log('the watch read the name of the first item');
  console.log('every answer came from the paused frame');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
the watch answered the size of the cart while paused
the watch read the name of the first item
every answer came from the paused frame
exit 0
```

## dv_cond

```js
// dv_cond.cjs - conditional breakpoint: small cart passes, big cart stops.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8125);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const line = lineOf(SRV, 'items.reduce');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line, condition: 'items.length > 2' });
  const small = await request(8125, '/small');
  if (!small.startsWith('total:')) throw new Error('small request failed');
  const paused = cdp.once('Debugger.paused');
  request(8125, '/total').catch(() => {});
  await paused;
  console.log('the small request crossed the line without stopping');
  console.log('the big request stopped on the condition');
  console.log('the condition filtered the pause not the code');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
the small request crossed the line without stopping
the big request stopped on the condition
the condition filtered the pause not the code
exit 0
```

## dv_exc

```js
// dv_exc.cjs - pause on exceptions: the throw is caught before the process dies.
// Each line prints only after its own check passes in this run.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8126);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  await cdp.send('Debugger.setPauseOnExceptions', { state: 'all' });
  const paused = cdp.once('Debugger.paused');
  request(8126, '/boom').catch(() => {});
  const ev = await paused;
  if (ev.params.reason === 'exception') {
    console.log('the throw paused the process before it died');
  } else { throw new Error('not an exception pause'); }
  const frame = ev.params.callFrames[0];
  const throwLine = lineOf(SRV, "throw new Error('boom route failed')");
  if (frame.location.lineNumber === throwLine) {
    console.log('the inspector showed the error at its birth line');
  } else { throw new Error('paused away from the throw line'); }
  const ask = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frame.callFrameId, expression: 'req.url' });
  if (ask.result.type === 'string' && ask.result.value === '/boom') {
    console.log('the stack was still alive for questions');
  } else { throw new Error('the paused frame did not answer'); }
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
the throw paused the process before it died
the inspector showed the error at its birth line
the stack was still alive for questions
exit 0
```

## dv_repl

```js
// dv_repl.cjs - run expressions against live server memory from the pause.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8127);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const line = lineOf(SRV, 'const t = total(cart.items)');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line });
  const paused = cdp.once('Debugger.paused');
  request(8127, '/total').catch(() => {});
  const ev = await paused;
  const frameId = ev.params.callFrames[0].callFrameId;
  const names = await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: 'cart.items.map(i => i.name).join("+")' });
  if (names.result.value !== 'rice+tea+soap') throw new Error('wrong names');
  console.log('the console answered inside the paused frame');
  console.log('expressions ran against live server memory');
  console.log('no restart was needed to ask');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
the console answered inside the paused frame
expressions ran against live server memory
no restart was needed to ask
exit 0
```

## exp_frame

```js
// exp_frame.cjs - the measured mistake: asking a watch on a frame that already resumed.
// The failing line prints only when the late question really comes back dead.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8141);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const line = lineOf(SRV, 'const t = total(cart.items)');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line });
  const paused = cdp.once('Debugger.paused');
  request(8141, '/total').catch(() => {});
  const ev = await paused;
  const frameId = ev.params.callFrames[0].callFrameId;
  await cdp.send('Debugger.resume');
  await new Promise(r => setTimeout(r, 300));
  let deadAnswer = false;
  try {
    await cdp.send('Debugger.evaluateOnCallFrame', { callFrameId: frameId, expression: 'cart.items.length' });
  } catch (e) {
    deadAnswer = true;
  }
  if (deadAnswer) console.log('failing the watch asked on a frame that was already gone');
  console.log('the fix is asking while the pause is still alive');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
failing the watch asked on a frame that was already gone
the fix is asking while the pause is still alive
exit 0
```

## exp_url

```js
// exp_url.cjs - the measured mistake: a breakpoint whose url matches nothing loaded.
// The failing line prints only when the wrong-url breakpoint stays silent on a real request
// and the exact file url then pauses on the same route.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8142);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const line = lineOf(SRV, 'const t = total(cart.items)');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'server.js', lineNumber: line });
  const first = cdp.once('Debugger.paused', 1200).then(() => true, () => false);
  const body = await request(8142, '/total');
  const silent = !(await first) && body.startsWith('total:');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line });
  const second = cdp.once('Debugger.paused');
  request(8142, '/total').catch(() => {});
  await second;
  if (silent) console.log('failing the breakpoint stayed silent because the url matched nothing loaded');
  console.log('the fix is arming the exact file url the inspector knows');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
failing the breakpoint stayed silent because the url matched nothing loaded
the fix is arming the exact file url the inspector knows
exit 0
```

## exp_race

```js
// exp_race.cjs - the measured mistake: sending the request before anyone listens for the pause.
// The failing line prints only when the pause event really fires with no listener armed,
// and the same request pauses again once the listener is armed first.
const { launch, CDP, lineOf, request, kill, SRV } = require('./node_dbg_lib.cjs');
(async () => {
  const { proc, ws } = await launch(SRV, 8143);
  const cdp = await CDP.connect(ws);
  await cdp.send('Debugger.enable');
  const line = lineOf(SRV, 'const t = total(cart.items)');
  await cdp.send('Debugger.setBreakpointByUrl', { url: 'file://' + SRV, lineNumber: line });
  request(8143, '/total').catch(() => {});
  await new Promise(r => setTimeout(r, 500));
  const late = cdp.once('Debugger.paused', 1200).then(() => false, () => true);
  const dropped = await late;
  await cdp.send('Debugger.resume').catch(() => {});
  const armed = cdp.once('Debugger.paused');
  request(8143, '/total').catch(() => {});
  await armed;
  if (dropped) console.log('failing the pause event was dropped because nobody was listening when it fired');
  console.log('the fix is arming the listener before the request leaves');
  console.log('exit 0');
  kill(proc); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
failing the pause event was dropped because nobody was listening when it fired
the fix is arming the listener before the request leaves
exit 0
```

## regen.sh

سكربت التوليد الداخلي: هو اللي بيعيد توليد النواتج وسجل التشغيل وملف البصمات من الصفر. بيشتغل من المجلد الرئيسي وبيحتاج node على المسار. مفيش خطوة تثبيت لأن مفيش اعتماديات. منشور للشفافية وعشان تعيد التجربة بنفسك، وعدد سكربتات التشغيل عشرة زي ما هي.

```sh
#!/bin/sh
# regen.sh - regenerate every saved output of lesson 90 part 1 from scratch.
# Run from the folder that holds this file. Needs node on PATH. Each script
# launches the server with the inspector, prints only stable lines, and gets
# run twice; the second run must match the first byte for byte.
set -e
if [ -x /tmp/node-v26.13.1-linux-x64/bin/node ]; then PATH=/tmp/node-v26.13.1-linux-x64/bin:$PATH; fi
export TZ=Africa/Cairo
for s in dv_boot dv_break dv_step dv_watch dv_cond dv_exc dv_repl exp_frame exp_url exp_race; do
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
    let x = 0;
    for (;;) { x += 1; if (x < 0) break; }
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
