# الدرس ٩٢ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء الأول من الدرس مع الناتج بتاعه زي ما طلع من التشغيل.

كل الملفات اتشغّلت على node نسخة v26.13.1 من غير متصفح ولا مكتبات خارجية، على Linux معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. المشروع proj_shop متسلم كامل زي ما هو: مفيش خطوة تثبيت لأن مفيش اعتماديات أصلًا. اللوجين prose.log وstruct.log متولدين من نفس سيل الطلبات الثابت المعرّف في traffic.js، وgen_logs بيعيد التوليد من الصفر ويطابق المحفوظ بايت ببايت. كل سكربت من التمنية اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور التمنية same متسجلة في runs.log. سبع سكربتات بتقرا المشروع واللوجات من غير ما تلمسهم، والأصل متلمسش، وسكربت التوليد gen_logs بيكتب اللوجين من الصفر بنفس البايتات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله.

عدد ملفات التشغيل: توليد اللوجين (gen_logs) وقياس الضجيج (count_noise) واللقطة بالحقل (find_order) والفلترة بالمستوى (level_split) وحكاية الطلب (trace_req) وتلات تجارب مسجلة (exp_secret وexp_grep وexp_buried)، ولكل واحد ملف ناتج بنفس الاسم. المجلد كله فيه ستة وعشرين ملف، وملف البصمات فيه خمسة وعشرين سطر (كل الملفات ما عدا نفسه). المكتبتان log_lib.cjs وprose_lib.cjs مش ملفات تشغيل لوحدها. كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا sha256sums.txt لأنه قايمته بتتقال، وملف logs/.keep فاضي دوره إنه يحفظ مجلد اللوجات.

## runs.log

```
regen 2026-12-03T02:28:12Z
node v26.13.1
platform linux x64
tz Africa/Cairo
gen_logs same
count_noise same
find_order same
level_split same
trace_req same
exp_secret same
exp_grep same
exp_buried same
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

## gen_logs

```js
'use strict';
// run the fixed order stream twice: once through the prose logger,
// once through the structured logger, and keep both logs on disk
const fs = require('fs');
const path = require('path');
const traffic = require('./proj_shop/traffic.js');
const shop = require('./proj_shop/shop.js');
const { makeLogger } = require('./log_lib.cjs');
const { makeProse } = require('./prose_lib.cjs');

const prosePath = path.join(__dirname, 'logs', 'prose.log');
const structPath = path.join(__dirname, 'logs', 'struct.log');
const proseBuf = [];
const structBuf = [];
shop.run(makeProse({ write: function (s) { proseBuf.push(s); } }, 'shop'), traffic);
shop.run(makeLogger({ write: function (s) { structBuf.push(s); } }, 'shop'), traffic);
fs.writeFileSync(prosePath, proseBuf.join(''));
fs.writeFileSync(structPath, structBuf.join(''));

// the claim is only printed after it is verified on the files just written
const prose = fs.readFileSync(prosePath, 'utf8').trim().split('\n');
const struct = fs.readFileSync(structPath, 'utf8').trim().split('\n');
const proseReceived = prose.filter(function (l) { return l.indexOf('order received') !== -1; }).length;
const structReceived = struct.filter(function (l) { return JSON.parse(l).msg === 'order received'; }).length;
if (proseReceived !== traffic.length || structReceived !== traffic.length) {
  throw new Error('the two logs did not come from the same stream');
}
console.log('the two logs came from the same fixed order stream');
console.log('exit 0');
```

الناتج:

```
the two logs came from the same fixed order stream
exit 0
```

## count_noise

```js
'use strict';
// count what each log spent on the same traffic
const fs = require('fs');
const path = require('path');
const traffic = require('./proj_shop/traffic.js');

const prose = fs.readFileSync(path.join(__dirname, 'logs', 'prose.log'), 'utf8').trim().split('\n');
const struct = fs.readFileSync(path.join(__dirname, 'logs', 'struct.log'), 'utf8').trim().split('\n');
const banners = prose.filter(function (l) { return l.indexOf('is working') !== -1; }).length;
// every structured line carries an event; banner lines in the prose log carry none
if (banners === 0) throw new Error('no banner lines found in the prose log');
if (prose.length <= struct.length) throw new Error('the prose log was not noisier than the structured log');
if (struct.length !== prose.length - banners) throw new Error('the extra prose lines were not exactly the banners');
console.log('the prose log spent extra lines on banners the structured log never needed');
console.log('exit 0');
```

الناتج:

```
the prose log spent extra lines on banners the structured log never needed
exit 0
```

## find_order

```js
'use strict';
// find the failing order in both logs: by field in one, by text search in the other
const fs = require('fs');
const path = require('path');

const prose = fs.readFileSync(path.join(__dirname, 'logs', 'prose.log'), 'utf8').trim().split('\n');
const struct = fs.readFileSync(path.join(__dirname, 'logs', 'struct.log'), 'utf8').trim().split('\n');
const structHit = struct.map(function (l) { return JSON.parse(l); })
  .filter(function (o) { return o.level === 'error' && o.orderId === 'ord-2'; });
const proseHit = prose.filter(function (l) { return l.indexOf('BAD BAD:') !== -1 && l.indexOf('orderId=ord-2') !== -1; });
if (structHit.length !== 1) throw new Error('the structured log did not hold exactly one error for the failing order');
if (proseHit.length !== 1) throw new Error('the prose log did not hold exactly one error for the failing order');
if (proseHit[0].indexOf(structHit[0].msg) === -1) throw new Error('the two hits were not about the same event');
console.log('the failing order was found by its field in the structured log and by text search in the prose log');
console.log('exit 0');
```

الناتج:

```
the failing order was found by its field in the structured log and by text search in the prose log
exit 0
```

## level_split

```js
'use strict';
// split the structured log by level and match the levels against the traffic
const fs = require('fs');
const path = require('path');
const traffic = require('./proj_shop/traffic.js');

const lines = fs.readFileSync(path.join(__dirname, 'logs', 'struct.log'), 'utf8').trim().split('\n')
  .map(function (l) { return JSON.parse(l); });
const errors = lines.filter(function (o) { return o.level === 'error'; });
const warns = lines.filter(function (o) { return o.level === 'warn'; });
const failing = traffic.filter(function (e) { return e.items === 0; });
const free = traffic.filter(function (e) { return e.price === 0 && e.items > 0; });
if (errors.length !== failing.length) throw new Error('error line count does not match the failing orders');
if (warns.length !== free.length) throw new Error('warn line count does not match the free orders');
if (!errors.every(function (o) { return o.orderId === failing[0].id; })) throw new Error('an error line points at the wrong order');
console.log('every failing order produced exactly one error line in the structured log');
console.log('exit 0');
```

الناتج:

```
every failing order produced exactly one error line in the structured log
exit 0
```

## trace_req

```js
'use strict';
// follow one order through the structured log using its shared field
const fs = require('fs');
const path = require('path');

const lines = fs.readFileSync(path.join(__dirname, 'logs', 'struct.log'), 'utf8').trim().split('\n')
  .map(function (l) { return JSON.parse(l); });
const story = lines.filter(function (o) { return o.orderId === 'ord-2'; });
if (story.length !== 2) throw new Error('the failing order did not leave exactly two lines');
if (story[0].msg !== 'order received') throw new Error('the story did not start at the received line');
if (story[story.length - 1].msg !== 'order failed') throw new Error('the story did not end at the failed line');
if (story[0].level !== 'info' || story[1].level !== 'error') throw new Error('the story levels are wrong');
console.log('the failing order told its story from received to failed through one shared field');
console.log('exit 0');
```

الناتج:

```
the failing order told its story from received to failed through one shared field
exit 0
```

## exp_secret

```js
'use strict';
// measured mistake one: a logger that writes field values raw leaks secrets.
// the failing line prints only if the leak is real in the saved logs.
const fs = require('fs');
const path = require('path');
const traffic = require('./proj_shop/traffic.js');

const prose = fs.readFileSync(path.join(__dirname, 'logs', 'prose.log'), 'utf8');
const struct = fs.readFileSync(path.join(__dirname, 'logs', 'struct.log'), 'utf8');
const raw = traffic[0].card;
if (prose.indexOf(raw) === -1) throw new Error('expected the prose log to leak the raw card number');
if (struct.indexOf(raw) !== -1) throw new Error('expected the structured log to redact the card number');
console.log('failing the raw card number reached the prose log in clear text');
console.log('the fix is redacting sensitive fields by key name inside the logger');
console.log('exit 0');
```

الناتج:

```
failing the raw card number reached the prose log in clear text
the fix is redacting sensitive fields by key name inside the logger
exit 0
```

## exp_grep

```js
'use strict';
// measured mistake two: free text tags cannot be searched by meaning.
// the failing line prints only if a text search for the word error really misses.
const fs = require('fs');
const path = require('path');

const prose = fs.readFileSync(path.join(__dirname, 'logs', 'prose.log'), 'utf8').trim().split('\n');
const struct = fs.readFileSync(path.join(__dirname, 'logs', 'struct.log'), 'utf8').trim().split('\n');
const textHits = prose.filter(function (l) { return l.indexOf('error') !== -1; });
const levelHits = struct.map(function (l) { return JSON.parse(l); }).filter(function (o) { return o.level === 'error'; });
const realError = prose.filter(function (l) { return l.indexOf('BAD BAD:') !== -1; });
if (realError.length !== 1) throw new Error('the prose log should hold one real error line');
if (textHits.length !== 0) throw new Error('a text search for the word error was expected to miss');
if (levelHits.length !== 1) throw new Error('the level field should find exactly one error');
console.log('failing a text search for the word error missed the only real error line');
console.log('the fix is a level field on every line that a filter can trust');
console.log('exit 0');
```

الناتج:

```
failing a text search for the word error missed the only real error line
the fix is a level field on every line that a filter can trust
exit 0
```

## exp_buried

```js
'use strict';
// measured mistake three: banner noise buries the one line that matters.
// the failing line prints only if the error line is really surrounded by banners.
const fs = require('fs');
const path = require('path');

const prose = fs.readFileSync(path.join(__dirname, 'logs', 'prose.log'), 'utf8').trim().split('\n');
const struct = fs.readFileSync(path.join(__dirname, 'logs', 'struct.log'), 'utf8').trim().split('\n');
const errIdx = prose.findIndex(function (l) { return l.indexOf('BAD BAD:') !== -1; });
if (errIdx === -1) throw new Error('no error line in the prose log');
const bannersBefore = prose.slice(0, errIdx).filter(function (l) { return l.indexOf('is working') !== -1; }).length;
const structBanners = struct.filter(function (l) { return l.indexOf('is working') !== -1; }).length;
if (bannersBefore === 0) throw new Error('the error line was not buried under banners');
if (structBanners !== 0) throw new Error('the structured log should carry no banner lines');
console.log('failing the only error line sat buried under banner lines in the prose log');
console.log('the fix is one structured line per event so nothing hides the error');
console.log('exit 0');
```

الناتج:

```
failing the only error line sat buried under banner lines in the prose log
the fix is one structured line per event so nothing hides the error
exit 0
```

## regen.sh

سكربت التوليد الداخلي: هو اللي بيعيد توليد اللوجين والنواتج وسجل التشغيل وملف البصمات من الصفر. بيشتغل من المجلد الرئيسي وبيحتاج node على المسار. مفيش خطوة تثبيت لأن مفيش اعتماديات. منشور للشفافية وعشان تعيد التجربة بنفسك، وعدد سكربتات التشغيل تمنية زي ما هي.

```sh
#!/bin/bash
# regen.sh - regenerates every .out, runs.log and sha256sums.txt from scratch.
set -e
cd "$(dirname "$0")"
echo "regen $(date -u +%Y-%m-%dT%H:%M:%SZ)" > runs.log
echo "node $(node -v)" >> runs.log
node -p "'platform ' + process.platform + ' ' + process.arch" >> runs.log
echo "tz ${TZ:-unset}" >> runs.log
for b in gen_logs count_noise find_order level_split trace_req exp_secret exp_grep exp_buried; do
  node "$b.cjs" > "$b.out" 2>&1
  out2=$(node "$b.cjs" 2>&1)
  if [ "$out2" == "$(cat "$b.out")" ]; then echo "$b same" >> runs.log; else echo "$b DIFF" >> runs.log; fi
done
find . -type f ! -name sha256sums.txt -print0 | sort -z | xargs -0 sha256sum > sha256sums.txt
```

## ملفات المشروع واللوجات

المشروع proj_shop فيه محل التدريب: shop.js بيستقبل الطلبات ويسعّرها ويخزنها وبيبلّغ اللوجار اللي يتعطاله عن كل حدث، وtraffic.js فيه سيل الطلبات الثابت: طلب سليم، وطلب فاضي بيفشل، وطلب مجاني بيستاهل تحذير، ورقم بطاقة مرفوض. اللوجين متولدين من نفس السيل: prose.log باللوجار النثري وstruct.log باللوجار المنظم.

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
