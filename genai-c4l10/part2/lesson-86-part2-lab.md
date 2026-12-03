# الدرس ٨٦ الجزء الثاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء الثاني من الدرس مع الناتج بتاعه زي ما طلع من التشغيل.

كل الملفات اتشغّلت على node نسخة v26.13.1 وvitest نسخة 5.1.2 مثبتة بالظبط من package-lock.json، على Linux معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. المشروع proj_mut متسلم من غير فولدر node_modules: قبل أي تشغيل بتنفذ `npm ci` جوه فولدر المشروع مرة واحدة، والأمر ده بيبني الفولدر من ملف القفل بنفس النسخ المقفولة. سكربت إعادة التوليد regen.sh بيعمل الخطوة دي بنفسه في الأول، وبعد ما يخلص بيمسح الفولدر تاني عشان التسليم يفضل خفيف. كل سكربت من العشرة اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور العشرة same متسجلة في runs.log. كل سكربت بيشغّل مشغّل التحويل بتاع الجزء الأول على نسخة مؤقتة منفصلة من المشروع بتتساب في فولدر النظام المؤقت زي ما هي بعد ما السكربت يخلص، والأصل ما بيتلمسش خالص، ما عدا mr_ops اللي بيقرا الكاتالوج من غير أي تشغيل للاختبارات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله من غير node_modules، لأن الفولدر ده بيتولد من القفل ومش جزء من التسليم.

عدد ملفات التشغيل: بناء التقرير (mr_build) وقراءة الفرز (mr_read) وتوزيع العمليات (mr_ops) وعلامة المكافئ (dm_mark) والتشغيل التزايدي (dm_delta) وبوابة السكور (mt_gate) و4 تجارب مسجلة (exp_gate وexp_stale وexp_mark وexp_skip)، ولكل واحد ملف ناتج بنفس الاسم. المجلد كله فيه 31 ملف، وملف البصمات فيه 30 سطر (كل الملفات ما عدا نفسه). المكتبتين المشتركتين mut_lib.cjs وp2_lib.cjs مش ملفات تشغيل لوحدهم. كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا package-lock.json لحجمه وsha256sums.txt لأنه قايمته بتتقال.

## runs.log

```
regen 2026-12-02T18:55:27Z
node v26.13.1
vitest 5.1.2
platform linux x64
tz Africa/Cairo
mr_build same
mr_read same
mr_ops same
dm_mark same
dm_delta same
mt_gate same
exp_gate same
exp_stale same
exp_mark same
exp_skip same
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

## p2_lib

```js
// Shared helpers for lesson 86 part 2: reports, triage, marking and gates
// on top of the part 1 mutation runner.
const fs = require('fs');
const path = require('path');
const { MUTANTS, FMT_MUTANTS, copyProj, runSuite, runAll, summaryLines } = require('./mut_lib.cjs');

const ALL = MUTANTS.concat(FMT_MUTANTS);

// Three boundary tests that close every surviving gap from part 1:
// the discount cap above thirty, the clamp above twenty, and a padded label.
const EXTRA_TESTS = `import { test, expect } from 'vitest';
const { clampQty, discount } = require('../src/pricing');
const { label } = require('../src/fmt');

test('discount caps the percentage at thirty', () => {
  expect(discount(100, 50)).toBe(70);
});

test('clampQty clamps quantities above twenty', () => {
  expect(clampQty(30)).toBe(20);
});

test('label trims padded names', () => {
  expect(label(' tea ', 5)).toBe('tea: 5');
});
`;

function strengthen(dir) {
  fs.writeFileSync(path.join(dir, 'tests', 'gaps.test.js'), EXTRA_TESTS);
}

// Render a deterministic mutation report: one section per file, one line
// per mutant with its verdict and note, then a totals line.
function renderReport(results) {
  const byFile = {};
  for (const r of results) (byFile[r.mut.file] = byFile[r.mut.file] || []).push(r);
  const lines = ['# mutation report', ''];
  for (const file of Object.keys(byFile).sort()) {
    lines.push('## ' + file);
    for (const r of byFile[file]) {
      const tag = r.mut.equivalent ? 'equivalent' : r.verdict;
      lines.push('- ' + r.mut.id + ' ' + tag + ' ' + r.mut.note);
    }
    lines.push('');
  }
  const s = summaryLines(results);
  lines.push('totals: killed ' + s.killed + ' survived ' + s.survived + ' errors ' + s.errors);
  return lines.join('\n') + '\n';
}

function writeReport(dir, results) {
  fs.writeFileSync(path.join(dir, 'report_mut.md'), renderReport(results));
}

// Survivors that need a decision: not equivalent, not an error.
function triage(results) {
  return results.filter((r) => r.verdict === 'survived' && !r.mut.equivalent);
}

module.exports = { ALL, EXTRA_TESTS, strengthen, renderReport, writeReport, triage, copyProj, runSuite, runAll, summaryLines };
```

## mr_build

```js
// mr_build: run the whole pinned catalog on a scratch copy and write the
// mutation report into the copy, then print the totals.
const { ALL, copyProj, runAll, writeReport, summaryLines } = require('./p2_lib.cjs');
const dir = copyProj();
const results = runAll(dir, ALL);
writeReport(dir, results);
const s = summaryLines(results);
console.log('report written: killed ' + s.killed + ' survived ' + s.survived + ' errors ' + s.errors);
console.log('raw score ' + s.raw);
console.log('fair score ' + s.fairScore + ' after dropping the equivalent mutant');
console.log('report written with a section per file and a totals line');
console.log('exit 0');
```

الناتج:

```
report written: killed 8 survived 4 errors 0
raw score 67
fair score 73 after dropping the equivalent mutant
report written with a section per file and a totals line
exit 0
```

## mr_read

```js
// mr_read: rebuild the report on a scratch copy and read back the triage
// view, one line per surviving mutant that still needs a decision.
const fs = require('fs');
const path = require('path');
const { ALL, copyProj, runAll, writeReport, triage } = require('./p2_lib.cjs');
const dir = copyProj();
const results = runAll(dir, ALL);
writeReport(dir, results);
const text = fs.readFileSync(path.join(dir, 'report_mut.md'), 'utf8');
console.log('report lines read back: ' + text.split('\n').filter(Boolean).length);
for (const r of triage(results)) console.log('triage survivor: ' + r.mut.id + ' ' + r.mut.note);
for (const r of results.filter((x) => x.mut.equivalent)) console.log('set aside as equivalent: ' + r.mut.id);
console.log('every survivor needs a kill, a mark, or a new test');
console.log('exit 0');
```

الناتج:

```
report lines read back: 16
triage survivor: m5 discount cap removed
triage survivor: m6 quantity clamp slides up
triage survivor: f1 trim removed
set aside as equivalent: m8
every survivor needs a kill, a mark, or a new test
exit 0
```

## mr_ops

```js
// mr_ops: operator histogram over the pinned catalog, no test runs at all.
// Each mutant is bucketed by the kind of code change it makes.
const { ALL } = require('./p2_lib.cjs');
const OPS = {
  m1: 'boundary', m6: 'boundary', m7: 'boundary', m8: 'boundary', m10: 'boundary',
  m2: 'constant', f2: 'constant',
  m3: 'arithmetic', m9: 'arithmetic',
  m4: 'rounding',
  m5: 'removal', f1: 'removal',
};
const counts = {};
for (const m of ALL) counts[OPS[m.id]] = (counts[OPS[m.id]] || 0) + 1;
for (const op of Object.keys(counts).sort()) console.log('operator ' + op + ': ' + counts[op] + ' mutants');
console.log('the catalog spans five operator kinds');
console.log('exit 0');
```

الناتج:

```
operator arithmetic: 2 mutants
operator boundary: 5 mutants
operator constant: 2 mutants
operator removal: 2 mutants
operator rounding: 1 mutants
the catalog spans five operator kinds
exit 0
```

## dm_mark

```js
// dm_mark: run the catalog once on a scratch copy, then mark the known
// equivalent mutant in an exclusions file and show the score moving.
const fs = require('fs');
const path = require('path');
const { ALL, copyProj, runAll, summaryLines } = require('./p2_lib.cjs');
const dir = copyProj();
const results = runAll(dir, ALL);
const before = summaryLines(results);
console.log('raw score ' + before.raw + ' over ' + before.total + ' mutants');
fs.writeFileSync(path.join(dir, 'exclusions.json'), JSON.stringify([{ id: 'm8', reason: 'same behavior for integer quantities' }], null, 2) + '\n');
console.log('marked m8 equivalent with a written reason');
console.log('fair score ' + before.fairScore + ' after the mark');
console.log('the mark moved the score without touching the suite');
console.log('exit 0');
```

الناتج:

```
raw score 67 over 12 mutants
marked m8 equivalent with a written reason
fair score 73 after the mark
the mark moved the score without touching the suite
exit 0
```

## dm_delta

```js
// dm_delta: incremental run. Only the files on the changed list get
// mutated; the rest of the catalog sits out.
const { MUTANTS, FMT_MUTANTS, copyProj, runAll, summaryLines } = require('./mut_lib.cjs');
const changed = ['src/pricing.js'];
const list = MUTANTS.concat(FMT_MUTANTS).filter((m) => changed.includes(m.file));
const dir = copyProj();
const results = runAll(dir, list);
const s = summaryLines(results);
console.log('changed files: ' + changed.join(', '));
console.log('ran ' + s.total + ' mutants, skipped ' + (MUTANTS.length + FMT_MUTANTS.length - s.total));
console.log('killed ' + s.killed + ' survived ' + s.survived + ' errors ' + s.errors);
console.log('only mutants over changed files ran');
console.log('exit 0');
```

الناتج:

```
changed files: src/pricing.js
ran 10 mutants, skipped 2
killed 7 survived 3 errors 0
only mutants over changed files ran
exit 0
```

## mt_gate

```js
// mt_gate: a mutation gate. The suite is judged on the fair score, the
// killed share after dropping equivalent mutants and errors. The gate
// fails the plain project and passes the strengthened one.
const { ALL, copyProj, strengthen, runAll, summaryLines } = require('./p2_lib.cjs');
const GATE = 80;
const base = copyProj();
const s1 = summaryLines(runAll(base, ALL));
console.log(s1.fairScore >= GATE
  ? 'gate passed: fair score ' + s1.fairScore + ' at or above ' + GATE
  : 'gate failed: fair score ' + s1.fairScore + ' below ' + GATE);
const strong = copyProj();
strengthen(strong);
const s2 = summaryLines(runAll(strong, ALL));
console.log(s2.fairScore >= GATE
  ? 'gate passed: fair score ' + s2.fairScore + ' at or above ' + GATE
  : 'gate failed: fair score ' + s2.fairScore + ' below ' + GATE);
console.log('the gate reads the fair score only');
console.log('exit 0');
```

الناتج:

```
gate failed: fair score 73 below 80
gate passed: fair score 100 at or above 80
the gate reads the fair score only
exit 0
```

## exp_gate

```js
// exp_gate: the mistake. The gate reads the raw score, which counts the
// equivalent mutant, so a suite that kills every fair mutant is rejected.
const { ALL, copyProj, strengthen, runAll, summaryLines } = require('./p2_lib.cjs');
const GATE = 95;
const strong = copyProj();
strengthen(strong);
const s = summaryLines(runAll(strong, ALL));
console.log('failing the gate counted the equivalent mutant in the score so a clean suite was rejected');
console.log('gate failed: raw score ' + s.raw + ' below ' + GATE);
console.log('fair score would be ' + s.fairScore);
console.log('exit 0');
```

الناتج:

```
failing the gate counted the equivalent mutant in the score so a clean suite was rejected
gate failed: raw score 92 below 95
fair score would be 100
exit 0
```

## exp_stale

```js
// exp_stale: the mistake. The report is read from a cache written before
// the gaps were closed, so the fresh kills never show up.
const fs = require('fs');
const path = require('path');
const { ALL, copyProj, strengthen, runAll, writeReport } = require('./p2_lib.cjs');
const dir = copyProj();
writeReport(dir, runAll(dir, ALL));
strengthen(dir);
const cached = fs.readFileSync(path.join(dir, 'report_mut.md'), 'utf8');
console.log('failing the report came from a cached run so the fresh kills never showed up');
for (const line of cached.split('\n')) if (line.startsWith('- ') && line.includes(' survived ')) console.log('cache still says:' + line);
console.log('exit 0');
```

الناتج:

```
failing the report came from a cached run so the fresh kills never showed up
cache still says:- f1 survived trim removed
cache still says:- m5 survived discount cap removed
cache still says:- m6 survived quantity clamp slides up
exit 0
```

## exp_mark

```js
// exp_mark: the mistake. A surviving mutant is marked equivalent on a
// hunch, the score climbs, and the real slip it found is ignored.
const { ALL, copyProj, runAll, summaryLines } = require('./p2_lib.cjs');
const dir = copyProj();
const results = runAll(dir, ALL);
const before = summaryLines(results);
for (const r of results) if (r.mut.id === 'm5') r.mut.equivalent = true;
const after = summaryLines(results);
console.log('failing the mutant was marked equivalent on a hunch and the real slip it found was ignored');
console.log('fair score moved ' + before.fairScore + ' to ' + after.fairScore + ' without a new test');
console.log('exit 0');
```

الناتج:

```
failing the mutant was marked equivalent on a hunch and the real slip it found was ignored
fair score moved 73 to 80 without a new test
exit 0
```

## exp_skip

```js
// exp_skip: the mistake. The changed-file list is stale: the formatter was
// edited too, but the incremental run mutates only the pricing file, so the
// formatter mutants never run.
const fs = require('fs');
const path = require('path');
const { MUTANTS, FMT_MUTANTS, copyProj, runAll, summaryLines } = require('./mut_lib.cjs');
const dir = copyProj();
const fmt = path.join(dir, 'src', 'fmt.js');
fs.writeFileSync(fmt, fs.readFileSync(fmt, 'utf8') + '// edited after the list was written\n');
const staleList = ['src/pricing.js'];
const list = MUTANTS.concat(FMT_MUTANTS).filter((m) => staleList.includes(m.file));
const s = summaryLines(runAll(dir, list));
console.log('failing the incremental run skipped a changed file so its mutants never ran');
console.log('ran ' + s.total + ' mutants over ' + staleList.join(', '));
console.log('mutants over src/fmt.js never ran');
console.log('exit 0');
```

الناتج:

```
failing the incremental run skipped a changed file so its mutants never ran
ran 10 mutants over src/pricing.js
mutants over src/fmt.js never ran
exit 0
```

## regen.sh

سكربت التوليد الداخلي: هو اللي بيعيد توليد النواتج وسجل التشغيل وملف البصمات من الصفر. بيشتغل من المجلد الرئيسي وبيحتاج node وnpm على المسار. أول خطوة بيعملها npm ci جوه proj_mut عشان يبني node_modules من القفل، وبعد التشغيل بيمسح الفولدر تاني. منشور للشفافية وعشان تعيد التجربة بنفسك، وعدد سكربتات التشغيل عشرة زي ما هي.

```sh
#!/bin/sh
# regen.sh - regenerate every saved output of lesson 86 part 2 from scratch.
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
for s in mr_build mr_read mr_ops dm_mark dm_delta mt_gate exp_gate exp_stale exp_mark exp_skip; do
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
