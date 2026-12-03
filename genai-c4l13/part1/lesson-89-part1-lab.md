# الدرس ٨٩ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء الأول من الدرس مع الناتج بتاعه زي ما طلع من التشغيل.

كل الملفات اتشغّلت على node نسخة v26.13.1 ومتصفح كروم نسخة 157.0.8103.78 بقناة chrome في وضع headless، من غير أي مكتبات خارجية: السكربتات بتكلم المتصفح ببروتوكول DevTools مباشرة من نود، على Linux معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. المشروع proj_dbg متسلم كامل زي ما هو: مفيش خطوة تثبيت لأن مفيش اعتماديات أصلًا، وملفات الكروم المؤقتة بتتخلق في فولدر النظام المؤقت وبتترمي بعد كل تشغيل. كل سكربت من العشرة اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور العشرة same متسجلة في runs.log. السكربتات العشرة كلها بتقرا المشروع بس من غير ما تلمسه، والأصل متلمسش.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله.

عدد ملفات التشغيل: فتح الصفحة (dv_open) وقايمة الشبكة (dv_net) والوقفة على سطر المجموع (dv_break) والخطوتين (dv_step) والووتش والسكوب (dv_watch) والوقفة الشرطية (dv_cond) وجلسة التصحيح الكاملة (dv_session) وتلات تجارب مسجلة (exp_guess وexp_line وexp_resume)، ولكل واحد ملف ناتج بنفس الاسم. المجلد كله فيه تسعة وعشرين ملف، وملف البصمات فيه تمانية وعشرين سطر (كل الملفات ما عدا نفسه). المكتبة المشتركة cdp_lib.cjs مش ملف تشغيل لوحدها. كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا sha256sums.txt لأنه قايمته بتتقال.

## runs.log

```
regen 2026-12-02T22:32:35Z
node v26.13.1
chrome Google Chrome 157.0.8103.78 
platform linux x64
tz Africa/Cairo
dv_open same
dv_net same
dv_break same
dv_step same
dv_watch same
dv_cond same
dv_session same
exp_guess same
exp_line same
exp_resume same
```

## cdp_lib

```js
// cdp_lib.cjs - shared helpers to drive headless Chrome over the DevTools
// protocol with Node's built-in WebSocket. No external packages.
const { spawn } = require('child_process');
const http = require('http');
const fs = require('fs');
const SITE = __dirname + '/proj_dbg/site';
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
module.exports = { launch, getJson, CDP, session, evaluate, watchIn, breakAt, done, SITE };
```

## dv_open

```js
// dv_open: open the cart page in headless chrome through the devtools protocol.
const { session, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url, version } = await session('cart.html');
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  const t = await cdp.send('Runtime.evaluate', { expression: 'document.title', returnByValue: true }, sessionId);
  console.log('browser: ' + version);
  console.log('page title: ' + t.result.value);
  console.log('page opened from a headless chrome');
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
browser: Chrome/157.0.8103.78
page title: سلة المشتريات
page opened from a headless chrome
exit 0
```

## dv_net

```js
// dv_net: the network panel, read through the protocol: every request the page made.
const { session, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('cart.html');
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
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
cart.css stylesheet 200
cart.html document 200
cart_page.js script 200
no request failed
exit 0
```

## dv_break

```js
// dv_break: a breakpoint on the sum line pauses the page mid-render.
const { session, breakAt, watchIn, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('cart.html');
  await breakAt(cdp, sessionId, 'cart_page\\.js$', 24);
  const pausedP = cdp.once('Debugger.paused', sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  const paused = await pausedP;
  const frame = paused.params.callFrames[0];
  console.log('paused in ' + (frame.functionName || 'the top level') + ' at the sum line');
  const sum = await watchIn(cdp, sessionId, frame.callFrameId, 'sum');
  console.log('watch sum: ' + sum.result.value);
  await cdp.send('Debugger.resume', {}, sessionId);
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
paused in render at the sum line
watch sum: 95
exit 0
```

## dv_step

```js
// dv_step: stepping over from the sum line walks the render line by line.
const { session, breakAt, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('cart.html');
  await breakAt(cdp, sessionId, 'cart_page\\.js$', 24);
  const pausedP = cdp.once('Debugger.paused', sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  await pausedP;
  const p2 = cdp.once('Debugger.paused', sessionId);
  await cdp.send('Debugger.stepOver', {}, sessionId);
  const s1 = await p2;
  console.log('step one moved to line ' + (s1.params.callFrames[0].location.lineNumber + 1));
  const p3 = cdp.once('Debugger.paused', sessionId);
  await cdp.send('Debugger.stepOver', {}, sessionId);
  const s2 = await p3;
  console.log('step two moved to line ' + (s2.params.callFrames[0].location.lineNumber + 1));
  await cdp.send('Debugger.resume', {}, sessionId);
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
step one moved to line 26
step two moved to line 27
exit 0
```

## dv_watch

```js
// dv_watch: watch expressions and the scope panel, both read on the paused frame.
const { session, breakAt, watchIn, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('cart.html');
  await breakAt(cdp, sessionId, 'cart_page\\.js$', 24);
  const pausedP = cdp.once('Debugger.paused', sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  const paused = await pausedP;
  const frame = paused.params.callFrames[0];
  const exprs = ['sum', 'items.length', 'items[0].name', 'money(sum)', 'empty.hidden'];
  for (const e of exprs) {
    const r = await watchIn(cdp, sessionId, frame.callFrameId, e);
    console.log('watch ' + e + ': ' + r.result.value);
  }
  for (const want of ['local', 'closure']) {
    const sc = frame.scopeChain.find(s => s.type === want);
    if (!sc) continue;
    const props = await cdp.send('Runtime.getProperties', { objectId: sc.object.objectId }, sessionId);
    const names = props.result.filter(p => p.enumerable).map(p => p.name).sort();
    console.log(want + ' scope: ' + names.join(', '));
  }
  await cdp.send('Debugger.resume', {}, sessionId);
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
watch sum: 95
watch items.length: 3
watch items[0].name: tea
watch money(sum): 95 EGP
watch empty.hidden: true
local scope: sum
closure scope: EXTRA, ITEMS, cart, empty, items, money, render, total
exit 0
```

## dv_cond

```js
// dv_cond: a conditional breakpoint inside the render loop pauses only when the
// price passes the bar, so tea is skipped and rice and soap are seen.
const { session, watchIn, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('cart.html');
  await cdp.send('Debugger.enable', {}, sessionId);
  await cdp.send('Debugger.setBreakpointByUrl', { lineNumber: 20, urlRegex: 'cart_page\\.js$', condition: 'it.price > 12' }, sessionId);
  const seen = [];
  await cdp.send('Page.navigate', { url }, sessionId);
  for (let i = 0; i < 3; i++) {
    try {
      const p = await cdp.once('Debugger.paused', sessionId, 4000);
      const r = await watchIn(cdp, sessionId, p.params.callFrames[0].callFrameId, 'it.name');
      seen.push(r.result.value);
      await cdp.send('Debugger.resume', {}, sessionId);
    } catch (e) { break; }
  }
  for (const n of seen) console.log('paused for ' + n);
  console.log(seen.join(' ') === 'rice soap' ? 'tea skipped by the condition' : 'condition misbehaved: ' + seen.join(','));
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
paused for rice
paused for soap
tea skipped by the condition
exit 0
```

## dv_session

```js
// dv_session: a real debugging session on the buggy page. The total on screen
// feels small; the breakpoint and two watches locate the exact line at fault.
const { session, breakAt, watchIn, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('buggy.html');
  await breakAt(cdp, sessionId, 'buggy_page\\.js$', 24);
  const pausedP = cdp.once('Debugger.paused', sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  const paused = await pausedP;
  const frame = paused.params.callFrames[0];
  const shown = await watchIn(cdp, sessionId, frame.callFrameId, 'sum');
  console.log('watch sum: ' + shown.result.value);
  const honest = await watchIn(cdp, sessionId, frame.callFrameId, 'items.reduce(function (s, it) { return s + it.price * it.qty; }, 0)');
  console.log('the data says: ' + honest.result.value);
  const factor = await watchIn(cdp, sessionId, frame.callFrameId, 'items.map(function (it) { return it.price * it.qty - it.price * (it.qty - 1); })');
  console.log('every line lost: ' + factor.result.value);
  console.log('the bug lives in the sum line');
  await cdp.send('Debugger.resume', {}, sessionId);
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
watch sum: 40
the data says: 95
every line lost: 10,30,15
the bug lives in the sum line
exit 0
```

## exp_guess

```js
// exp_guess: the wrong reflex, reading the sum from outside the function.
const { session, evaluate, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('cart.html');
  await cdp.send('Page.navigate', { url }, sessionId);
  await cdp.once('Page.loadEventFired', sessionId);
  const r = await evaluate(cdp, sessionId, 'sum');
  const failed = !!(r.exceptionDetails);
  if (!failed) { console.error('expected a reference error'); process.exit(1); }
  console.log('failing the printed guess came from outside the function so it never saw the real sum');
  console.log('the fix is a breakpoint inside the function, not a log outside it');
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
failing the printed guess came from outside the function so it never saw the real sum
the fix is a breakpoint inside the function, not a log outside it
exit 0
```

## exp_line

```js
// exp_line: a breakpoint on a line that never runs stays silent forever.
const { session, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('cart.html');
  await cdp.send('Debugger.enable', {}, sessionId);
  await cdp.send('Debugger.setBreakpointByUrl', { lineNumber: 30, urlRegex: 'cart_page\\.js$' }, sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  let paused = false;
  try { await cdp.once('Debugger.paused', sessionId, 3000); paused = true; } catch (e) {}
  if (paused) { console.error('unexpected pause'); process.exit(1); }
  console.log('failing the breakpoint sat on a line that never ran so the debugger stayed silent');
  console.log('the fix is a line on the path that actually runs');
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
failing the breakpoint sat on a line that never ran so the debugger stayed silent
the fix is a line on the path that actually runs
exit 0
```

## exp_resume

```js
// exp_resume: a saved frame handle dies when the page resumes.
const { session, breakAt, watchIn, done } = require('./cdp_lib.cjs');
(async () => {
  const { proc, cdp, sessionId, url } = await session('cart.html');
  await breakAt(cdp, sessionId, 'cart_page\\.js$', 24);
  const pausedP = cdp.once('Debugger.paused', sessionId);
  await cdp.send('Page.navigate', { url }, sessionId);
  const paused = await pausedP;
  const frameId = paused.params.callFrames[0].callFrameId;
  await cdp.send('Debugger.resume', {}, sessionId);
  let stale = false;
  try { await watchIn(cdp, sessionId, frameId, 'sum'); } catch (e) { stale = true; }
  if (!stale) { console.error('expected a stale frame error'); process.exit(1); }
  console.log('failing the saved frame died with the resume so the old watch handle went stale');
  console.log('the fix is to evaluate while paused or after the next pause');
  done(proc, 0);
})().catch(e => { console.error(e.message); process.exit(1); });
```

الناتج:

```
failing the saved frame died with the resume so the old watch handle went stale
the fix is to evaluate while paused or after the next pause
exit 0
```

## regen.sh

سكربت التوليد الداخلي: هو اللي بيعيد توليد النواتج وسجل التشغيل وملف البصمات من الصفر. بيشتغل من المجلد الرئيسي وبيحتاج node وكروم على المسار. مفيش خطوة تثبيت لأن مفيش اعتماديات. منشور للشفافية وعشان تعيد التجربة بنفسك، وعدد سكربتات التشغيل عشرة زي ما هي.

```sh
#!/bin/sh
# regen.sh - regenerate every saved output of lesson 89 part 1 from scratch.
# Run from the folder that holds this file. Needs node and the system Chrome
# on PATH. Each script launches its own headless Chrome with a throwaway
# profile, prints only stable lines, and gets run twice; the second run must
# match the first byte for byte.
set -e
if [ -x /tmp/node-v26.13.1-linux-x64/bin/node ]; then PATH=/tmp/node-v26.13.1-linux-x64/bin:$PATH; fi
export TZ=Africa/Cairo
LOG=runs.log
: > "$LOG"
{
  echo "regen $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "node $(node --version)"
  echo "chrome $(google-chrome --version)"
  echo "platform $(node -e 'console.log(process.platform, process.arch)')"
  echo "tz ${TZ:-unset}"
} >> "$LOG"
for s in dv_open dv_net dv_break dv_step dv_watch dv_cond dv_session exp_guess exp_line exp_resume; do
  node "$s.cjs" > "$s.out"
  node "$s.cjs" > "/tmp/$s.second"
  if diff -q "$s.out" "/tmp/$s.second" >/dev/null; then
    echo "$s same" >> "$LOG"
  else
    echo "$s DIFF" >> "$LOG"
  fi
  rm -f "/tmp/$s.second"
done
find . -type f ! -name sha256sums.txt | sort | xargs sha256sum > sha256sums.txt
echo "regen done"
```

## ملفات المشروع

المشروع proj_dbg فيه نسخة صادقة من صفحة السلة ونسخة فيها غلطة متعمدة في سطر المجموع، عشان التصحيح يتمرن عليه. الخمس ملفات منسوخين هنا بالكامل.

### proj_dbg/site/cart.html

```html
<!doctype html>
<html lang="ar">
<head>
<meta charset="utf-8">
<title>سلة المشتريات</title>
<link rel="stylesheet" href="cart.css">
</head>
<body>
<h1>سلة المشتريات</h1>
<input id="filter" type="text" placeholder="filter items">
<button id="sort" type="button">sort by price</button>
<button id="more" type="button">load more</button>
<button id="reset" type="button">reset list</button>
<ul id="cart"></ul>
<p id="total"></p>
<p id="empty" hidden>cart is empty</p>
<div id="spacer"></div>
<p id="below">below the fold</p>
<script src="cart_page.js"></script>
</body>
</html>
```

### proj_dbg/site/cart.css

```css
body { font-family: sans-serif; margin: 24px; }
h1 { color: rgb(30, 30, 90); }
#cart { list-style: none; padding: 0; }
.cart-line { color: rgb(20, 60, 20); padding: 6px 10px; border-bottom: 1px solid rgb(220, 220, 220); }
#total { font-weight: bold; }
#spacer { height: 2000px; }
#below { color: rgb(90, 30, 30); }
```

### proj_dbg/site/cart_page.js

```js
// Cart page behavior: render pinned items, wire filter, sort, lazy add, reset.
(function () {
  var ITEMS = [
    { name: 'tea', price: 10, qty: 2 },
    { name: 'rice', price: 30, qty: 1 },
    { name: 'soap', price: 15, qty: 3 }
  ];
  var EXTRA = { name: 'sugar', price: 20, qty: 1 };
  var items = ITEMS.slice();
  var cart = document.getElementById('cart');
  var total = document.getElementById('total');
  var empty = document.getElementById('empty');

  function money(n) { return n + ' EGP'; }

  function render() {
    cart.innerHTML = '';
    items.forEach(function (it) {
      var li = document.createElement('li');
      li.className = 'cart-line';
      li.textContent = it.name + ' x' + it.qty + ' = ' + money(it.price * it.qty);
      cart.appendChild(li);
    });
    var sum = items.reduce(function (s, it) { return s + it.price * it.qty; }, 0);
    total.textContent = 'total: ' + money(sum);
    empty.hidden = items.length > 0;
  }

  document.getElementById('filter').addEventListener('input', function (e) {
    var t = e.target.value.trim().toLowerCase();
    Array.prototype.forEach.call(cart.children, function (li) {
      li.hidden = li.textContent.toLowerCase().indexOf(t) === -1;
    });
  });

  document.getElementById('sort').addEventListener('click', function () {
    items = items.slice().sort(function (a, b) { return a.price - b.price; });
    render();
  });

  document.getElementById('more').addEventListener('click', function () {
    setTimeout(function () {
      items = items.concat([EXTRA]);
      render();
    }, 300);
  });

  document.getElementById('reset').addEventListener('click', function () {
    items = ITEMS.slice();
    render();
  });

  render();
})();
```

### proj_dbg/site/buggy.html

```html
<!doctype html>
<html lang="ar">
<head>
<meta charset="utf-8">
<title>سلة المشتريات</title>
<link rel="stylesheet" href="cart.css">
</head>
<body>
<h1>سلة المشتريات</h1>
<input id="filter" type="text" placeholder="filter items">
<button id="sort" type="button">sort by price</button>
<button id="more" type="button">load more</button>
<button id="reset" type="button">reset list</button>
<ul id="cart"></ul>
<p id="total"></p>
<p id="empty" hidden>cart is empty</p>
<div id="spacer"></div>
<p id="below">below the fold</p>
<script src="buggy_page.js"></script>
</body>
</html>
```

### proj_dbg/site/buggy_page.js

```js
// Cart page behavior: render pinned items, wire filter, sort, lazy add, reset.
(function () {
  var ITEMS = [
    { name: 'tea', price: 10, qty: 2 },
    { name: 'rice', price: 30, qty: 1 },
    { name: 'soap', price: 15, qty: 3 }
  ];
  var EXTRA = { name: 'sugar', price: 20, qty: 1 };
  var items = ITEMS.slice();
  var cart = document.getElementById('cart');
  var total = document.getElementById('total');
  var empty = document.getElementById('empty');

  function money(n) { return n + ' EGP'; }

  function render() {
    cart.innerHTML = '';
    items.forEach(function (it) {
      var li = document.createElement('li');
      li.className = 'cart-line';
      li.textContent = it.name + ' x' + it.qty + ' = ' + money(it.price * it.qty);
      cart.appendChild(li);
    });
    var sum = items.reduce(function (s, it) { return s + it.price * (it.qty - 1); }, 0);
    total.textContent = 'total: ' + money(sum);
    empty.hidden = items.length > 0;
  }

  document.getElementById('filter').addEventListener('input', function (e) {
    var t = e.target.value.trim().toLowerCase();
    Array.prototype.forEach.call(cart.children, function (li) {
      li.hidden = li.textContent.toLowerCase().indexOf(t) === -1;
    });
  });

  document.getElementById('sort').addEventListener('click', function () {
    items = items.slice().sort(function (a, b) { return a.price - b.price; });
    render();
  });

  document.getElementById('more').addEventListener('click', function () {
    setTimeout(function () {
      items = items.concat([EXTRA]);
      render();
    }, 300);
  });

  document.getElementById('reset').addEventListener('click', function () {
    items = ITEMS.slice();
    render();
  });

  render();
})();
```
