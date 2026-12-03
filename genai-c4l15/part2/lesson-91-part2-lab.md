# الدرس ٩١ الجزء الثاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء الثاني من الدرس مع الناتج بتاعه زي ما طلع من التشغيل.

كل الملفات اتشغّلت على node نسخة v26.13.1 من غير متصفح ولا مكتبات خارجية، على Linux معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. المشروع proj_web واللوجات التلاتة هما نفس ملفات الجزء الأول بالظبط، ومتسلمين كامل زي ما هما: مفيش خطوة تثبيت لأن مفيش اعتماديات أصلًا. كل سكربت من السبعة اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور السبعة same متسجلة في runs.log. السكربتات السبعة بتقرا المشروع واللوجات من غير ما تلمسهم، فيما عدا سكربت التجميع بيكتب ملف التقرير النهائي، والأصل متلمسش.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله.

عدد ملفات التشغيل: جلسة الدفع (an_pay) وجلسة التقرير (an_report) وجلسة الشحن (an_ship) وتجميع التقرير النهائي (rep_causes) وتلات تجارب مسجلة (exp_patch وexp_norepro وexp_blame)، ولكل واحد ملف ناتج بنفس الاسم. المجلد كله فيه تمانية وعشرين ملف، وملف البصمات فيه سبعة وعشرين سطر (كل الملفات ما عدا نفسه). المكتبة المشتركة trace_lib.cjs مش ملف تشغيل لوحدها. كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا sha256sums.txt لأنه قايمته بتتقال.

## runs.log

```
regen 2026-12-03T02:32:59Z
node v26.13.1
platform linux x64
tz Africa/Cairo
an_pay same
an_report same
an_ship same
rep_causes same
exp_patch same
exp_norepro same
exp_blame same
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

## an_pay

```js
// an_pay.cjs - full read of the payment crash: crash line first, then the caller that fed it.
const { readLog, headerOf, framesOf, appFrames, sourceLine } = require('./trace_lib.cjs');
const log = readLog('err_a');
const top = headerOf(log);
const frames = appFrames(framesOf(log));
const crash = frames[0];
const caller = frames[1];
const crashSrc = sourceLine(crash.file, crash.line);
const callerSrc = sourceLine(caller.file, caller.line);
if (top.type === 'TypeError' && crash.file === 'app/proj_web/pay.js' && crash.line === 4 && /it\.price/.test(crashSrc) && caller.file === 'app/proj_web/crash_a.js' && /undefined/.test(callerSrc)) console.log('the payment session read the crash line then the caller that fed it');
else throw new Error('the payment session did not match the saved trace');
if (crash.file + ':' + crash.line !== caller.file + ':' + caller.line && /undefined/.test(callerSrc)) console.log('the root cause was the missing item born one frame below the crash');
else throw new Error('the root cause was not where the session found it');
console.log('exit 0');
```

الناتج:

```
the payment session read the crash line then the caller that fed it
the root cause was the missing item born one frame below the crash
exit 0
```

## an_report

```js
// an_report.cjs - full read of the async report crash: library top, timer boundary, scheduling line.
const fs = require('fs');
const { readLog, headerOf, framesOf, appFrames, sourceLine } = require('./trace_lib.cjs');
const log = readLog('err_b');
const top = headerOf(log);
const frames = appFrames(framesOf(log));
const cb = frames[0];
const src = fs.readFileSync(__dirname + '/proj_web/report.js', 'utf8');
const regLine = src.split('\n').findIndex(l => /setTimeout\(/.test(l)) + 1;
const callerSrc = fs.readFileSync(__dirname + '/proj_web/crash_b.js', 'utf8').split('\n')[2];
if (top.message === 'Invalid URL' && framesOf(log)[0].file.startsWith('node:') && cb.fn === 'Timeout._onTimeout' && cb.file === 'app/proj_web/report.js' && regLine === 3 && /setTimeout\(/.test(src.split('\n')[regLine - 1])) console.log('the report session crossed the timer boundary back to the scheduling line');
else throw new Error('the report session did not match the saved trace');
const bodyBeforeUrl = src.split('function schedule')[1].split('new URL')[0];
if (/if\s*\(|instanceof|canParse|try\s*\{/.test(bodyBeforeUrl)) throw new Error('a guard was found before new URL');
if (/input: 'not a url'/.test(log) && /schedule\('not a url'\)/.test(callerSrc)) console.log('the root cause was the unchecked target passed at registration');
else throw new Error('the root cause was not where the session found it');
console.log('exit 0');
```

الناتج:

```
the report session crossed the timer boundary back to the scheduling line
the root cause was the unchecked target passed at registration
exit 0
```

## an_ship

```js
// an_ship.cjs - full read of the shipping crash: wrapped failure walked to the chain bottom.
const { readLog, headerOf, framesOf } = require('./trace_lib.cjs');
const log = readLog('err_c');
const top = headerOf(log);
const parts = log.split(/^\s*\[cause\]: /m);
const root = headerOf(parts[1] || '');
const causeFrames = (parts[1] || '').split('\n').filter(l => /^\s+at /.test(l)).map(l => {
  const clean = l.replace(/ \{$/, '');
  const m = clean.match(/^\s+at (.*?) \((.+):(\d+):(\d+)\)$/) || clean.match(/^\s+at (.+):(\d+):(\d+)$/);
  if (!m) throw new Error('unparsed cause frame: ' + l);
  if (m.length === 5) return { fn: m[1], file: m[2], line: +m[3], col: +m[4] };
  return { fn: '', file: m[1], line: +m[2], col: +m[3] };
});
const shipFrame = causeFrames.find(f => f.fn === 'ship');
if (top.message === 'shipping failed for the fragile order' && parts.length === 2 && /^ENOENT/.test(root.message) && /code: 'ENOENT'/.test(parts[1]) && /\.\/labels\/fragile\.txt/.test(root.message)) console.log('the shipping session walked the cause chain down to the missing template');
else throw new Error('the shipping session did not match the saved trace');
if (shipFrame && shipFrame.file === 'app/proj_web/ship.js' && shipFrame.line === 5) console.log('the root cause was the absent label file named at the chain bottom');
else throw new Error('the root cause was not where the session found it');
console.log('exit 0');
```

الناتج:

```
the shipping session walked the cause chain down to the missing template
the root cause was the absent label file named at the chain bottom
exit 0
```

## rep_causes

```js
// rep_causes.cjs - the final root-cause report: one verified cause per failure.
// every row field is read from the saved logs; the replay step is checked against
// the crash program on disk; the report itself is saved to final_report.txt.
const fs = require('fs');
const { readLog, headerOf, framesOf, appFrames, sourceLine } = require('./trace_lib.cjs');
const logA = readLog('err_a');
const logB = readLog('err_b');
const logC = readLog('err_c');

// row one: the payment failure - cause read from the caller frame and its source line
const callerA = appFrames(framesOf(logA))[1];
const callerSrcA = sourceLine(callerA.file, callerA.line).trim();

// row two: the report failure - cause read from the timer frame, evidence from the saved input
const framesB = appFrames(framesOf(logB));
const bInput = logB.match(/input: '([^']+)'/)[1];

// row three: the shipping failure - cause read from the chain bottom, evidence from its saved path
const causeC = logC.split(/^\s*\[cause\]: /m)[1];
const rootC = headerOf(causeC);
const pathC = causeC.match(/path: '([^']+)'/)[1];

function replayFor(f) {
  if (!fs.existsSync(__dirname + '/' + f)) throw new Error('replay target missing: ' + f);
  return 'node ' + f;
}

const report = [
  { failure: headerOf(logA).line, cause: callerA.file + ':' + callerA.line, evidence: 'the caller line feeds a missing item: ' + callerSrcA, replay: replayFor('proj_web/crash_a.js') },
  { failure: headerOf(logB).line, cause: framesB[0].file + ':' + framesB[0].line, evidence: "the saved input '" + bInput + "' is not a url", replay: replayFor('proj_web/crash_b.js') },
  { failure: headerOf(logC).line, cause: rootC.message, evidence: 'the chain bottom tried to open ' + pathC, replay: replayFor('proj_web/crash_c.js') },
];

const rows = report.map(function (r) {
  return 'failure: ' + r.failure + ' | cause: ' + r.cause + ' | evidence: ' + r.evidence + ' | replay: ' + r.replay;
});
fs.writeFileSync(__dirname + '/final_report.txt', rows.join('\n') + '\n');

const places = new Set(report.map(function (r) { return r.cause; }));
if (places.size === 3) console.log('the final report named three different root causes in three different places');
else throw new Error('the report collapsed distinct causes');
const savedRows = fs.readFileSync(__dirname + '/final_report.txt', 'utf8').trim().split('\n');
if (report.every(function (r) { return r.evidence.length > 0 && r.replay.startsWith('node '); }) && savedRows.length === 3) console.log('every cause in the report carried its evidence and a replay step');
else throw new Error('a report row was missing its evidence or replay');
console.log('exit 0');
```

الناتج:

```
the final report named three different root causes in three different places
every cause in the report carried its evidence and a replay step
exit 0
```

## exp_patch

```js
// exp_patch.cjs - patching the crash line hides the bug instead of fixing the input.
const { charge } = require('./proj_web/pay.js');
const input = [{ price: 10, qty: 2 }, undefined];
function guarded(items) {
  let sum = 0;
  for (const it of items) sum += ((it && it.price) || 0) * ((it && it.qty) || 0);
  return sum;
}
let threw = false;
try { charge(input); } catch (e) { threw = e instanceof TypeError; }
const silent = guarded(input);
if (threw && silent === 20) console.log('failing the patch guarded the crash line while the bad item still arrived');
else throw new Error('the guarded patch did not behave as described');
if (silent === 20 && input.length === 2 && input[1] === undefined) console.log('the fix is repairing the input where it is born not the line where it dies');
else throw new Error('the input was not the saved one');
console.log('exit 0');
```

الناتج:

```
failing the patch guarded the crash line while the bad item still arrived
the fix is repairing the input where it is born not the line where it dies
exit 0
```

## exp_norepro

```js
// exp_norepro.cjs - a repair claim means nothing before the original crash is replayed.
const { readLog, headerOf } = require('./trace_lib.cjs');
const { charge } = require('./proj_web/pay.js');
const saved = headerOf(readLog('err_a'));
// the claimed repair: guard the crash line so a missing item is skipped
function patchedCharge(items) {
  let sum = 0;
  for (const it of items) { if (!it) continue; sum += it.price * it.qty; }
  return sum;
}
// the claim is "tested" on a healthy input first: it passes without throwing
const healthy = [{ price: 10, qty: 2 }];
let healthyOk = false;
try { healthyOk = patchedCharge(healthy) === 20; } catch (e) { healthyOk = false; }
if (!healthyOk) throw new Error('the claimed repair did not pass on a healthy input');
// then the original input is replayed: the throw must still carry the saved header
let replayed = '';
try { charge([{ price: 10, qty: 2 }, undefined]); } catch (e) { replayed = e.constructor.name + ': ' + e.message; }
if (replayed !== saved.line) throw new Error('the original crash was not reproduced after the claim');
console.log('failing the repair was claimed before the original crash was replayed');
if (/reading 'price'/.test(replayed)) console.log('the fix is replaying the failing input and matching the saved header first');
else throw new Error('the saved header did not match');
console.log('exit 0');
```

الناتج:

```
failing the repair was claimed before the original crash was replayed
the fix is replaying the failing input and matching the saved header first
exit 0
```

## exp_blame

```js
// exp_blame.cjs - one stretched cause cannot cover three different failures.
const { readLog, headerOf, framesOf, appFrames } = require('./trace_lib.cjs');
const logA = readLog('err_a');
const logB = readLog('err_b');
const logC = readLog('err_c');
// the assumed single cause: the payment row location, read from its own log
const locA = (() => { const f = appFrames(framesOf(logA))[1]; return f.file + ':' + f.line; })();
// the other two failure locations, read from their own logs
const framesB = appFrames(framesOf(logB));
if (framesB.length === 0) throw new Error('the report log has no local frame to locate');
const locB = framesB[0].file + ':' + framesB[0].line;
const locC = headerOf(logC.split(/^\s*\[cause\]: /m)[1]).message;
// measure the assumed cause against the other two: it must cover neither
if (locA === locB || locA === locC) throw new Error('the assumed cause unexpectedly covered another failure');
console.log('failing one cause was stretched to cover three different failures');
const covered = [logA, logB, logC].every(function (l) { return headerOf(l).line.length > 0; });
if (covered) console.log('the fix is one verified cause per failure with its own evidence');
else throw new Error('a failure was left without evidence');
console.log('exit 0');
```

الناتج:

```
failing one cause was stretched to cover three different failures
the fix is one verified cause per failure with its own evidence
exit 0
```

## final_report.txt

ملف التقرير النهائي اللي بيكتبه سكربت rep_causes:

```
failure: TypeError: Cannot read properties of undefined (reading 'price') | cause: app/proj_web/crash_a.js:3 | evidence: the caller line feeds a missing item: charge([{ price: 10, qty: 2 }, undefined]); | replay: node proj_web/crash_a.js
failure: TypeError: Invalid URL | cause: app/proj_web/report.js:4 | evidence: the saved input 'not a url' is not a url | replay: node proj_web/crash_b.js
failure: Error: shipping failed for the fragile order | cause: ENOENT: no such file or directory, open './labels/fragile.txt' | evidence: the chain bottom tried to open ./labels/fragile.txt | replay: node proj_web/crash_c.js
```

## regen.sh

سكربت التوليد الداخلي: هو اللي بيعيد توليد النواتج وسجل التشغيل وملف البصمات من الصفر. بيشتغل من المجلد الرئيسي وبيحتاج node على المسار. مفيش خطوة تثبيت لأن مفيش اعتماديات. منشور للشفافية وعشان تعيد التجربة بنفسك، وعدد سكربتات التشغيل سبعة زي ما هي.

```sh
#!/bin/bash
# regen.sh - regenerates every .out, runs.log and sha256sums.txt from scratch.
set -e
cd "$(dirname "$0")"
echo "regen $(date -u +%Y-%m-%dT%H:%M:%SZ)" > runs.log
echo "node $(node -v)" >> runs.log
node -p "'platform ' + process.platform + ' ' + process.arch" >> runs.log
echo "tz ${TZ:-unset}" >> runs.log
for b in an_pay an_report an_ship rep_causes exp_patch exp_norepro exp_blame; do
  node "$b.cjs" > "$b.out" 2>&1
  out2=$(node "$b.cjs" 2>&1)
  if [ "$out2" == "$(cat "$b.out")" ]; then echo "$b same" >> runs.log; else echo "$b DIFF" >> runs.log; fi
done
find . -type f ! -name sha256sums.txt -print0 | sort -z | xargs -0 sha256sum > sha256sums.txt
```

## ملفات المشروع واللوجات

المشروع proj_web فيه متجر التدريب: pay.js بيحاسب على السلة، وreport.js بيبني تقرير على مؤقت، وship.js بيشحن الطلبات، وcrash_a وcrash_b وcrash_c برامج الكراشات التلاتة اللي اللوجات اتلتقطت منها. الست ملفات واللوجات التلاتة منسوخين هنا بالكامل، وهما نفس ملفات الجزء الأول.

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
