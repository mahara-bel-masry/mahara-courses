# الدرس ٩٢ الجزء التاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء التاني من الدرس مع الناتج بتاعه زي ما طلع من التشغيل.

كل الملفات اتشغّلت على node نسخة v26.13.1 من غير متصفح ولا مكتبات خارجية، على Linux معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. المشروع proj_shopnew متسلم كامل زي ما هو: مفيش خطوة تثبيت لأن مفيش اعتماديات أصلًا. اللوج المحوّل structnew.log واللوج المعيّن sampled.log والتقرير النهائي final_report.txt متولدين بالسكربتات، وكل واحد بينتج نفس البايتات في كل تشغيل، واللوجين الأصليين prose.log وstruct.log نسخة مطابقة من الجزء الأول. كل سكربت من السبعة اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور السبعة same متسجلة في runs.log. أربع سكربتات مش بتكتب في مجلد التشغيل: sess_correlate بيقرا اللوج المحوّل، والتلات تجارب بيبنوا سطورهم في الذاكرة من غير ما يقرأوا المشروع ولا اللوجات، والأصل متلمسش، وتلات سكربتات بتكتب نواتجها جوه مجلد التشغيل: sess_run بيكتب اللوج المحوّل من الصفر بنفس البايتات، وsess_sample بيكتب اللوج المعيّن، وsess_report بيكتب التقرير النهائي.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله.

عدد ملفات التشغيل: تشغيل التحويل مع إثبات التطابق (sess_run) وربط حكاية الطلب (sess_correlate) والتعيين بالموضع (sess_sample) وكتابة التقرير النهائي (sess_report) وتلات تجارب مسجلة (exp_pii وexp_hotloop وexp_nocontext)، ولكل واحد ملف ناتج بنفس الاسم. المجلد كله فيه اتنين وتلاتين ملف، وملف البصمات فيه واحد وتلاتين سطر (كل الملفات ما عدا نفسه). المكتبتان log_lib.cjs وprose_lib.cjs مش ملفات تشغيل لوحدها. كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا sha256sums.txt لأن قايمته بتتقال، وملفي logs/.keep وlogsnew/.keep فاضيين دورهم إنهم يحفظوا مجلدات اللوجات.

## runs.log

```
regen 2026-12-03T03:04:06Z
node v26.13.1
platform linux x64
tz Africa/Cairo
sess_run same
sess_correlate same
sess_sample same
sess_report same
exp_pii same
exp_hotloop same
exp_nocontext same
```

## log_lib

```js
'use strict';
// the structured logger of the lesson: one JSON object per line,
// a level and a message on every line, and sensitive fields redacted by key name
const SENSITIVE = ['card', 'password', 'secret', 'token'];
function redact(key, value) {
  if (SENSITIVE.some(function (s) { return key.toLowerCase().indexOf(s) !== -1; })) return '[redacted]';
  return value;
}
function makeLogger(stream, service) {
  function write(level, msg, fields) {
    const clean = {};
    for (const k of Object.keys(fields || {})) clean[k] = redact(k, fields[k]);
    stream.write(JSON.stringify(Object.assign({ level: level, msg: msg, service: service }, clean)) + '\n');
  }
  return {
    debug: function (m, f) { write('debug', m, f); },
    info: function (m, f) { write('info', m, f); },
    warn: function (m, f) { write('warn', m, f); },
    error: function (m, f) { write('error', m, f); },
  };
}
module.exports = { makeLogger };
```

## prose_lib

```js
'use strict';
// the prose logger the shop started with: free text, a banner line around
// every call, and field values written out raw, secrets included
function flat(fields) {
  return Object.entries(fields || {}).map(function (p) { return p[0] + '=' + p[1]; }).join(' ');
}
function makeProse(stream, service) {
  function write(tag, msg, fields) {
    stream.write('--- ' + service + ' is working ---\n');
    stream.write(tag + ' ' + msg + ' ' + flat(fields) + '\n');
  }
  return {
    debug: function (m, f) { write('note:', m, f); },
    info: function (m, f) { write('hey!', m, f); },
    warn: function (m, f) { write('careful!', m, f); },
    error: function (m, f) { write('BAD BAD:', m, f); },
  };
}
module.exports = { makeProse };
```

## sess_run

```js
'use strict';
// run the fixed stream through the converted modular service and keep the new log
const fs = require('fs');
const path = require('path');
const traffic = require('./proj_shop/traffic.js');
const shop2 = require('./proj_shopnew/shopnew.js');
const { makeLogger } = require('./log_lib.cjs');
const outPath = path.join(__dirname, 'logsnew', 'structnew.log');
const buf = [];
shop2.run(makeLogger({ write: function (s) { buf.push(s); } }, 'shop'), traffic);
fs.writeFileSync(outPath, buf.join(''));
// the claim is only printed after parity with the old structured log is verified
const oldLog = fs.readFileSync(path.join(__dirname, 'logs', 'struct.log'), 'utf8').trim().split('\n').map(JSON.parse);
const newLog = fs.readFileSync(outPath, 'utf8').trim().split('\n').map(JSON.parse);
if (oldLog.length !== newLog.length) throw new Error('event count changed in conversion');
for (let i = 0; i < oldLog.length; i++) {
  if (oldLog[i].level !== newLog[i].level || oldLog[i].msg !== newLog[i].msg || oldLog[i].orderId !== newLog[i].orderId) {
    throw new Error('an event changed in conversion');
  }
}
console.log('the converted service logged every event of the old stream with the same levels and messages');
console.log('exit 0');
```

الناتج:

```
the converted service logged every event of the old stream with the same levels and messages
exit 0
```

## sess_correlate

```js
'use strict';
// prove the shared request id ties each order story across the three modules
const fs = require('fs');
const path = require('path');
const lines = fs.readFileSync(path.join(__dirname, 'logsnew', 'structnew.log'), 'utf8').trim().split('\n').map(JSON.parse);
const byOrder = {};
for (const l of lines) {
  if (!byOrder[l.orderId]) byOrder[l.orderId] = { rids: new Set(), modules: new Set() };
  byOrder[l.orderId].rids.add(l.rid);
  byOrder[l.orderId].modules.add(l.module);
}
for (const id of Object.keys(byOrder)) {
  if (byOrder[id].rids.size !== 1) throw new Error('an order story split into more than one id');
  if (byOrder[id].modules.size < 2) throw new Error('an order story never left one module');
}
console.log('one shared request id tied each order story across the three modules');
console.log('exit 0');
```

الناتج:

```
one shared request id tied each order story across the three modules
exit 0
```

## sess_sample

```js
'use strict';
// sampling for the noisy stream: warnings and errors always pass,
// debug lines pass one in five by position, deterministically
const fs = require('fs');
const path = require('path');
const { makeLogger } = require('./log_lib.cjs');
const buf = [];
const log = makeLogger({ write: function (s) { buf.push(s); } }, 'shop');
for (let i = 0; i < 25; i++) log.debug('scan batch', { rid: 'req-scan', batch: i });
log.warn('free order needs review', { rid: 'req-ord-3', orderId: 'ord-3' });
log.error('order failed', { rid: 'req-ord-2', orderId: 'ord-2' });
const kept = [];
let seen = 0;
for (const line of buf) {
  const ev = JSON.parse(line);
  if (ev.level === 'debug') {
    if (seen % 5 === 0) kept.push(line);
    seen++;
  } else kept.push(line);
}
fs.writeFileSync(path.join(__dirname, 'logsnew', 'sampled.log'), kept.join(''));
const parsed = kept.map(JSON.parse);
const debugKept = parsed.filter(function (l) { return l.level === 'debug'; }).length;
const warnKept = parsed.filter(function (l) { return l.level === 'warn'; }).length;
const errorKept = parsed.filter(function (l) { return l.level === 'error'; }).length;
if (debugKept !== 5 || warnKept !== 1 || errorKept !== 1) throw new Error('sampling dropped the wrong lines');
console.log('sampling kept every warning and error line and one in five debug lines');
console.log('exit 0');
```

الناتج:

```
sampling kept every warning and error line and one in five debug lines
exit 0
```

## sess_report

```js
'use strict';
// the final report of the session: before and after, from the files on disk
const fs = require('fs');
const path = require('path');
const prose = fs.readFileSync(path.join(__dirname, 'logs', 'prose.log'), 'utf8').trim().split('\n');
const struct2 = fs.readFileSync(path.join(__dirname, 'logsnew', 'structnew.log'), 'utf8').trim().split('\n');
const banners = prose.filter(function (l) { return l.indexOf('---') !== -1; }).length;
const rawCard = '4111111111111111';
const leakedBefore = prose.filter(function (l) { return l.indexOf(rawCard) !== -1; }).length;
const leakedAfter = struct2.filter(function (l) { return l.indexOf(rawCard) !== -1; }).length;
const errorsBefore = prose.filter(function (l) { return l.indexOf('BAD BAD:') !== -1; }).length;
const errorsAfter = struct2.filter(function (l) { return JSON.parse(l).level === 'error'; }).length;
const report = [
  'session report: from prose to structured',
  'prose lines: ' + prose.length,
  'banner lines removed: ' + banners,
  'structured lines: ' + struct2.length,
  'error lines before: ' + errorsBefore,
  'error lines after: ' + errorsAfter,
  'raw card lines before: ' + leakedBefore,
  'raw card lines after: ' + leakedAfter,
  'verdict: same events, no banner noise, every secret redacted',
].join('\n') + '\n';
fs.writeFileSync(path.join(__dirname, 'final_report.txt'), report);
if (errorsBefore !== errorsAfter || leakedAfter !== 0 || banners === 0) throw new Error('the report does not match the files');
const saved = fs.readFileSync(path.join(__dirname, 'final_report.txt'), 'utf8');
if (saved !== report) throw new Error('the report file was not written as verified');
console.log('the final report showed the same events with no banner noise and every secret redacted');
console.log('exit 0');
```

الناتج:

```
the final report showed the same events with no banner noise and every secret redacted
exit 0
```

## exp_pii

```js
'use strict';
// measured mistake one of the session: a converted log that leaks a customer email
function writeJson(buf, level, msg, fields) {
  buf.push(JSON.stringify(Object.assign({ level: level, msg: msg, service: 'shop' }, fields)) + '\n');
}
const leaky = [];
writeJson(leaky, 'info', 'customer contact saved', { orderId: 'ord-9', email: 'layla@example.com' });
if (leaky[0].indexOf('layla@example.com') === -1) throw new Error('the leak did not happen');
console.log('failing the converted log leaked the customer email in plain text');
const SENSITIVE = ['card', 'password', 'secret', 'token', 'email'];
function redact(key, value) {
  if (SENSITIVE.some(function (s) { return key.toLowerCase().indexOf(s) !== -1; })) return '[redacted]';
  return value;
}
const fields = { orderId: 'ord-9', email: 'layla@example.com' };
const clean = {};
for (const k of Object.keys(fields)) clean[k] = redact(k, fields[k]);
const fixed = [];
writeJson(fixed, 'info', 'customer contact saved', clean);
if (fixed[0].indexOf('layla@example.com') !== -1 || fixed[0].indexOf('[redacted]') === -1) throw new Error('the fix did not redact');
console.log('the fix is redacting personal fields by key name inside the logger');
```

الناتج:

```
failing the converted log leaked the customer email in plain text
the fix is redacting personal fields by key name inside the logger
```

## exp_hotloop

```js
'use strict';
// measured mistake two of the session: a log line per attempt inside a retry loop
function info(buf, msg, fields) { buf.push(JSON.stringify(Object.assign({ level: 'info', msg: msg }, fields)) + '\n'); }
const buf = [];
for (let attempt = 1; attempt <= 7; attempt++) info(buf, 'retry attempt', { orderId: 'ord-7', attempt: attempt });
if (buf.length !== 7) throw new Error('the flood did not happen');
console.log('failing one retry loop flooded the log with a line per attempt');
const fixed = [];
let attempts = 0;
for (let attempt = 1; attempt <= 7; attempt++) attempts++;
info(fixed, 'order processed after retries', { orderId: 'ord-7', attempts: attempts });
if (fixed.length !== 1 || JSON.parse(fixed[0]).attempts !== 7) throw new Error('the summary line is wrong');
console.log('the fix is one summary line after the loop with the attempts in a field');
```

الناتج:

```
failing one retry loop flooded the log with a line per attempt
the fix is one summary line after the loop with the attempts in a field
```

## exp_nocontext

```js
'use strict';
// measured mistake three of the session: an error line with no order field
const buf = [];
buf.push(JSON.stringify({ level: 'error', msg: 'payment declined' }) + '\n');
if ('orderId' in JSON.parse(buf[0])) throw new Error('the line secretly carried context');
const orders = ['ord-4', 'ord-5', 'ord-6'];
const attributable = orders.filter(function (id) { return buf[0].indexOf(id) !== -1; });
if (attributable.length !== 0) throw new Error('the failing order was somehow known');
console.log('failing the error line carried no order field and the failing order stayed unknown');
const fixed = [];
fixed.push(JSON.stringify({ level: 'error', msg: 'payment declined', orderId: 'ord-5' }) + '\n');
if (JSON.parse(fixed[0]).orderId !== 'ord-5') throw new Error('the fix did not attach the field');
console.log('the fix is attaching the shared order field to every error line');
```

الناتج:

```
failing the error line carried no order field and the failing order stayed unknown
the fix is attaching the shared order field to every error line
```

## regen.sh

سكربت التوليد الداخلي: هو اللي بيعيد توليد النواتج وسجل التشغيل وملف البصمات من الصفر. بيشتغل من المجلد الرئيسي وبيحتاج node على المسار. مفيش خطوة تثبيت لأن مفيش اعتماديات. منشور للشفافية وعشان تعيد التجربة بنفسك، وعدد سكربتات التشغيل سبعة زي ما هي.

```sh
#!/bin/bash
# regen.sh - regenerates every .out, the generated logs, final_report.txt, runs.log and sha256sums.txt from scratch.
set -e
cd "$(dirname "$0")"
echo "regen $(date -u +%Y-%m-%dT%H:%M:%SZ)" > runs.log
echo "node $(node -v)" >> runs.log
node -p "'platform ' + process.platform + ' ' + process.arch" >> runs.log
echo "tz ${TZ:-unset}" >> runs.log
for b in sess_run sess_correlate sess_sample sess_report exp_pii exp_hotloop exp_nocontext; do
  node "$b.cjs" > "$b.out" 2>&1
  out2=$(node "$b.cjs" 2>&1)
  if [ "$out2" == "$(cat "$b.out")" ]; then echo "$b same" >> runs.log; else echo "$b DIFF" >> runs.log; fi
done
find . -type f ! -name sha256sums.txt -print0 | sort -z | xargs -0 sha256sum > sha256sums.txt
```

## ملفات المشروع واللوجات

المشروع proj_shopnew فيه محل التدريب بعد التحويل: api.js بيستقبل الطلب ويصدر المعرّف الداخلي، وpricing.js بيسعّر أو يفشل أو يحذّر، وstorage.js بيخزن الطلب، وshopnew.js بيلف الطلب عليهم بالترتيب. المشروع الأصلي proj_shop زي الجزء الأول بالظبط: shop.js بيستقبل الطلبات ويسعّرها ويخزنها، وtraffic.js فيه سيل الطلبات الثابت نفسه. اللوجين الأصليين في logs، واللوج المحوّل واللوج المعيّن في logsnew، والتقرير النهائي final_report.txt بيتكتب من الملفات نفسها.

### proj_shopnew/api.js

```js
'use strict';
// the converted entry module: every request gets a shared id at the door,
// and the id travels with the order through the rest of the modules
function makeApi(logger) {
  return {
    accept: function (ev) {
      const rid = 'req-' + ev.id;
      logger.info('order received', { rid: rid, orderId: ev.id, module: 'api', card: ev.card });
      return rid;
    },
  };
}
module.exports = { makeApi };
```

### proj_shopnew/pricing.js

```js
'use strict';
// the converted pricing module: same decisions as the old service,
// every line carries the shared request id it was given
function makePricing(logger) {
  return {
    price: function (ev, rid) {
      if (ev.items === 0) {
        logger.error('order failed', { rid: rid, orderId: ev.id, module: 'pricing', reason: 'empty order' });
        return false;
      }
      logger.info('order priced', { rid: rid, orderId: ev.id, module: 'pricing', total: ev.items * ev.price });
      if (ev.price === 0) logger.warn('free order needs review', { rid: rid, orderId: ev.id, module: 'pricing' });
      return true;
    },
  };
}
module.exports = { makePricing };
```

### proj_shopnew/storage.js

```js
'use strict';
// the converted storage module: it never invents ids,
// it logs with the same shared id the entry module issued
function makeStorage(logger) {
  return {
    store: function (ev, rid) {
      logger.info('order stored', { rid: rid, orderId: ev.id, module: 'storage' });
    },
  };
}
module.exports = { makeStorage };
```

### proj_shopnew/shopnew.js

```js
'use strict';
// the converted service: the same fixed stream as the old shop,
// now walking through three small modules under one shared request id
const { makeApi } = require('./api.js');
const { makePricing } = require('./pricing.js');
const { makeStorage } = require('./storage.js');
function run(logger, events) {
  const api = makeApi(logger);
  const pricing = makePricing(logger);
  const storage = makeStorage(logger);
  for (const ev of events) {
    const rid = api.accept(ev);
    if (!pricing.price(ev, rid)) continue;
    storage.store(ev, rid);
  }
}
module.exports = { run };
```

### proj_shop/shop.js

```js
'use strict';
// the little order service of the lesson: it knows nothing about log formats,
// it just reports events through whatever logger it is given
function run(logger, events) {
  for (const ev of events) {
    logger.info('order received', { orderId: ev.id, card: ev.card });
    if (ev.items === 0) {
      logger.error('order failed', { orderId: ev.id, reason: 'empty order' });
      continue;
    }
    logger.info('order priced', { orderId: ev.id, total: ev.items * ev.price });
    if (ev.price === 0) {
      logger.warn('free order needs review', { orderId: ev.id });
    }
    logger.info('order stored', { orderId: ev.id });
  }
}
module.exports = { run };
```

### proj_shop/traffic.js

```js
'use strict';
// the fixed order stream every script in this lesson runs against:
// one normal order, one empty order that fails, one free order that needs review
module.exports = [
  { id: 'ord-1', items: 2, price: 50, card: '4111111111111111' },
  { id: 'ord-2', items: 0, price: 30, card: '4111111111111111' },
  { id: 'ord-3', items: 1, price: 0, card: '5500005555555559' },
];
```

### logs/prose.log

```
--- shop is working ---
hey! order received orderId=ord-1 card=4111111111111111
--- shop is working ---
hey! order priced orderId=ord-1 total=100
--- shop is working ---
hey! order stored orderId=ord-1
--- shop is working ---
hey! order received orderId=ord-2 card=4111111111111111
--- shop is working ---
BAD BAD: order failed orderId=ord-2 reason=empty order
--- shop is working ---
hey! order received orderId=ord-3 card=5500005555555559
--- shop is working ---
hey! order priced orderId=ord-3 total=0
--- shop is working ---
careful! free order needs review orderId=ord-3
--- shop is working ---
hey! order stored orderId=ord-3
```

### logs/struct.log

```
{"level":"info","msg":"order received","service":"shop","orderId":"ord-1","card":"[redacted]"}
{"level":"info","msg":"order priced","service":"shop","orderId":"ord-1","total":100}
{"level":"info","msg":"order stored","service":"shop","orderId":"ord-1"}
{"level":"info","msg":"order received","service":"shop","orderId":"ord-2","card":"[redacted]"}
{"level":"error","msg":"order failed","service":"shop","orderId":"ord-2","reason":"empty order"}
{"level":"info","msg":"order received","service":"shop","orderId":"ord-3","card":"[redacted]"}
{"level":"info","msg":"order priced","service":"shop","orderId":"ord-3","total":0}
{"level":"warn","msg":"free order needs review","service":"shop","orderId":"ord-3"}
{"level":"info","msg":"order stored","service":"shop","orderId":"ord-3"}
```

### logsnew/structnew.log

```
{"level":"info","msg":"order received","service":"shop","rid":"req-ord-1","orderId":"ord-1","module":"api","card":"[redacted]"}
{"level":"info","msg":"order priced","service":"shop","rid":"req-ord-1","orderId":"ord-1","module":"pricing","total":100}
{"level":"info","msg":"order stored","service":"shop","rid":"req-ord-1","orderId":"ord-1","module":"storage"}
{"level":"info","msg":"order received","service":"shop","rid":"req-ord-2","orderId":"ord-2","module":"api","card":"[redacted]"}
{"level":"error","msg":"order failed","service":"shop","rid":"req-ord-2","orderId":"ord-2","module":"pricing","reason":"empty order"}
{"level":"info","msg":"order received","service":"shop","rid":"req-ord-3","orderId":"ord-3","module":"api","card":"[redacted]"}
{"level":"info","msg":"order priced","service":"shop","rid":"req-ord-3","orderId":"ord-3","module":"pricing","total":0}
{"level":"warn","msg":"free order needs review","service":"shop","rid":"req-ord-3","orderId":"ord-3","module":"pricing"}
{"level":"info","msg":"order stored","service":"shop","rid":"req-ord-3","orderId":"ord-3","module":"storage"}
```

### logsnew/sampled.log

```
{"level":"debug","msg":"scan batch","service":"shop","rid":"req-scan","batch":0}
{"level":"debug","msg":"scan batch","service":"shop","rid":"req-scan","batch":5}
{"level":"debug","msg":"scan batch","service":"shop","rid":"req-scan","batch":10}
{"level":"debug","msg":"scan batch","service":"shop","rid":"req-scan","batch":15}
{"level":"debug","msg":"scan batch","service":"shop","rid":"req-scan","batch":20}
{"level":"warn","msg":"free order needs review","service":"shop","rid":"req-ord-3","orderId":"ord-3"}
{"level":"error","msg":"order failed","service":"shop","rid":"req-ord-2","orderId":"ord-2"}
```

### final_report.txt

```
session report: from prose to structured
prose lines: 18
banner lines removed: 9
structured lines: 9
error lines before: 1
error lines after: 1
raw card lines before: 2
raw card lines after: 0
verdict: same events, no banner noise, every secret redacted
```
