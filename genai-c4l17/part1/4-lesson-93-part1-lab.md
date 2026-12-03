# الدرس ٩٣ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء الأول من الدرس مع الناتج بتاعه زي ما طلع من التشغيل.

كل الملفات اتشغّلت على node نسخة v26.13.1 من غير متصفح ولا مكتبات خارجية، على Linux معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. مساحة المراجعة proj_review متسلمة كاملة زي ما هي: مفيش خطوة تثبيت لأن مفيش اعتماديات أصلًا. المساحة متولدة من الصفر بـgen_review: النسختين والحالات والوصف المكتوب، وإعادة التوليد بتطابق المحفوظ بايت ببايت. كل سكربت من التمنية اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور التمنية same متسجلة في runs.log. سكربت التوليد بيكتب المساحة بنفس البايتات، وسكربت الملاحظات sess_notes بيكتب ملف review_notes.md، وست سكربتات مش بتكتب ملفات: خمسة بيقروا المشروع والملفات (sess_scope وsess_behavior وsess_check وexp_vague وexp_norun)، وexp_style بيشتغل في الذاكرة بس، والأصل متلمسش.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله.

عدد ملفات التشغيل: توليد المساحة (gen_review) وفتح النطاق (sess_scope) وتشغيل الحالات (sess_behavior) وكتابة الملاحظات (sess_notes) وفحصها (sess_check) وتلات تجارب مسجلة (exp_vague وexp_norun وexp_style)، ولكل واحد ملف ناتج بنفس الاسم. المجلد كله فيه أربعة وعشرين ملف، وملف البصمات فيه تلاتة وعشرين سطر (كل الملفات ما عدا نفسه). كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا sha256sums.txt لأنه قايمته بتتقال.

## runs.log

```
regen 2026-12-03T03:44:21Z
node v26.13.1
platform linux x64
tz Africa/Cairo
gen_review same
sess_scope same
sess_behavior same
sess_notes same
sess_check same
exp_vague same
exp_norun same
exp_style same
```

## pr.md

```
pull request: cart discount
module: cart
summary: adds a discount above a threshold and keeps the delivery fee unchanged
```

## review_notes.md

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

## gen_review

```js
'use strict';
// generate the review workspace: the module before and after the pull request,
// the fixed cases, and the written description
const fs = require('fs');
const path = require('path');
const dir = path.join(__dirname, 'proj_review');
fs.mkdirSync(dir, { recursive: true });
const cartBase = `'use strict';
// the cart module before the pull request
function computeCart(items) {
  let subtotal = 0;
  for (const it of items) subtotal += it.price * it.qty;
  const delivery = items.length === 0 ? 0 : 25;
  return subtotal + delivery;
}
module.exports = { computeCart };
`;
const cartPr = `'use strict';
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
`;
const cases = `'use strict';
// the fixed review cases: same carts against both versions
module.exports = [
  { name: 'empty cart', items: [], base: 0, changed: 0 },
  { name: 'small cart', items: [{ price: 30, qty: 2 }], base: 85, changed: 85 },
  { name: 'discounted cart', items: [{ price: 80, qty: 2 }, { price: 40, qty: 1 }], base: 225, changed: 205 },
];
`;
const pr = `pull request: cart discount
module: cart
summary: adds a discount above a threshold and keeps the delivery fee unchanged
`;
fs.writeFileSync(path.join(dir, 'cart_base.js'), cartBase);
fs.writeFileSync(path.join(dir, 'cart_pr.js'), cartPr);
fs.writeFileSync(path.join(dir, 'cases.js'), cases);
fs.writeFileSync(path.join(__dirname, 'pr.md'), pr);
const ok = fs.readFileSync(path.join(dir, 'cart_base.js'), 'utf8') === cartBase
  && fs.readFileSync(path.join(dir, 'cart_pr.js'), 'utf8') === cartPr
  && fs.readFileSync(path.join(dir, 'cases.js'), 'utf8') === cases
  && fs.readFileSync(path.join(__dirname, 'pr.md'), 'utf8') === pr;
if (!ok) throw new Error('the workspace was not written as verified');
console.log('the review workspace is ready with a base module a changed module the fixed cases and a written description');
console.log('exit 0');
```

الناتج:

```
the review workspace is ready with a base module a changed module the fixed cases and a written description
exit 0
```

## sess_scope

```js
'use strict';
// open the review: what did the pull request touch, and is the description real
const fs = require('fs');
const path = require('path');
const pr = fs.readFileSync(path.join(__dirname, 'pr.md'), 'utf8');
const moduleLine = pr.split('\n').filter(function (l) { return l.indexOf('module: ') === 0; });
if (moduleLine.length !== 1) throw new Error('the description names no single module');
const files = fs.readdirSync(path.join(__dirname, 'proj_review')).filter(function (f) { return f.endsWith('.js'); }).sort();
if (files.join(',') !== 'cart_base.js,cart_pr.js,cases.js') throw new Error('the workspace holds more than the described change');
const before = require('./proj_review/cart_base.js');
const after = require('./proj_review/cart_pr.js');
if (typeof before.computeCart !== 'function' || typeof after.computeCart !== 'function') {
  throw new Error('the change broke the module shape');
}
console.log('the review opened on one pull request that touched a single module with a written description');
console.log('exit 0');
```

الناتج:

```
the review opened on one pull request that touched a single module with a written description
exit 0
```

## sess_behavior

```js
'use strict';
// run the fixed cases against both versions before writing any note
const before = require('./proj_review/cart_base.js');
const after = require('./proj_review/cart_pr.js');
const cases = require('./proj_review/cases.js');
let changed = 0;
for (const c of cases) {
  if (before.computeCart(c.items) !== c.base) throw new Error('the base version drifted from a fixed case');
  if (after.computeCart(c.items) !== c.changed) throw new Error('the changed version broke a fixed case');
  if (c.base !== c.changed) changed += 1;
}
if (changed !== 1) throw new Error('the change touched more than the discounted cart');
console.log('the opened change kept every fixed case green and changed only the discounted cart');
console.log('exit 0');
```

الناتج:

```
the opened change kept every fixed case green and changed only the discounted cart
exit 0
```

## sess_notes

```js
'use strict';
// write the review notes: every note carries a location, an observation, a suggestion
const fs = require('fs');
const path = require('path');
const notes = [
  { location: 'applyDiscount', observation: 'the discount threshold sits as a bare number inside the function body', suggestion: 'name the threshold as a constant at the top of the module' },
  { location: 'applyDiscount', observation: 'the discount rate sits as a bare fraction inside the return line', suggestion: 'name the rate next to the threshold constant' },
  { location: 'computeCart', observation: 'a leftover comment says the code is temporary and nothing tracks it', suggestion: 'drop the comment or tie it to a dated task' },
];
const body = notes.map(function (n) {
  return '## note\nlocation: ' + n.location + '\nobservation: ' + n.observation + '\nsuggestion: ' + n.suggestion + '\n';
}).join('\n');
fs.writeFileSync(path.join(__dirname, 'review_notes.md'), body);
const saved = fs.readFileSync(path.join(__dirname, 'review_notes.md'), 'utf8');
const blocks = saved.split('## note').filter(function (b) { return b.trim().length > 0; });
if (blocks.length !== 3) throw new Error('a note was lost on the way to the file');
for (const b of blocks) {
  if (b.indexOf('location: ') === -1 || b.indexOf('observation: ') === -1 || b.indexOf('suggestion: ') === -1) {
    throw new Error('a note reached the file without its three fields');
  }
}
console.log('the reviewer wrote three notes and each carried a location an observation and a suggestion');
console.log('exit 0');
```

الناتج:

```
the reviewer wrote three notes and each carried a location an observation and a suggestion
exit 0
```

## sess_check

```js
'use strict';
// check the notes against the changed module: a location must name a real place
const fs = require('fs');
const path = require('path');
const notes = fs.readFileSync(path.join(__dirname, 'review_notes.md'), 'utf8');
const source = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_pr.js'), 'utf8');
const blocks = notes.split('## note').filter(function (b) { return b.trim().length > 0; });
if (blocks.length !== 3) throw new Error('the notes file changed shape');
for (const b of blocks) {
  const line = b.split('\n').filter(function (l) { return l.indexOf('location: ') === 0; })[0];
  const place = line.slice('location: '.length).trim();
  if (source.indexOf('function ' + place) === -1) throw new Error('a note points at a place that does not exist');
}
console.log('every note pointed at a real place in the changed module');
console.log('exit 0');
```

الناتج:

```
every note pointed at a real place in the changed module
exit 0
```

## exp_vague

```js
'use strict';
// measured mistake one of the review: a note that names no place
const fs = require('fs');
const path = require('path');
const source = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_pr.js'), 'utf8');
const vague = 'something looks off in the pricing, please take a look';
const locLine = vague.split('\n').filter(function (l) { return l.indexOf('location: ') === 0; });
if (locLine.length !== 0) throw new Error('the vague note secretly carried a location');
const guess = 'pricing';
if (source.indexOf('function ' + guess) !== -1) throw new Error('the author guess landed on a real place');
console.log('failing the note said something was wrong but named no place and the author guessed the wrong spot');
const fixed = 'location: applyDiscount\nobservation: the discount threshold sits as a bare number\nsuggestion: name it as a constant';
const place = fixed.split('\n')[0].slice('location: '.length).trim();
if (source.indexOf(place) === -1) throw new Error('the fixed note points at a place that does not exist');
console.log('the fix is naming the file and the function with every note');
```

الناتج:

```
failing the note said something was wrong but named no place and the author guessed the wrong spot
the fix is naming the file and the function with every note
```

## exp_norun

```js
'use strict';
// measured mistake two of the review: an approval that went out before any run
const cases = require('./proj_review/cases.js');
function computeCartBad(items) {
  let subtotal = 0;
  for (const it of items) subtotal += it.price * it.qty;
  const delivery = items.length === 0 ? 0 : 25;
  if (subtotal >= 100) return Math.round((subtotal + delivery) * 0.9);
  return subtotal + delivery;
}
const approved = true;
if (!approved) throw new Error('the approval never left');
let caught = 0;
for (const c of cases) {
  if (computeCartBad(c.items) !== c.changed) caught += 1;
}
if (caught !== 1) throw new Error('the broken change hid from the fixed cases');
console.log('failing the approval went out before any run and the discounted total came out wrong');
const good = require('./proj_review/cart_pr.js');
for (const c of cases) {
  if (good.computeCart(c.items) !== c.changed) throw new Error('a fixed case turned red before approval');
}
console.log('the fix is running every fixed case before the approval leaves');
```

الناتج:

```
failing the approval went out before any run and the discounted total came out wrong
the fix is running every fixed case before the approval leaves
```

## exp_style

```js
'use strict';
// measured mistake three of the review: a note that blames the person
const blaming = ['careless', 'sloppy', 'terrible'];
const note = 'this discount code is careless and sloppy, rewrite it';
const hits = blaming.filter(function (w) { return note.indexOf(w) !== -1; });
if (hits.length === 0) throw new Error('the note was not blaming after all');
if (note.indexOf('suggestion: ') !== -1) throw new Error('the blaming note secretly carried a suggestion');
console.log('failing the note blamed the author and carried no suggestion');
const fixed = 'location: applyDiscount\nobservation: the threshold is a bare number\nsuggestion: name it as a constant';
if (fixed.indexOf('suggestion: ') === -1) throw new Error('the fixed note lost its suggestion');
const stillBlaming = blaming.filter(function (w) { return fixed.indexOf(w) !== -1; });
if (stillBlaming.length !== 0) throw new Error('the fixed note still blames');
console.log('the fix is pointing at the line and suggesting a change instead of blaming the person');
```

الناتج:

```
failing the note blamed the author and carried no suggestion
the fix is pointing at the line and suggesting a change instead of blaming the person
```

## regen.sh

سكربت التوليد الداخلي: هو اللي بيعيد توليد المساحة والنواتج وسجل التشغيل وملف البصمات من الصفر. بيشتغل من المجلد الرئيسي وبيحتاج node على المسار. مفيش خطوة تثبيت لأن مفيش اعتماديات. منشور للشفافية وعشان تعيد التجربة بنفسك، وعدد سكربتات التشغيل تمنية زي ما هي.

```sh
#!/bin/bash
# regen.sh - regenerates the review workspace, review_notes.md, every .out, runs.log and sha256sums.txt from scratch.
set -e
cd "$(dirname "$0")"
echo "regen $(date -u +%Y-%m-%dT%H:%M:%SZ)" > runs.log
echo "node $(node -v)" >> runs.log
node -p "'platform ' + process.platform + ' ' + process.arch" >> runs.log
echo "tz ${TZ:-unset}" >> runs.log
for b in gen_review sess_scope sess_behavior sess_notes sess_check exp_vague exp_norun exp_style; do
  node "$b.cjs" > "$b.out" 2>&1
  out2=$(node "$b.cjs" 2>&1)
  if [ "$out2" == "$(cat "$b.out")" ]; then echo "$b same" >> runs.log; else echo "$b DIFF" >> runs.log; fi
done
find . -type f ! -name sha256sums.txt -print0 | sort -z | xargs -0 sha256sum > sha256sums.txt
```

## ملفات المشروع

المشروع proj_review فيه مساحة المراجعة: cart_base.js نسخة الموديول قبل التعديل، وcart_pr.js نسخته بعد التعديل بدالة الخصم الجديدة، وcases.js فيه الحالات الثابتة التلاتة بنواتجها المتوقعة من النسختين: سلة فاضية، وسلة صغيرة تحت العتبة، وسلة كبيرة فوقها.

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
