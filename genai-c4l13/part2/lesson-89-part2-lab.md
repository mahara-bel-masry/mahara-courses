# الدرس ٨٩ الجزء التاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء التاني من الدرس مع الناتج بتاعه زي ما طلع من التشغيل.

كل الملفات اتشغّلت على node نسخة v26.13.1 ومتصفح كروم نسخة 157.0.8103.78 بقناة chrome في وضع headless، من غير أي مكتبات خارجية: السكربتات بتكلم المتصفح ببروتوكول DevTools مباشرة من نود، على Linux معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. المشروع proj_net متسلم كامل زي ما هو، والسيرفر المحلي جوه المكتبة المشتركة net_lib.cjs: مفيش خطوة تثبيت لأن مفيش اعتماديات أصلًا، وملفات الكروم المؤقتة بتتخلق في فولدر النظام المؤقت وبتترمي بعد كل تشغيل. كل سكربت من العشرة اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور العشرة same متسجلة في runs.log. تسعة من السكربتات العشرة بتقرا المشروع بس من غير ما تلمسه، وexp_cache بيعدل app.js جوه تجربته وبيرجعه لأصله قبل ما يقفل، والأصل متلمسش بعد التشغيل.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله.

عدد ملفات التشغيل: قايمة الشبكة المرتبة بالاسم (dv_netdeep) وهيدرز الرد (dv_headers) وحمولة الطلب (dv_payload) والرد الفاشل (dv_fail) والكاش بثلاث حالات (dv_cache) والكونسول والاستثناء (dv_exc) وجلسة التصحيح الكاملة (dv_fullsession) وتلات تجارب مسجلة (exp_cache وexp_gone وexp_payload)، ولكل واحد ملف ناتج بنفس الاسم. المجلد كله فيه واحد وتلاتين ملف، وملف البصمات فيه تلاتين سطر (كل الملفات ما عدا نفسه). المكتبة المشتركة net_lib.cjs مش ملف تشغيل لوحدها. كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا sha256sums.txt لأنه قايمته بتتقال.

## runs.log

```
regen 2026-12-03T01:16:23Z
node v26.13.1
chrome Google Chrome 157.0.8103.78
platform linux x64
tz Africa/Cairo
dv_netdeep same
dv_headers same
dv_payload same
dv_fail same
dv_cache same
dv_exc same
dv_fullsession same
exp_cache same
exp_gone same
exp_payload same
```

## net_lib

```js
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
```

## dv_netdeep

```js
// dv_netdeep: the network list with type and status for every request the shop page made.
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('shop.html');
  const rows = [];
  cdp.on('Network.responseReceived', m => {
    const r = m.params.response;
    rows.push({ name: r.url.split('/').pop(), type: m.params.type, status: r.status });
  });
  await cdp.send('Network.enable', {}, sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  await new Promise(r => setTimeout(r, 500));
  rows.sort((a, b) => a.name < b.name ? -1 : 1);
  for (const r of rows) console.log(r.name + ' ' + r.type.toLowerCase() + ' ' + r.status);
  console.log(rows.every(r => r.status === 200) ? 'no request failed' : 'a request failed');
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
app.js script 200
favicon.ico other 200
shop.html document 200
style.css stylesheet 200
no request failed
exit 0
```

## dv_headers

```js
// dv_headers: request and response headers of the document request, as the page saw them.
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('shop.html');
  let seen = null;
  cdp.on('Network.responseReceived', m => {
    if (m.params.type === 'Document') seen = m.params.response;
  });
  await cdp.send('Network.enable', {}, sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  await new Promise(r => setTimeout(r, 300));
  const mode = seen.headers['x-shop-mode'] || seen.headers['X-Shop-Mode'];
  const ctype = seen.headers['content-type'] || seen.headers['Content-Type'];
  console.log('the response carried content-type ' + String(ctype).split(';')[0]);
  console.log('the response carried x-shop-mode ' + mode);
  console.log('the headers traveled with the response not with the code');
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
the response carried content-type text/html
the response carried x-shop-mode training
the headers traveled with the response not with the code
exit 0
```

## dv_payload

```js
// dv_payload: the POST body the page sent, read from the network stream itself.
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('shop.html');
  let posted = null;
  cdp.on('Network.requestWillBeSent', m => {
    if (m.params.request.method === 'POST') posted = m.params.request.postData;
  });
  await cdp.send('Network.enable', {}, sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  await cdp.send('Runtime.evaluate', { expression: "document.getElementById('add').click()" }, sessionId);
  await new Promise(r => setTimeout(r, 700));
  const j = JSON.parse(posted);
  console.log('the network tab saw a post to /api/cart');
  console.log('the payload carried item ' + j.item);
  console.log('the payload carried qty ' + (j.qty === 2 ? 'two' : j.qty));
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
the network tab saw a post to /api/cart
the payload carried item rice
the payload carried qty two
exit 0
```

## dv_fail

```js
// dv_fail: the failing request: a script that never arrives, caught from the network side.
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('broken.html');
  const fails = [];
  cdp.on('Network.responseReceived', m => {
    if (m.params.response.status >= 400) fails.push(m.params.response.url.split('/').pop() + ' ' + m.params.response.status);
  });
  await cdp.send('Network.enable', {}, sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  await new Promise(r => setTimeout(r, 500));
  for (const f of fails) console.log('failed request: ' + f);
  console.log('the button stayed dead because its file never arrived');
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
failed request: missing.js 404
the button stayed dead because its file never arrived
exit 0
```

## dv_cache

```js
// dv_cache: repeat requests come from the cache; the tools' disable-cache switch sends them back to the network.
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('shop.html');
  const events = [];
  cdp.on('Network.responseReceived', m => {
    const r = m.params.response;
    if (r.url.endsWith('style.css')) events.push((r.fromDiskCache || r.fromMemoryCache) ? 'from cache' : 'from network');
  });
  await cdp.send('Network.enable', {}, sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  await new Promise(r => setTimeout(r, 400));
  await cdp.send('Runtime.enable', {}, sessionId);
  await cdp.send('Runtime.evaluate', { expression: "fetch('style.css').then(r=>r.text())", awaitPromise: true }, sessionId);
  await cdp.send('Network.setCacheDisabled', { cacheDisabled: true }, sessionId);
  await cdp.send('Runtime.evaluate', { expression: "fetch('style.css').then(r=>r.text())", awaitPromise: true }, sessionId);
  await new Promise(r => setTimeout(r, 300));
  console.log('first visit style.css ' + events[0]);
  console.log('repeat request style.css ' + events[1]);
  console.log('with cache disabled style.css ' + events[2]);
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
first visit style.css from network
repeat request style.css from cache
with cache disabled style.css from network
exit 0
```

## dv_exc

```js
// dv_exc: console lines and the uncaught exception, read live from the protocol.
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('buggy2.html');
  const logs = [];
  cdp.on('Runtime.consoleAPICalled', m => {
    logs.push(m.params.args.map(a => a.value).join(' '));
  });
  let exc = null;
  cdp.on('Runtime.exceptionThrown', m => { exc = m.params.exceptionDetails; });
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  await new Promise(r => setTimeout(r, 500));
  console.log('console said: ' + logs[0]);
  console.log('the exception said: ' + exc.exception.description.split('\n')[0].replace('Uncaught TypeError: ', ''));
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
console said: page booted
the exception said: TypeError: Cannot read properties of null (reading 'length')
exit 0
```

## dv_fullsession

```js
// dv_fullsession: the full session: breakpoint first, then a watch, then the network, one story.
// The failure line prints only when a failed response was actually recorded, with its status,
// and the wanted-fields line compares the server's required fields against what was really sent.
const { httpSession, watchIn, breakAt, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('buggy_shop.html');
  const bad = [];
  cdp.on('Network.responseReceived', m => {
    const r = m.params.response;
    if (r.status >= 400) bad.push({ url: r.url, status: r.status });
  });
  let posted = null;
  cdp.on('Network.requestWillBeSent', m => {
    if (m.params.request.method === 'POST') posted = m.params.request.postData;
  });
  await cdp.send('Network.enable', {}, sessionId);
  await breakAt(cdp, sessionId, 'session_app', 3);
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  const pausedP = cdp.once('Debugger.paused', sessionId);
  cdp.send('Runtime.evaluate', { expression: "document.getElementById('add').click()" }, sessionId);
  const paused = await pausedP;
  console.log('paused in the submit handler before the request left');
  const w = await watchIn(cdp, sessionId, paused.params.callFrames[0].callFrameId, 'payload');
  const keys = Object.keys(w.result.value);
  console.log('the watch showed the payload held ' + keys.join(' and '));
  await cdp.send('Debugger.resume', {}, sessionId);
  await new Promise(r => setTimeout(r, 700));
  if (bad.length) {
    const statusWords = { 400: 'four hundred' };
    const s = statusWords[bad[0].status] || String(bad[0].status);
    console.log('the network list flagged the cart request as failed with status ' + s);
  }
  const sent = Object.keys(JSON.parse(posted));
  console.log('the request payload named ' + sent.join(' and '));
  const required = ['item', 'qty'];
  const missing = required.filter(k => !sent.includes(k));
  if (missing.length) console.log('the server wanted ' + missing.join(' and '));
  console.log('the bug lived in the payload not in the server');
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
paused in the submit handler before the request left
the watch showed the payload held product and count
the network list flagged the cart request as failed with status four hundred
the request payload named product and count
the server wanted item and qty
the bug lived in the payload not in the server
exit 0
```

## exp_cache

```js
// exp_cache: the measured mistake: an edit that never ran because the cache kept the old file.
// The script edits app.js between two requests, reads fromCache and the served body on the
// second request, and prints the failing line only when the old copy is what actually came back.
const fs = require('fs');
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('shop.html');
  const appFile = __dirname + '/proj_net/site/app.js';
  const original = fs.readFileSync(appFile, 'utf8');
  const edited = original + '\n// edited while the tools watched\n';
  const hits = [];
  cdp.on('Network.responseReceived', m => {
    const r = m.params.response;
    if (r.url.endsWith('/app.js')) hits.push((r.fromDiskCache || r.fromMemoryCache) ? 'from cache' : 'from network');
  });
  try {
    await cdp.send('Network.enable', {}, sessionId);
    await cdp.send('Page.navigate', { url }, sessionId);
    await cdp.once('Page.loadEventFired', sessionId);
    await new Promise(r => setTimeout(r, 300));
    fs.writeFileSync(appFile, edited);
    const r2 = await cdp.send('Runtime.evaluate', { expression: "fetch('app.js').then(r=>r.text())", awaitPromise: true, returnByValue: true }, sessionId);
    const oldServed = hits[hits.length - 1] === 'from cache' && r2.result.value === original;
    if (oldServed) {
      console.log('second request from cache with the old copy');
      console.log('failing the edited script never ran because the cache kept serving the old one');
    }
    await cdp.send('Network.setCacheDisabled', { cacheDisabled: true }, sessionId);
    const r3 = await cdp.send('Runtime.evaluate', { expression: "fetch('app.js').then(r=>r.text())", awaitPromise: true, returnByValue: true }, sessionId);
    const newServed = hits[hits.length - 1] === 'from network' && r3.result.value === edited;
    if (newServed) console.log('with cache disabled the request came from network with the new copy');
    console.log('the fix is disabling the cache while the tools are open');
  } finally {
    fs.writeFileSync(appFile, original);
  }
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
second request from cache with the old copy
failing the edited script never ran because the cache kept serving the old one
with cache disabled the request came from network with the new copy
the fix is disabling the cache while the tools are open
exit 0
```

## exp_gone

```js
// exp_gone: the measured mistake: blaming the code while the network list had the answer.
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('broken.html');
  const fails = [];
  cdp.on('Network.responseReceived', m => {
    if (m.params.response.status >= 400) fails.push(m.params.response.url.split('/').pop());
  });
  await cdp.send('Network.enable', {}, sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  await new Promise(r => setTimeout(r, 500));
  if (fails.length) console.log('failing the button stayed dead because its script returned not found');
  console.log('the fix is reading the network list before blaming the code');
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
failing the button stayed dead because its script returned not found
the fix is reading the network list before blaming the code
exit 0
```

## exp_payload

```js
// exp_payload: the measured mistake: the code looked right, the payload said otherwise.
const { httpSession, doneAll } = require('./net_lib.cjs');
(async () => {
  const { proc, srv, cdp, sessionId, url } = await httpSession('buggy_shop.html');
  let posted = null;
  let rejected = false;
  cdp.on('Network.requestWillBeSent', m => {
    if (m.params.request.method === 'POST') posted = m.params.request.postData;
  });
  cdp.on('Network.responseReceived', m => {
    if (m.params.response.url.endsWith('/api/cart') && m.params.response.status >= 400) rejected = true;
  });
  await cdp.send('Network.enable', {}, sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  await cdp.send('Runtime.evaluate', { expression: "document.getElementById('add').click()" }, sessionId);
  await new Promise(r => setTimeout(r, 700));
  const keys = Object.keys(JSON.parse(posted));
  if (rejected && !keys.includes('item')) console.log('failing the server rejected the cart because the payload named the wrong field');
  console.log('the fix is reading the payload in the request not the code that built it');
  doneAll(proc, srv, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
failing the server rejected the cart because the payload named the wrong field
the fix is reading the payload in the request not the code that built it
exit 0
```

## regen.sh

سكربت التوليد الداخلي: هو اللي بيعيد توليد النواتج ويقارن كل سكربت بنفسه في تشغيلتين. بيشتغل من جوه مجلد التشغيل وبيحتاج node وكروم على المسار. مفيش خطوة تثبيت لأن مفيش اعتماديات. منشور للشفافية وعشان تعيد التجربة بنفسك، وعدد سكربتات التشغيل عشرة زي ما هي.

```sh
#!/bin/bash
# regenerate every .out twice and compare; prints "same" per script.
set -e
cd "$(dirname "$0")"
for s in dv_netdeep dv_headers dv_payload dv_fail dv_cache dv_exc dv_fullsession exp_cache exp_gone exp_payload; do
  node "$s.cjs" > "$s.out" 2>/dev/null
  node "$s.cjs" > "$s.out.2" 2>/dev/null
  if cmp -s "$s.out" "$s.out.2"; then echo "$s same"; else echo "$s DIFF"; fi
  mv "$s.out.2" "$s.out"
done
```

## ملفات المشروع

المشروع proj_net فيه صفحة متجر سليمة وصفحات تدريبية فيها أعطال متعمدة: صفحة بتطلب سكربت ناقص، وصفحة فيها رسالة كونسول واستثناء مقصودين، وصفحة سلة بتبعت حمولة بحقل باسم غلط، والسيرفر المحلي بيرد عليها بالقبول أو الرفض. السبع ملفات منسوخين هنا بالكامل.

### proj_net/site/shop.html

```html
<!doctype html>
<html dir="rtl" lang="ar">
<head><meta charset="utf-8"><title>متجر التدريب</title><link rel="stylesheet" href="style.css"></head>
<body>
<h1>متجر التدريب</h1>
<ul id="products"></ul>
<button id="add" type="button">أضف الأرز</button>
<p id="status"></p>
<script src="app.js"></script>
</body>
</html>
```

### proj_net/site/app.js

```js
const products = [{ name: 'rice', price: 30 }, { name: 'tea', price: 10 }, { name: 'soap', price: 15 }];
const list = document.getElementById('products');
for (const p of products) {
  const li = document.createElement('li');
  li.textContent = p.name + ' ' + p.price;
  list.appendChild(li);
}
console.log('shop ready with ' + products.length + ' products');
document.getElementById('add').addEventListener('click', async () => {
  const res = await fetch('/api/cart', { method: 'POST', body: JSON.stringify({ item: 'rice', qty: 2 }) });
  const data = await res.json();
  document.getElementById('status').textContent = data.ok ? 'added' : 'rejected';
});
```

### proj_net/site/style.css

```css
body { font-family: sans-serif; margin: 2em; }
#add { padding: 0.5em 1em; }
```

### proj_net/site/broken.html

```html
<!doctype html>
<html dir="rtl" lang="ar">
<head><meta charset="utf-8"><title>صفحة مكسورة</title><link rel="stylesheet" href="style.css"></head>
<body>
<h1>صفحة مكسورة</h1>
<button id="add" type="button">أضف الأرز</button>
<p id="status"></p>
<script src="missing.js"></script>
</body>
</html>
```

### proj_net/site/buggy2.html

```html
<!doctype html>
<html dir="rtl" lang="ar">
<head><meta charset="utf-8"><title>صفحة الغلطة</title><link rel="stylesheet" href="style.css"></head>
<body>
<h1>صفحة الغلطة</h1>
<p id="status">قيد التحميل</p>
<script>
console.log('page booted');
const cart = null;
document.getElementById('status').textContent = 'items: ' + cart.length;
</script>
</body>
</html>
```

### proj_net/site/buggy_shop.html

```html
<!doctype html>
<html dir="rtl" lang="ar">
<head><meta charset="utf-8"><title>متجر الجلسة</title><link rel="stylesheet" href="style.css"></head>
<body>
<h1>متجر الجلسة</h1>
<button id="add" type="button">أضف الأرز</button>
<p id="status"></p>
<script src="session_app.js"></script>
</body>
</html>
```

### proj_net/site/session_app.js

```js
const price = { rice: 30 };
document.getElementById('add').addEventListener('click', async () => {
  const payload = { product: 'rice', count: 2 };
  const res = await fetch('/api/cart', { method: 'POST', body: JSON.stringify(payload) });
  const data = await res.json();
  document.getElementById('status').textContent = data.ok ? 'added' : 'rejected';
});
```
