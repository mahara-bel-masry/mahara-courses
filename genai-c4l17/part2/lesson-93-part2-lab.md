# الدرس ٩٣ الجزء التاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء التاني من الدرس مع الناتج بتاعه زي ما طلع من التشغيل.

كل الملفات اتشغّلت على node نسخة v26.13.1 من غير متصفح ولا مكتبات خارجية، على Linux معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. مساحة المراجعة proj_review وملف الوصف pr.md وملف الملاحظات review_notes.md نسخة مطابقة بايت ببايت من الجزء الأول: مفيش خطوة تثبيت لأن مفيش اعتماديات أصلًا. ملف الردود review_replies.md والموديول المعدل proj_review/cart_fixed.js والتقرير النهائي review_report.txt متولدين بالسكربتات، وكل واحد بينتج نفس البايتات في كل تشغيل. كل سكربت من السبعة اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور السبعة same متسجلة في runs.log. تلات سكربتات بتكتب نواتجها جوه مجلد التشغيل: sess_receive بيكتب ملف الردود، وsess_fix بيكتب الموديول المعدل جوه مساحة المراجعة، وsess_report بيكتب التقرير النهائي، وأربعة سكربتات مش بتكتب ملفات: sess_rereview بيقرا الملاحظات والردود والموديول المعدل، والتلات تجارب بتقرا من المشروع وبتبني سيناريوهاتها في الذاكرة، والأصل متلمسش.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله.

عدد ملفات التشغيل: استقبال الملاحظات وكتابة الردود (sess_receive) وتنفيذ التعديل جوه الحدود (sess_fix) والمراجعة التانية (sess_rereview) وكتابة التقرير النهائي (sess_report) وتلات تجارب مسجلة (exp_defensive وexp_silent وexp_broaden)، ولكل واحد ملف ناتج بنفس الاسم. المجلد كله فيه خمسة وعشرين ملف، وملف البصمات فيه أربعة وعشرين سطر (كل الملفات ما عدا نفسه). كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا sha256sums.txt لأن قايمته بتتقال.

## runs.log

```
regen 2026-12-03T03:53:18Z
node v26.13.1
platform linux x64
tz Africa/Cairo
sess_receive same
sess_fix same
sess_rereview same
sess_report same
exp_defensive same
exp_silent same
exp_broaden same
```

## sess_receive

```js
'use strict';
// receive the review notes and answer each one by its location name
const fs = require('fs');
const path = require('path');
const notes = fs.readFileSync(path.join(__dirname, 'review_notes.md'), 'utf8');
const source = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_pr.js'), 'utf8');
const blocks = notes.split('## note').filter(function (b) { return b.trim().length > 0; });
if (blocks.length !== 3) throw new Error('the notes file changed shape');
const answers = {
  applyDiscount: [
    'the threshold becomes a named constant at the top of the module',
    'the rate sits next to the threshold as a named constant',
  ],
  computeCart: ['the leftover comment is dropped'],
};
const seen = {};
const replies = [];
for (const b of blocks) {
  const line = b.split('\n').filter(function (l) { return l.indexOf('location: ') === 0; })[0];
  const place = line.slice('location: '.length).trim();
  if (source.indexOf('function ' + place) === -1) throw new Error('a note points at a place that does not exist');
  const ix = seen[place] || 0;
  seen[place] = ix + 1;
  const answer = answers[place][ix];
  if (!answer) throw new Error('a note has no prepared answer');
  replies.push('## reply\nlocation: ' + place + '\nanswer: ' + answer + '\n');
}
fs.writeFileSync(path.join(__dirname, 'review_replies.md'), replies.join('\n'));
const saved = fs.readFileSync(path.join(__dirname, 'review_replies.md'), 'utf8');
const savedBlocks = saved.split('## reply').filter(function (b) { return b.trim().length > 0; });
if (savedBlocks.length !== blocks.length) throw new Error('a reply was lost on the way to the file');
for (const b of savedBlocks) {
  if (b.indexOf('location: ') === -1 || b.indexOf('answer: ') === -1) throw new Error('a reply reached the file without its fields');
}
console.log('the author received the three notes and answered each one by its location name');
console.log('exit 0');
```

الناتج:

```
the author received the three notes and answered each one by its location name
exit 0
```

## sess_fix

```js
'use strict';
// apply the three agreed changes and nothing else, then prove the fixed cases
const fs = require('fs');
const path = require('path');
const before = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_pr.js'), 'utf8');
let fixed = before;
const header = '// the cart module as the pull request changed it: a discount above a threshold';
if (fixed.split(header).length !== 2) throw new Error('the module header drifted');
fixed = fixed.replace(header, '// the cart module after the review notes: named constants and no leftover comment\nconst DISCOUNT_THRESHOLD = 100;\nconst DISCOUNT_RATE = 0.1;');
if (fixed.split('subtotal >= 100').length !== 2) throw new Error('the bare threshold moved');
fixed = fixed.replace('subtotal >= 100', 'subtotal >= DISCOUNT_THRESHOLD');
if (fixed.split('subtotal * 0.1').length !== 2) throw new Error('the bare rate moved');
fixed = fixed.replace('subtotal * 0.1', 'subtotal * DISCOUNT_RATE');
if (fixed.split('  // temporary until the sale ends\n').length !== 2) throw new Error('the leftover comment moved');
fixed = fixed.replace('  // temporary until the sale ends\n', '');
if (fixed.split('\n').length !== before.split('\n').length + 1) throw new Error('the edit changed more than the agreed lines');
fs.writeFileSync(path.join(__dirname, 'proj_review', 'cart_fixed.js'), fixed);
const saved = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_fixed.js'), 'utf8');
if (saved !== fixed) throw new Error('the fixed module changed on the way to the file');
if (saved.indexOf('const DISCOUNT_THRESHOLD') === -1 || saved.indexOf('const DISCOUNT_RATE') === -1) throw new Error('a named constant is missing');
if (saved.indexOf('temporary') !== -1) throw new Error('the leftover comment survived');
const base = require('./proj_review/cart_base.js');
const changed = require('./proj_review/cart_fixed.js');
const cases = require('./proj_review/cases.js');
for (const c of cases) {
  if (changed.computeCart(c.items) !== c.changed) throw new Error('the fixed module broke a fixed case');
  if (c.base === c.changed && changed.computeCart(c.items) !== base.computeCart(c.items)) throw new Error('the fix moved a case the notes never mentioned');
}
console.log('the author edited the module within the requested bounds and every fixed case stayed green');
console.log('exit 0');
```

الناتج:

```
the author edited the module within the requested bounds and every fixed case stayed green
exit 0
```

## sess_rereview

```js
'use strict';
// the second review: every note must be answered and visibly closed in the fixed module
const fs = require('fs');
const path = require('path');
const notes = fs.readFileSync(path.join(__dirname, 'review_notes.md'), 'utf8');
const replies = fs.readFileSync(path.join(__dirname, 'review_replies.md'), 'utf8');
const fixed = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_fixed.js'), 'utf8');
const noteBlocks = notes.split('## note').filter(function (b) { return b.trim().length > 0; });
const replyBlocks = replies.split('## reply').filter(function (b) { return b.trim().length > 0; });
if (noteBlocks.length !== 3) throw new Error('the notes file changed shape');
if (replyBlocks.length !== noteBlocks.length) throw new Error('a note is still waiting for its reply');
function locs(blocks) {
  return blocks.map(function (b) {
    return b.split('\n').filter(function (l) { return l.indexOf('location: ') === 0; })[0].slice('location: '.length).trim();
  });
}
const noteLocs = locs(noteBlocks);
const replyLocs = locs(replyBlocks);
for (let i = 0; i < noteLocs.length; i += 1) {
  if (replyLocs[i] !== noteLocs[i]) throw new Error('a note was answered under a different name');
}
const closures = [
  fixed.indexOf('const DISCOUNT_THRESHOLD = 100;') !== -1 && fixed.indexOf('subtotal >= 100') === -1,
  fixed.indexOf('const DISCOUNT_RATE = 0.1;') !== -1 && fixed.indexOf('subtotal * 0.1') === -1,
  fixed.indexOf('temporary') === -1,
];
for (const c of closures) {
  if (!c) throw new Error('a note was answered but not closed in the module');
}
console.log('the second review found every note answered and closed in the fixed module');
console.log('exit 0');
```

الناتج:

```
the second review found every note answered and closed in the fixed module
exit 0
```

## sess_report

```js
'use strict';
// the final report: summarize the journey from the written description to the confirmed fix
const fs = require('fs');
const path = require('path');
const notes = fs.readFileSync(path.join(__dirname, 'review_notes.md'), 'utf8');
const replies = fs.readFileSync(path.join(__dirname, 'review_replies.md'), 'utf8');
const fixedSrc = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_fixed.js'), 'utf8');
const fixed = require('./proj_review/cart_fixed.js');
const cases = require('./proj_review/cases.js');
const noteCount = notes.split('## note').filter(function (b) { return b.trim().length > 0; }).length;
const replyCount = replies.split('## reply').filter(function (b) { return b.trim().length > 0; }).length;
let closed = 0;
if (fixedSrc.indexOf('const DISCOUNT_THRESHOLD = 100;') !== -1 && fixedSrc.indexOf('subtotal >= 100') === -1) closed += 1;
if (fixedSrc.indexOf('const DISCOUNT_RATE = 0.1;') !== -1 && fixedSrc.indexOf('subtotal * 0.1') === -1) closed += 1;
if (fixedSrc.indexOf('temporary') === -1) closed += 1;
if (closed !== noteCount) throw new Error('a note was answered but not closed');
let green = 0;
for (const c of cases) {
  if (fixed.computeCart(c.items) === c.changed) green += 1;
}
if (green !== cases.length) throw new Error('a fixed case is not green');
const body = [
  'review report: cart discount',
  'notes received: ' + noteCount,
  'notes answered: ' + replyCount,
  'notes closed: ' + closed,
  'fixed cases green: ' + green + ' of ' + cases.length,
  'journey: opened reviewed answered fixed confirmed',
  '',
].join('\n');
fs.writeFileSync(path.join(__dirname, 'review_report.txt'), body);
const saved = fs.readFileSync(path.join(__dirname, 'review_report.txt'), 'utf8');
if (saved !== body) throw new Error('the report changed on the way to the file');
if (saved.indexOf('notes closed: ' + noteCount) === -1) throw new Error('the report counts do not match the notes');
console.log('the final report summarized the journey from the written description to the confirmed fix');
console.log('exit 0');
```

الناتج:

```
the final report summarized the journey from the written description to the confirmed fix
exit 0
```

## exp_defensive

```js
'use strict';
// measured mistake one of the author side: defending the code instead of answering the note
const fs = require('fs');
const path = require('path');
const source = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_pr.js'), 'utf8');
const defensive = 'this check is fine as it is, no change needed';
if (defensive.indexOf('location: ') !== -1) throw new Error('the defensive reply secretly named a place');
if (source.indexOf('subtotal >= 100') === -1) throw new Error('the note was somehow closed without a change');
console.log('failing the author defended the code instead of answering the note and the note stayed open');
const reply = '## reply\nlocation: applyDiscount\nanswer: the threshold becomes a named constant at the top of the module';
const place = reply.split('\n').filter(function (l) { return l.indexOf('location: ') === 0; })[0].slice('location: '.length).trim();
if (source.indexOf('function ' + place) === -1) throw new Error('the answering reply names a place that does not exist');
console.log('the fix is answering every note by its location name with a real change or a reason');
```

الناتج:

```
failing the author defended the code instead of answering the note and the note stayed open
the fix is answering every note by its location name with a real change or a reason
```

## exp_silent

```js
'use strict';
// measured mistake two of the author side: fixing in silence with no replies
const fs = require('fs');
const path = require('path');
const notes = fs.readFileSync(path.join(__dirname, 'review_notes.md'), 'utf8');
const noteCount = notes.split('## note').filter(function (b) { return b.trim().length > 0; }).length;
const silentReplies = [];
if (silentReplies.length === noteCount) throw new Error('the silent fix still carried replies');
console.log('failing the module was fixed in silence and the reviewer could not confirm a single note');
const replies = fs.readFileSync(path.join(__dirname, 'review_replies.md'), 'utf8');
const replyCount = replies.split('## reply').filter(function (b) { return b.trim().length > 0; }).length;
if (replyCount !== noteCount) throw new Error('the written replies do not cover the notes');
console.log('the fix is writing a reply for every note so the second review can close it');
```

الناتج:

```
failing the module was fixed in silence and the reviewer could not confirm a single note
the fix is writing a reply for every note so the second review can close it
```

## exp_broaden

```js
'use strict';
// measured mistake three of the author side: editing beyond what the notes asked
const fs = require('fs');
const path = require('path');
const source = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_pr.js'), 'utf8');
const cases = require('./proj_review/cases.js');
const broad = source.replace('items.length === 0 ? 0 : 25', 'items.length === 0 ? 0 : 0');
if (broad === source) throw new Error('the delivery fee line moved');
const mod = { exports: {} };
new Function('module', 'exports', broad)(mod, mod.exports);
let broke = 0;
for (const c of cases) {
  if (mod.exports.computeCart(c.items) !== c.changed) broke += 1;
}
if (broke === 0) throw new Error('the extra change broke nothing');
console.log('failing the author changed more than the notes asked and a fixed case broke');
const fixed = require('./proj_review/cart_fixed.js');
for (const c of cases) {
  if (fixed.computeCart(c.items) !== c.changed) throw new Error('the bounded edit broke a fixed case');
}
console.log('the fix is editing only what the notes asked and letting the cases prove the rest');
```

الناتج:

```
failing the author changed more than the notes asked and a fixed case broke
the fix is editing only what the notes asked and letting the cases prove the rest
```

## regen.sh

سكربت التوليد الداخلي: هو اللي بيعيد توليد النواتج وسجل التشغيل وملف البصمات من الصفر. بيشتغل من المجلد الرئيسي وبيحتاج node على المسار. مفيش خطوة تثبيت لأن مفيش اعتماديات. منشور للشفافية وعشان تعيد التجربة بنفسك، وعدد سكربتات التشغيل سبعة زي ما هي.

```sh
#!/bin/bash
# regen.sh - regenerates the replies, the fixed module, the report, every .out, runs.log and sha256sums.txt from scratch.
set -e
cd "$(dirname "$0")"
echo "regen $(date -u +%Y-%m-%dT%H:%M:%SZ)" > runs.log
echo "node $(node -v)" >> runs.log
node -p "'platform ' + process.platform + ' ' + process.arch" >> runs.log
echo "tz ${TZ:-unset}" >> runs.log
for b in sess_receive sess_fix sess_rereview sess_report exp_defensive exp_silent exp_broaden; do
  node "$b.cjs" > "$b.out" 2>&1
  out2=$(node "$b.cjs" 2>&1)
  if [ "$out2" == "$(cat "$b.out")" ]; then echo "$b same" >> runs.log; else echo "$b DIFF" >> runs.log; fi
done
find . -type f ! -name sha256sums.txt -print0 | sort -z | xargs -0 sha256sum > sha256sums.txt
```

## ملفات المشروع والرحلة

مساحة المراجعة proj_review فيها موديول العربية بثلاث نسخ: cart_base.js قبل التعديل، وcart_pr.js نسخة طلب التعديل، وcart_fixed.js بعد ما المؤلف نفذ الملاحظات. وملف الحالات الثابتة cases.js هو نفسه من الجزء الأول: سلة فاضية وسلة صغيرة وسلة كبيرة فوق العتبة. والوصف المكتوب pr.md والملاحظات review_notes.md جايين من الجزء الأول بالظبط، والردود review_replies.md والتقرير review_report.txt اتكتبوا في الجزء ده.

### proj_review/cart_base.js

```js
'use strict';
// the cart module before the pull request
function computeCart(items) {
  let subtotal = 0;
  for (const it of items) subtotal += it.price * it.qty;
  const delivery = items.length === 0 ? 0 : 25;
  return subtotal + delivery;
}
module.exports = { computeCart };
```

### proj_review/cart_pr.js

```js
'use strict';
// the cart module as the pull request changed it: a discount above a threshold
function applyDiscount(subtotal) {
  if (subtotal >= 100) {
    return subtotal - subtotal * 0.1;
  }
  return subtotal;
}
function computeCart(items) {
  // temporary until the sale ends
  let subtotal = 0;
  for (const it of items) subtotal += it.price * it.qty;
  const delivery = items.length === 0 ? 0 : 25;
  return applyDiscount(subtotal) + delivery;
}
module.exports = { computeCart, applyDiscount };
```

### proj_review/cases.js

```js
'use strict';
// the fixed review cases: same carts against both versions
module.exports = [
  { name: 'empty cart', items: [], base: 0, changed: 0 },
  { name: 'small cart', items: [{ price: 30, qty: 2 }], base: 85, changed: 85 },
  { name: 'discounted cart', items: [{ price: 80, qty: 2 }, { price: 40, qty: 1 }], base: 225, changed: 205 },
];
```

### proj_review/cart_fixed.js

```js
'use strict';
// the cart module after the review notes: named constants and no leftover comment
const DISCOUNT_THRESHOLD = 100;
const DISCOUNT_RATE = 0.1;
function applyDiscount(subtotal) {
  if (subtotal >= DISCOUNT_THRESHOLD) {
    return subtotal - subtotal * DISCOUNT_RATE;
  }
  return subtotal;
}
function computeCart(items) {
  let subtotal = 0;
  for (const it of items) subtotal += it.price * it.qty;
  const delivery = items.length === 0 ? 0 : 25;
  return applyDiscount(subtotal) + delivery;
}
module.exports = { computeCart, applyDiscount };
```

### pr.md

```
pull request: cart discount
module: cart
summary: adds a discount above a threshold and keeps the delivery fee unchanged
```

### review_notes.md

```
## note
location: applyDiscount
observation: the discount threshold sits as a bare number inside the function body
suggestion: name the threshold as a constant at the top of the module

## note
location: applyDiscount
observation: the discount rate sits as a bare fraction inside the return line
suggestion: name the rate next to the threshold constant

## note
location: computeCart
observation: a leftover comment says the code is temporary and nothing tracks it
suggestion: drop the comment or tie it to a dated task
```

### review_replies.md

```
## reply
location: applyDiscount
answer: the threshold becomes a named constant at the top of the module

## reply
location: applyDiscount
answer: the rate sits next to the threshold as a named constant

## reply
location: computeCart
answer: the leftover comment is dropped
```

### review_report.txt

```
review report: cart discount
notes received: 3
notes answered: 3
notes closed: 3
fixed cases green: 3 of 3
journey: opened reviewed answered fixed confirmed
```
