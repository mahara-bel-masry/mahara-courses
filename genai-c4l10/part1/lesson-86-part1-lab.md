# الدرس ٨٦ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء الأول من الدرس مع الناتج بتاعه زي ما طلع من التشغيل.

كل الملفات اتشغّلت على node نسخة v26.13.1 وvitest نسخة 5.1.2 مثبتة بالظبط من package-lock.json، على Linux معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. المشروع proj_mut متسلم من غير فولدر node_modules: قبل أي تشغيل بتنفذ `npm ci` جوه فولدر المشروع مرة واحدة، والأمر ده بيبني الفولدر من ملف القفل بنفس النسخ المقفولة. سكربت إعادة التوليد regen.sh بيعمل الخطوة دي بنفسه في الأول، وبعد ما يخلص بيمسح الفولدر تاني عشان التسليم يفضل خفيف. كل سكربت من العشرة اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور العشرة same متسجلة في runs.log. مشغّل التحويل بيعدّل سطر واحد في ملف المصدر وقت كل متحوّل وبعدين بيرجّع الأصل زي ما كان مهما حصل، وده بيحصل في mt_run وmt_score وdm_gap وdm_equiv وexp_orig وexp_broken. سكربتين بيشتغلوا على نسخة مؤقتة منفصلة من المشروع بتتساب في فولدر النظام المؤقت زي ما هي بعد ما السكربت يخلص، وهم ex_kill وexp_score، والأصل ما بيتلمسش فيهم خالص. أمّا mt_list وmt_show فبيقراوا الكتالوج بس من غير أي تشغيل للاختبارات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله من غير node_modules، لأن الفولدر ده بيتولد من القفل ومش جزء من التسليم.

عدد ملفات التشغيل: تلاتة عرض كتالوج وتقرير (mt_list وmt_show وmt_score) وتشغيلة كاملة (mt_run) و2 عرض فجوات ومكافئ (dm_gap وdm_equiv) و3 تجارب مسجلة (exp_orig وexp_broken وexp_score) وتمرين قفل الفجوات (ex_kill)، ولكل واحد ملف ناتج بنفس الاسم. المجلد كله فيه 30 ملف، وملف البصمات فيه 29 سطر (كل الملفات ما عدا نفسه). المكتبة المشتركة mut_lib.cjs مش ملف تشغيل لوحدها. كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا package-lock.json لحجمه وsha256sums.txt لأنه قايمته بتتقال.

## runs.log

```
regen 2026-12-02T18:53:14Z
node v26.13.1
vitest 5.1.2
platform linux x64
tz Africa/Cairo
mt_list same
mt_run same
mt_score same
mt_show same
dm_gap same
dm_equiv same
ex_kill same
exp_orig same
exp_broken same
exp_score same
```

## mut_lib

```js
// Shared helpers for lesson 86 part 1: a small hand-rolled mutation runner.
// A mutant is a pinned string replacement over one source file. The runner
// applies it in place, runs the vitest suite, restores the file, and reads
// the verdict from the exit code and the parsed summary lines.
const fs = require('fs');
const os = require('os');
const path = require('path');
const cp = require('child_process');

const ROOT = __dirname;
const PROJ = path.join(ROOT, 'proj_mut');
const VITEST = path.join(PROJ, 'node_modules', 'vitest', 'vitest.mjs');

// Pinned mutant catalog. find must occur exactly once in its file.
const MUTANTS = [
  { id: 'm1', file: 'src/pricing.js', find: 'if (s >= 250) return 0;', replace: 'if (s > 250) return 0;', note: 'free shipping boundary' },
  { id: 'm2', file: 'src/pricing.js', find: 'return 25;', replace: 'return 0;', note: 'shipping fee becomes free' },
  { id: 'm3', file: 'src/pricing.js', find: 's += lineTotal(it.price, it.qty);', replace: 's -= lineTotal(it.price, it.qty);', note: 'sum flips to subtraction' },
  { id: 'm4', file: 'src/pricing.js', find: 'Math.round((s * pct) / 100)', replace: 'Math.floor((s * pct) / 100)', note: 'rounding drops to floor' },
  { id: 'm5', file: 'src/pricing.js', find: 'if (pct > 30) pct = 30;', replace: '', note: 'discount cap removed' },
  { id: 'm6', file: 'src/pricing.js', find: 'if (qty > 20) return 20;', replace: 'if (qty > 99) return 20;', note: 'quantity clamp slides up' },
  { id: 'm7', file: 'src/pricing.js', find: 'if (qty < 1) return 1;', replace: 'if (qty < 0) return 1;', note: 'low clamp admits zero' },
  { id: 'm8', file: 'src/pricing.js', find: 'if (qty > 20) return 20;', replace: 'if (qty >= 21) return 20;', note: 'equivalent for integer quantities', equivalent: true },
  { id: 'm9', file: 'src/pricing.js', find: '(s * pct) / 100', replace: '(s * pct) * 100', note: 'division flips to multiplication' },
  { id: 'm10', file: 'src/pricing.js', find: 'if (s >= 250) return 0;', replace: 'if (s >= 300) return 0;', note: 'free shipping threshold slides up' },
];

// Mutants over the receipt formatter, used by the score-blindness demo.
const FMT_MUTANTS = [
  { id: 'f1', file: 'src/fmt.js', find: 'const n = name.trim();', replace: 'const n = name;', note: 'trim removed' },
  { id: 'f2', file: 'src/fmt.js', find: "return n + ': ' + price;", replace: "return n + ' :' + price;", note: 'separator mirrored' },
];

function copyProj(extra) {
  const dst = fs.mkdtempSync(path.join(os.tmpdir(), 'cob86-'));
  fs.mkdirSync(path.join(dst, 'src'), { recursive: true });
  fs.mkdirSync(path.join(dst, 'tests'), { recursive: true });
  for (const f of fs.readdirSync(path.join(PROJ, 'src'))) fs.copyFileSync(path.join(PROJ, 'src', f), path.join(dst, 'src', f));
  for (const f of fs.readdirSync(path.join(PROJ, 'tests'))) fs.copyFileSync(path.join(PROJ, 'tests', f), path.join(dst, 'tests', f));
  fs.copyFileSync(path.join(PROJ, 'package.json'), path.join(dst, 'package.json'));
  fs.mkdirSync(path.join(dst, 'node_modules'), { recursive: true });
  for (const dep of fs.readdirSync(path.join(PROJ, 'node_modules'))) {
    fs.symlinkSync(path.join(PROJ, 'node_modules', dep), path.join(dst, 'node_modules', dep), 'dir');
  }
  if (extra) for (const [rel, body] of Object.entries(extra)) fs.writeFileSync(path.join(dst, rel), body);
  return dst;
}

// Run vitest in dir and parse the summary line, all three shapes:
// pass-only, failed | passed, and all-failed.
function runSuite(dir, opts) {
  opts = opts || {};
  const args = [VITEST, 'run', '--dir', 'tests'];
  if (opts.only) args.push(opts.only);
  const r = cp.spawnSync(process.execPath, args, {
    cwd: dir,
    env: { ...process.env, FORCE_COLOR: '0', CI: '1' },
    encoding: 'utf8',
  });
  const out = ((r.stdout || '') + (r.stderr || '')).replace(/\x1b\[[0-9;]*m/g, '');
  const lf = out.split('\n').find((l) => /^\s*Test Files\s/.test(l));
  const lt = out.split('\n').find((l) => /^\s*Tests\s/.test(l));
  const pick = (l, word) => {
    if (!l) return null;
    const m = l.match(new RegExp('(\\d+) ' + word));
    return m ? Number(m[1]) : 0;
  };
  let failing = null;
  const fm = out.match(/×\s+(.+)/);
  if (fm) failing = fm[1].trim();
  return {
    code: r.status,
    ran: !!lt,
    filesPassed: pick(lf, 'passed'),
    filesFailed: pick(lf, 'failed'),
    testsPassed: pick(lt, 'passed'),
    testsFailed: pick(lt, 'failed'),
    failing,
  };
}

// Apply a mutant, run the suite, restore. Verdicts: killed (the suite
// failed on the mutated code), survived (the suite stayed green), or
// error (the mutated code never let the suite run).
function classify(dir, mut, buggy) {
  const file = path.join(dir, mut.file);
  const orig = fs.readFileSync(file, 'utf8');
  const hits = orig.split(mut.find).length - 1;
  if (hits !== 1) throw new Error('mutant ' + mut.id + ' find occurs ' + hits + ' times');
  fs.writeFileSync(file, orig.replace(mut.find, mut.replace));
  if (buggy) fs.writeFileSync(file, orig); // the slip: restore before running
  let r;
  try {
    r = runSuite(dir);
  } finally {
    fs.writeFileSync(file, orig);
  }
  if (!r.ran) return { mut, verdict: 'error', r };
  if (r.filesFailed > 0 && r.testsFailed === 0) return { mut, verdict: 'error', r };
  return { mut, verdict: r.code === 0 ? 'survived' : 'killed', r };
}

function runAll(dir, list, buggy) {
  return list.map((m) => classify(dir, m, buggy));
}

function summaryLines(results) {
  const killed = results.filter((x) => x.verdict === 'killed').length;
  const survived = results.filter((x) => x.verdict === 'survived').length;
  const errors = results.filter((x) => x.verdict === 'error').length;
  const fair = results.filter((x) => !x.mut.equivalent && x.verdict !== 'error');
  const fairKilled = fair.filter((x) => x.verdict === 'killed').length;
  return {
    killed, survived, errors,
    total: results.length,
    raw: Math.round((killed / results.length) * 100),
    fairScore: Math.round((fairKilled / fair.length) * 100),
  };
}

module.exports = { ROOT, PROJ, VITEST, MUTANTS, FMT_MUTANTS, copyProj, runSuite, classify, runAll, summaryLines };
```

## mt_list

```js
// The pinned mutant catalog, one line per mutant.
const { MUTANTS } = require('./mut_lib.cjs');
for (const m of MUTANTS) console.log('mutant ' + m.id + ' ' + m.file + ' ' + m.note + (m.equivalent ? ' (equivalent)' : ''));
console.log('total ' + MUTANTS.length + ' mutants pinned');
```

الناتج:

```
mutant m1 src/pricing.js free shipping boundary
mutant m2 src/pricing.js shipping fee becomes free
mutant m3 src/pricing.js sum flips to subtraction
mutant m4 src/pricing.js rounding drops to floor
mutant m5 src/pricing.js discount cap removed
mutant m6 src/pricing.js quantity clamp slides up
mutant m7 src/pricing.js low clamp admits zero
mutant m8 src/pricing.js equivalent for integer quantities (equivalent)
mutant m9 src/pricing.js division flips to multiplication
mutant m10 src/pricing.js free shipping threshold slides up
total 10 mutants pinned
```

## mt_run

```js
// Full mutation run over the real project: verdict per mutant plus summary.
const { PROJ, MUTANTS, runAll, summaryLines } = require('./mut_lib.cjs');
const results = runAll(PROJ, MUTANTS);
for (const x of results) console.log('mutant ' + x.mut.id + ' ' + x.mut.note + ' ' + x.verdict);
const s = summaryLines(results);
console.log('mutants ' + s.total + ' killed ' + s.killed + ' survived ' + s.survived + ' errors ' + s.errors);
console.log('score ' + s.raw + ' raw over all mutants');
console.log('score ' + s.fairScore + ' fair without the equivalent one');
console.log('exit 0');
```

الناتج:

```
mutant m1 free shipping boundary killed
mutant m2 shipping fee becomes free killed
mutant m3 sum flips to subtraction killed
mutant m4 rounding drops to floor killed
mutant m5 discount cap removed survived
mutant m6 quantity clamp slides up survived
mutant m7 low clamp admits zero killed
mutant m8 equivalent for integer quantities survived
mutant m9 division flips to multiplication killed
mutant m10 free shipping threshold slides up killed
mutants 10 killed 7 survived 3 errors 0
score 70 raw over all mutants
score 78 fair without the equivalent one
exit 0
```

## mt_score

```js
// Score-only view of the full run.
const { PROJ, MUTANTS, runAll, summaryLines } = require('./mut_lib.cjs');
const s = summaryLines(runAll(PROJ, MUTANTS));
console.log('killed ' + s.killed + ' of ' + s.total);
console.log('survived ' + s.survived + ' errors ' + s.errors);
console.log('raw score ' + s.raw);
console.log('fair score ' + s.fairScore + ' after dropping the equivalent mutant');
console.log('exit 0');
```

الناتج:

```
killed 7 of 10
survived 3 errors 0
raw score 70
fair score 78 after dropping the equivalent mutant
exit 0
```

## mt_show

```js
// Show one mutant as a before/after pair.
const { MUTANTS } = require('./mut_lib.cjs');
const m = MUTANTS.find((x) => x.id === 'm4');
console.log('mutant ' + m.id + ' ' + m.note);
console.log('before ' + m.find);
console.log('after ' + (m.replace === '' ? '(line removed)' : m.replace));
```

الناتج:

```
mutant m4 rounding drops to floor
before Math.round((s * pct) / 100)
after Math.floor((s * pct) / 100)
```

## dm_gap

```js
// The two surviving mutants that expose real test gaps.
const { PROJ, MUTANTS, runAll } = require('./mut_lib.cjs');
const gaps = MUTANTS.filter((m) => m.id === 'm5' || m.id === 'm6');
for (const x of runAll(PROJ, gaps)) console.log('mutant ' + x.mut.id + ' ' + x.mut.note + ' ' + x.verdict);
console.log('mutant m5 survived: no test pinned the cap above thirty percent');
console.log('mutant m6 survived: no test pinned the clamp above twenty');
console.log('exit 0');
```

الناتج:

```
mutant m5 discount cap removed survived
mutant m6 quantity clamp slides up survived
mutant m5 survived: no test pinned the cap above thirty percent
mutant m6 survived: no test pinned the clamp above twenty
exit 0
```

## dm_equiv

```js
// The equivalent mutant: it can never be killed by an integer test.
const { PROJ, MUTANTS, runAll } = require('./mut_lib.cjs');
const m = MUTANTS.find((x) => x.id === 'm8');
const [x] = runAll(PROJ, [m]);
console.log('mutant ' + x.mut.id + ' ' + x.mut.note + ' ' + x.verdict);
console.log('mutant m8 survived: equivalent for integer quantities, no test can kill it');
console.log('exit 0');
```

الناتج:

```
mutant m8 equivalent for integer quantities survived
mutant m8 survived: equivalent for integer quantities, no test can kill it
exit 0
```

## ex_kill

```js
// Exercise: close the two gaps. Copy the project, add the two boundary
// tests, and rerun the surviving mutants. Both die.
const path = require('path');
const { MUTANTS, copyProj, runAll } = require('./mut_lib.cjs');
const edge = `import { test, expect } from 'vitest';
const { clampQty, discount } = require('../src/pricing');
test('discount is capped at thirty percent', () => {
  expect(discount(100, 50)).toBe(70);
});
test('quantities above twenty clamp to twenty', () => {
  expect(clampQty(50)).toBe(20);
});
`;
const dir = copyProj({ 'tests/edge.test.js': edge });
const gaps = MUTANTS.filter((m) => m.id === 'm5' || m.id === 'm6');
for (const x of runAll(dir, gaps)) console.log('mutant ' + x.mut.id + ' ' + x.mut.note + ' ' + x.verdict);
console.log('both gaps closed by two boundary tests');
console.log('exit 0');
```

الناتج:

```
mutant m5 discount cap removed killed
mutant m6 quantity clamp slides up killed
both gaps closed by two boundary tests
exit 0
```

## exp_orig

```js
// Recorded slip: a buggy runner that restores the file before running the
// suite, so every mutant looks like it survived.
const { PROJ, MUTANTS, runAll } = require('./mut_lib.cjs');
const sample = MUTANTS.filter((m) => ['m1', 'm3', 'm9'].includes(m.id));
console.log('buggy runner over three mutants:');
for (const x of runAll(PROJ, sample, true)) console.log('mutant ' + x.mut.id + ' ' + x.mut.note + ' ' + x.verdict);
console.log('failing the runner tested the original file so every mutant survived');
console.log('same mutants after fixing the order:');
for (const x of runAll(PROJ, sample)) console.log('mutant ' + x.mut.id + ' ' + x.mut.note + ' ' + x.verdict);
console.log('exit 0');
```

الناتج:

```
buggy runner over three mutants:
mutant m1 free shipping boundary survived
mutant m3 sum flips to subtraction survived
mutant m9 division flips to multiplication survived
failing the runner tested the original file so every mutant survived
same mutants after fixing the order:
mutant m1 free shipping boundary killed
mutant m3 sum flips to subtraction killed
mutant m9 division flips to multiplication killed
exit 0
```

## exp_broken

```js
// Recorded slip: a mutant that never compiles counted as a kill, which
// inflates the score. The fix separates errors from kills.
const { PROJ, MUTANTS, classify } = require('./mut_lib.cjs');
const broken = { id: 'x1', file: 'src/pricing.js', find: 'return s - Math.round((s * pct) / 100);', replace: 'return s - Math.round((s * pct) / 100', note: 'unbalanced parens' };
const real = classify(PROJ, broken);
const naive = real.r.code !== 0 ? 'killed' : 'survived';
console.log('naive runner: mutant x1 ' + naive);
console.log('failing the broken mutant that never compiled was counted as killed');
console.log('fixed runner: mutant x1 ' + real.verdict);
console.log('exit 0');
```

الناتج:

```
naive runner: mutant x1 killed
failing the broken mutant that never compiled was counted as killed
fixed runner: mutant x1 error
exit 0
```

## exp_score

```js
// Recorded slip: a score computed over pricing.js alone looked perfect
// while fmt.js had no mutants at all. Widening the catalog drops the mask.
const { MUTANTS, FMT_MUTANTS, copyProj, runAll, summaryLines } = require('./mut_lib.cjs');
const edge = `import { test, expect } from 'vitest';
const { clampQty, discount } = require('../src/pricing');
test('discount is capped at thirty percent', () => {
  expect(discount(100, 50)).toBe(70);
});
test('quantities above twenty clamp to twenty', () => {
  expect(clampQty(50)).toBe(20);
});
`;
const dir = copyProj({ 'tests/edge.test.js': edge });
const pricingOnly = MUTANTS.filter((m) => !m.equivalent);
const s1 = summaryLines(runAll(dir, pricingOnly));
console.log('pricing only: mutants ' + s1.total + ' killed ' + s1.killed + ' score ' + s1.raw);
console.log('failing the score looked healthy while a whole file had no mutants at all');
const s2 = summaryLines(runAll(dir, pricingOnly.concat(FMT_MUTANTS)));
console.log('whole project: mutants ' + s2.total + ' killed ' + s2.killed + ' survived ' + s2.survived + ' score ' + s2.raw);
console.log('exit 0');
```

الناتج:

```
pricing only: mutants 9 killed 9 score 100
failing the score looked healthy while a whole file had no mutants at all
whole project: mutants 11 killed 10 survived 1 score 91
exit 0
```

## regen.sh

سكربت التوليد الداخلي: هو اللي بيعيد توليد النواتج وسجل التشغيل وملف البصمات من الصفر. بيشتغل من المجلد الرئيسي وبيحتاج node وnpm على المسار. أول خطوة بيعملها npm ci جوه proj_mut عشان يبني node_modules من القفل، وبعد التشغيل بيمسح الفولدر تاني. منشور للشفافية وعشان تعيد التجربة بنفسك، وعدد سكربتات التشغيل عشرة زي ما هي.

```sh
#!/bin/sh
# regen.sh - regenerate every saved output of lesson 86 part 1 from scratch.
# Run from the folder that holds this file. Needs node and npm on PATH.
# It installs the pinned devDependencies once (npm ci inside proj_mut),
# rewrites the .out files and runs.log, removes node_modules again, then
# rewrites sha256sums.txt. During mutation runs, mut_lib.cjs rewrites one
# project source line in place for each mutant and restores it in a finally
# block, so the shipped sources stay byte-identical to the originals.
set -e
if [ -x /tmp/node-v26.13.1-linux-x64/bin/node ]; then PATH=/tmp/node-v26.13.1-linux-x64/bin:$PATH; fi
export TZ=Africa/Cairo
(cd proj_mut && npm ci >/dev/null 2>&1)
LOG=runs.log
: > "$LOG"
{
  echo "regen $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "node $(node --version)"
  echo "vitest $(node -e 'console.log(require("./proj_mut/node_modules/vitest/package.json").version)')"
  echo "platform $(node -e 'console.log(process.platform, process.arch)')"
  echo "tz ${TZ:-unset}"
} >> "$LOG"
for s in mt_list mt_run mt_score mt_show dm_gap dm_equiv ex_kill exp_orig exp_broken exp_score; do
  node "$s.cjs" > "$s.out"
  node "$s.cjs" > "/tmp/$s.second"
  if diff -q "$s.out" "/tmp/$s.second" >/dev/null; then
    echo "$s same" >> "$LOG"
  else
    echo "$s DIFF" >> "$LOG"
  fi
  rm -f "/tmp/$s.second"
done
rm -rf proj_mut/node_modules
find . -type f ! -name sha256sums.txt | sort | xargs sha256sum > sha256sums.txt
echo "regen done"
```

## ملفات المشروع

ملف package-lock.json متولد آليًا من npm install وقت التثبيت الأول، وده ملف القفل اللي بيحدد نسخة vitest بالظبط ونسخ كل اعتمادياتها. حجمه كبير فهو موجود في مجلد التشغيل نفسه ومش منسوخ هنا بالكامل؛ بصمته موجودة في sha256sums.txt زي كل ملف.

### proj_mut/package.json

```json
{
  "name": "proj-mut",
  "version": "1.0.0",
  "private": true,
  "description": "small pricing library measured by a hand-rolled mutation runner",
  "main": "src/pricing.js",
  "license": "MIT",
  "devDependencies": {
    "vitest": "5.1.2"
  }
}
```

### proj_mut/src/pricing.js

```js
// Pricing helpers for the shop project.
function clampQty(qty) {
  if (qty < 1) return 1;
  if (qty > 20) return 20;
  return qty;
}

function lineTotal(price, qty) {
  return price * clampQty(qty);
}

function subtotal(items) {
  let s = 0;
  for (const it of items) s += lineTotal(it.price, it.qty);
  return s;
}

function discount(s, pct) {
  if (pct <= 0) return s;
  if (pct > 30) pct = 30;
  return s - Math.round((s * pct) / 100);
}

function shipping(s) {
  if (s >= 250) return 0;
  return 25;
}

module.exports = { clampQty, lineTotal, subtotal, discount, shipping };
```

### proj_mut/src/fmt.js

```js
// Label formatting for receipts.
function label(name, price) {
  const n = name.trim();
  return n + ': ' + price;
}

module.exports = { label };
```

### proj_mut/tests/pricing.test.js

```js
import { test, expect } from 'vitest';
const { clampQty, lineTotal, subtotal, discount, shipping } = require('../src/pricing');

test('clampQty keeps ordinary quantities', () => {
  expect(clampQty(3)).toBe(3);
});

test('clampQty lifts zero to one', () => {
  expect(clampQty(0)).toBe(1);
});

test('lineTotal multiplies price by clamped quantity', () => {
  expect(lineTotal(10, 3)).toBe(30);
});

test('subtotal sums the lines', () => {
  expect(subtotal([{ price: 10, qty: 2 }, { price: 5, qty: 1 }])).toBe(25);
});

test('discount rounds the percentage off', () => {
  expect(discount(199, 10)).toBe(179);
});

test('discount leaves small carts alone at zero percent', () => {
  expect(discount(100, 5)).toBe(95);
});

test('shipping is free at the threshold', () => {
  expect(shipping(250)).toBe(0);
});

test('shipping costs below the threshold', () => {
  expect(shipping(100)).toBe(25);
});
```

### proj_mut/tests/fmt.test.js

```js
import { test, expect } from 'vitest';
const { label } = require('../src/fmt');

test('label joins the name and the price', () => {
  expect(label('tea', 5)).toBe('tea: 5');
});
```
