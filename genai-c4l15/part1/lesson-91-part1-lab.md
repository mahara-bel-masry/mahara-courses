# الدرس ٩١ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء الأول من الدرس مع الناتج بتاعه زي ما طلع من التشغيل.

كل الملفات اتشغّلت على node نسخة v26.13.1 من غير متصفح ولا مكتبات خارجية، على Linux معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. المشروع proj_web متسلم كامل زي ما هو: مفيش خطوة تثبيت لأن مفيش اعتماديات أصلًا. اللوجات التلاتة متلتقطة من كراشات حقيقية لكود المحل، ومساراتها متوحدة لاسم ثابت app عشان إعادة الالتقاط تطلع نفس البايتات، وcap_traces بيعيد الالتقاط من الصفر ويطابق المحفوظ. كل سكربت من التمنية اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور التمنية same متسجلة في runs.log. سبع سكربتات بتقرا المشروع واللوجات من غير ما تلمسهم، والأصل متلمسش، وسكربت التقاط cap_traces بيكتب اللوجات التلاتة من وقعات حقيقية بنفس البايتات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله.

عدد ملفات التشغيل: التقاط التريسات (cap_traces) وقراية الهيدر (tr_head) وقراية الفريم الأول (tr_frame) وتخطي فريمات المكتبة (tr_app) ومشي سلسلة السبب (tr_chain) وتلات تجارب مسجلة (exp_msg وexp_top وexp_root)، ولكل واحد ملف ناتج بنفس الاسم. المجلد كله فيه تسعة وعشرين ملف، وملف البصمات فيه تمنية وعشرين سطر (كل الملفات ما عدا نفسه). المكتبة المشتركة trace_lib.cjs مش ملف تشغيل لوحدها. كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا sha256sums.txt لأنه قايمته بتتقال.

## runs.log

```
regen 2026-12-03T02:00:17Z
node v26.13.1
platform linux x64
tz Africa/Cairo
cap_traces same
tr_head same
tr_frame same
tr_app same
tr_chain same
exp_msg same
exp_top same
exp_root same
```

## trace_lib

```js
// trace_lib.cjs - shared helpers to read saved production stack traces.
const fs = require('fs');
function readLog(name) {
  return fs.readFileSync(__dirname + '/logs/' + name + '.log', 'utf8');
}
function headerOf(log) {
  const line = log.split('\n').find(l => /^(Error|TypeError|ReferenceError|RangeError|SyntaxError)/.test(l));
  const m = line.match(/^(\w+)(?:\s\[(\w+)\])?:\s*(.*)$/);
  return { type: m[1], code: m[2] || '', message: m[3], line };
}
function framesOf(log) {
  return log.split('\n').filter(l => /^    at /.test(l)).map(l => {
    const clean = l.replace(/ \{$/, '');
    const m = clean.match(/^    at (.*?) \((.+):(\d+):(\d+)\)$/) || clean.match(/^    at (.+):(\d+):(\d+)$/);
    if (!m) throw new Error('unparsed frame: ' + l);
    if (m.length === 5) return { fn: m[1], file: m[2], line: +m[3], col: +m[4] };
    return { fn: '', file: m[1], line: +m[2], col: +m[3] };
  });
}
function appFrames(frames) {
  return frames.filter(f => !f.file.startsWith('node:'));
}
function sourceLine(file, line) {
  const real = file.split('app').join(__dirname);
  return fs.readFileSync(real, 'utf8').split('\n')[line - 1];
}
function chainOf(log) {
  const parts = log.split(/^\s*\[cause\]: /m);
  return parts.length;
}
module.exports = { readLog, headerOf, framesOf, appFrames, sourceLine, chainOf };
```

## cap_traces

```js
// cap_traces.cjs - re-capture the three saved production traces from real
// crashes of the shipped shop code, with absolute paths normalized to app/.
const { spawnSync } = require('child_process');
const fs = require('fs');
const ROOT = __dirname;
for (const [entry, log] of [['crash_a', 'err_a'], ['crash_b', 'err_b'], ['crash_c', 'err_c']]) {
  const r = spawnSync(process.execPath, [ROOT + '/proj_web/' + entry + '.js'], { cwd: ROOT, encoding: 'utf8' });
  if (r.status === 0) throw new Error(entry + ' did not crash');
  const norm = r.stderr.split(ROOT).join('app');
  fs.writeFileSync(ROOT + '/logs/' + log + '.log', norm);
}
console.log('exit 0');
```

الناتج:

```
exit 0
```

## tr_head

```js
// tr_head.cjs - the header of a saved trace carries the type and the message.
// Every line prints only after what it describes was really read from the log.
const { readLog, headerOf } = require('./trace_lib.cjs');
const h = headerOf(readLog('err_a'));
if (h.type === 'TypeError') console.log('the saved trace opened with the error type and message');
else throw new Error('header type was not the saved one');
if (/Cannot read properties of undefined/.test(h.message) && /price/.test(h.message)) console.log('the message named the missing property before any frame');
else throw new Error('header message was not the saved one');
console.log('exit 0');
```

الناتج:

```
the saved trace opened with the error type and message
the message named the missing property before any frame
exit 0
```

## tr_frame

```js
// tr_frame.cjs - the first frame points inside the shop code at a real line.
// Every line prints only after what it describes was really read from the log.
const { readLog, framesOf, sourceLine } = require('./trace_lib.cjs');
const frames = framesOf(readLog('err_a'));
const first = frames[0];
if (first.file === 'app/proj_web/pay.js' && first.fn === 'charge') console.log('the first frame pointed inside the shop code');
else throw new Error('first frame was not the saved one');
if (sourceLine(first.file, first.line).includes('it.price')) console.log('the pointed line really holds the crashing expression');
else throw new Error('the pointed line did not hold the expression');
console.log('exit 0');
```

الناتج:

```
the first frame pointed inside the shop code
the pointed line really holds the crashing expression
exit 0
```

## tr_app

```js
// tr_app.cjs - library frames sit on top; the first shop frame names the timer.
// Every line prints only after what it describes was really read from the log.
const { readLog, framesOf, appFrames, sourceLine } = require('./trace_lib.cjs');
const frames = framesOf(readLog('err_b'));
const app = appFrames(frames);
if (frames[0].file.startsWith('node:internal') && app[0].file === 'app/proj_web/report.js') console.log('the top frames belonged to the library not the shop');
else throw new Error('the frame order was not the saved one');
if (app[0].fn === 'Timeout._onTimeout' && sourceLine(app[0].file, app[0].line).includes('new URL')) console.log('the first shop frame sat under a timer callback name');
else throw new Error('the first shop frame was not the saved one');
console.log('exit 0');
```

الناتج:

```
the top frames belonged to the library not the shop
the first shop frame sat under a timer callback name
exit 0
```

## tr_chain

```js
// tr_chain.cjs - the top message names the failure; the cause names the root.
// Every line prints only after what it describes was really read from the log.
const { readLog, headerOf } = require('./trace_lib.cjs');
const log = readLog('err_c');
const top = headerOf(log);
if (top.message === 'shipping failed for the fragile order') console.log('the top message named the failure not the cause');
else throw new Error('top message was not the saved one');
const parts = log.split(/^\s*\[cause\]: /m);
const root = headerOf(parts[1] || '');
if (parts.length === 2 && /ENOENT/.test(root.message)) console.log('the root cause waited at the bottom of the chain');
else throw new Error('the chain was not the saved one');
console.log('exit 0');
```

الناتج:

```
the top message named the failure not the cause
the root cause waited at the bottom of the chain
exit 0
```

## exp_msg

```js
// exp_msg.cjs - naming the culprit from the header message alone fails;
// the frames carry the place. Lines print only when the failure is real.
const { readLog, headerOf, framesOf } = require('./trace_lib.cjs');
const log = readLog('err_a');
const h = headerOf(log);
const messageNamesFile = /proj_web|\.js/.test(h.message);
if (!messageNamesFile) console.log('failing the message alone never named the file that owns the bug');
else throw new Error('the message unexpectedly named a file');
const first = framesOf(log)[0];
if (first.file === 'app/proj_web/pay.js') console.log('the fix is reading the first frame for the place, not the message');
else throw new Error('first frame was not the saved one');
console.log('exit 0');
```

الناتج:

```
failing the message alone never named the file that owns the bug
the fix is reading the first frame for the place, not the message
exit 0
```

## exp_top

```js
// exp_top.cjs - the top frame of an async library error is library code no
// shop edit can reach; the first shop frame is where reading starts.
const { readLog, framesOf, appFrames } = require('./trace_lib.cjs');
const frames = framesOf(readLog('err_b'));
const app = appFrames(frames);
if (frames[0].file.startsWith('node:internal') && frames[0].fn === 'new URL') console.log('failing the top frame was library code that no shop edit can reach');
else throw new Error('top frame was not the saved one');
if (app[0].file === 'app/proj_web/report.js') console.log('the fix is skipping library frames to the first shop frame');
else throw new Error('first shop frame was not the saved one');
console.log('exit 0');
```

الناتج:

```
failing the top frame was library code that no shop edit can reach
the fix is skipping library frames to the first shop frame
exit 0
```

## exp_root

```js
// exp_root.cjs - the top message of a chained error names the failure, and
// answering from it alone misses the root cause at the bottom.
const { readLog, headerOf } = require('./trace_lib.cjs');
const log = readLog('err_c');
const top = headerOf(log);
const parts = log.split(/^\s*\[cause\]: /m);
const root = headerOf(parts[1] || '');
if (!/ENOENT/.test(top.message) && /shipping failed/.test(top.message)) console.log('failing the top message blamed shipping while the root cause hid below');
else throw new Error('top message was not the saved one');
if (parts.length === 2 && /ENOENT/.test(root.message) && /fragile/.test(root.message)) console.log('the fix is walking the cause chain to the bottom message');
else throw new Error('the chain was not the saved one');
console.log('exit 0');
```

الناتج:

```
failing the top message blamed shipping while the root cause hid below
the fix is walking the cause chain to the bottom message
exit 0
```

## regen.sh

سكربت التوليد الداخلي: هو اللي بيعيد توليد اللوجات والنواتج وسجل التشغيل وملف البصمات من الصفر. بيشتغل من المجلد الرئيسي وبيحتاج node على المسار. مفيش خطوة تثبيت لأن مفيش اعتماديات. منشور للشفافية وعشان تعيد التجربة بنفسك، وعدد سكربتات التشغيل تمنية زي ما هي.

```sh
#!/bin/sh
# regen.sh - regenerate every saved output of lesson 91 part 1 from scratch.
# Run from the folder that holds this file. Needs node on PATH. The three
# traces are re-captured from real crashes of the shipped shop code, then
# every reading script runs twice; the second run must match the first byte
# for byte.
set -e
if [ -x /tmp/node-v26.13.1-linux-x64/bin/node ]; then PATH=/tmp/node-v26.13.1-linux-x64/bin:$PATH; fi
export TZ=Africa/Cairo
node cap_traces.cjs > cap_traces.out
node cap_traces.cjs > /tmp/cap_traces.second
if diff -q cap_traces.out /tmp/cap_traces.second >/dev/null; then
  echo "cap_traces same"
else
  echo "cap_traces DIFF"
fi
rm -f /tmp/cap_traces.second
for s in tr_head tr_frame tr_app tr_chain exp_msg exp_top exp_root; do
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

## ملفات المشروع واللوجات

المشروع proj_web فيه متجر التدريب: pay.js بيحاسب على السلة، وreport.js بيبني تقرير على مؤقت، وship.js بيشحن الطلبات، وcrash_a وcrash_b وcrash_c برامج الكراشات التلاتة اللي اللوجات اتلتقطت منها. الست ملفات واللوجات التلاتة منسوخين هنا بالكامل.

### proj_web/pay.js

```js
// pay.js - totals a paid cart for the shop server.
function charge(items) {
  let sum = 0;
  for (const it of items) sum += it.price * it.qty;
  return sum;
}
module.exports = { charge };
```

### proj_web/report.js

```js
// report.js - schedules an async report upload for the shop server.
function schedule(endpoint) {
  setTimeout(() => {
    const url = new URL(endpoint);
    console.log('posting to ' + url.host);
  }, 10);
}
module.exports = { schedule };
```

### proj_web/ship.js

```js
// ship.js - loads the label template for an order before shipping it.
const fs = require('fs');
function ship(order) {
  try {
    return fs.readFileSync('./labels/' + order.kind + '.txt', 'utf8');
  } catch (err) {
    throw new Error('shipping failed for the ' + order.kind + ' order', { cause: err });
  }
}
module.exports = { ship };
```

### proj_web/crash_a.js

```js
// crash_a.js - the production run that produced logs/err_a.log.
const { charge } = require('./pay');
charge([{ price: 10, qty: 2 }, undefined]);
```

### proj_web/crash_b.js

```js
// crash_b.js - the production run that produced logs/err_b.log.
const { schedule } = require('./report');
schedule('not a url');
setTimeout(() => {}, 50);
```

### proj_web/crash_c.js

```js
// crash_c.js - the production run that produced logs/err_c.log.
const { ship } = require('./ship');
ship({ kind: 'fragile' });
```

### logs/err_a.log

```
app/proj_web/pay.js:4
  for (const it of items) sum += it.price * it.qty;
                                    ^

TypeError: Cannot read properties of undefined (reading 'price')
    at charge (app/proj_web/pay.js:4:37)
    at Object.<anonymous> (app/proj_web/crash_a.js:3:1)
    at Module._compile (node:internal/modules/cjs/loader:1968:14)
    at Object..js (node:internal/modules/cjs/loader:2108:10)
    at Module.load (node:internal/modules/cjs/loader:1690:32)
    at Module._load (node:internal/modules/cjs/loader:1480:12)
    at wrapModuleLoad (node:internal/modules/cjs/loader:261:19)
    at Module.executeUserEntryPoint [as runMain] (node:internal/modules/run_main:171:5)
    at node:internal/main/run_main_module:33:47

Node.js v26.13.1
```

### logs/err_b.log

```
node:internal/url:911
      href = bindingUrl.parse(input, base, true);
                        ^

TypeError: Invalid URL
    at new URL (node:internal/url:911:25)
    at Timeout._onTimeout (app/proj_web/report.js:4:17)
    at listOnTimeout (node:internal/timers:685:17)
    at process.processTimers (node:internal/timers:618:7) {
  code: 'ERR_INVALID_URL',
  input: 'not a url'
}

Node.js v26.13.1
```

### logs/err_c.log

```
app/proj_web/ship.js:7
    throw new Error('shipping failed for the ' + order.kind + ' order', { cause: err });
    ^

Error: shipping failed for the fragile order
    at ship (app/proj_web/ship.js:7:11)
    at Object.<anonymous> (app/proj_web/crash_c.js:3:1)
    ... 6 lines matching cause stack trace ...
    at node:internal/main/run_main_module:33:47 {
  [cause]: Error: ENOENT: no such file or directory, open './labels/fragile.txt'
      at Object.readFileSync (node:fs:624:20)
      at ship (app/proj_web/ship.js:5:15)
      at Object.<anonymous> (app/proj_web/crash_c.js:3:1)
      at Module._compile (node:internal/modules/cjs/loader:1968:14)
      at Object..js (node:internal/modules/cjs/loader:2108:10)
      at Module.load (node:internal/modules/cjs/loader:1690:32)
      at Module._load (node:internal/modules/cjs/loader:1480:12)
      at wrapModuleLoad (node:internal/modules/cjs/loader:261:19)
      at Module.executeUserEntryPoint [as runMain] (node:internal/modules/run_main:171:5)
      at node:internal/main/run_main_module:33:47 {
    errno: -2,
    code: 'ENOENT',
    syscall: 'open',
    path: './labels/fragile.txt'
  }
}

Node.js v26.13.1
```
