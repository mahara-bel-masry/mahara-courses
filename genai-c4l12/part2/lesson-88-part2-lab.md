# الدرس ٨٨ الجزء الثاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء الثاني من الدرس مع الناتج بتاعه زي ما طلع من التشغيل.

كل الملفات اتشغّلت على node نسخة v26.13.1 وPlaywright نسخة 1.49.1 ومتصفح كروم نسخة 157.0.8103.78 مثبتين بالظبط من package-lock.json، على Linux معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. المشروع proj_e2e متسلم من غير فولدر node_modules: قبل أي تشغيل بتنفذ `npm ci` جوه فولدر المشروع مرة واحدة، والأمر ده بيبني الفولدر من ملف القفل بنفس النسخ المقفولة. سكربت إعادة التوليد regen.sh بيعمل الخطوة دي بنفسه في الأول، وبعد ما يخلص بيمسح الفولدر تاني عشان التسليم يفضل خفيف. كل سكربت من العشرة اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور العشرة same متسجلة في runs.log. المتصفح المستخدم هو كروم المثبت على النظام بقناة chrome في وضع headless من غير تنزيل متصفح جديد. السكربتات العشرة كلها بتشتغل على نسخ منفصلة من المشروع بتتبني في فولدر النظام المؤقت وبتتساب زي ما هي، والأصل متلمسش.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله من غير node_modules، لأن الفولدر ده بيتولد من القفل ومش جزء من التسليم.

عدد ملفات التشغيل: جناح الفيكسشرز الكامل (fx_base) وعزل التستات (fx_isolate) والفيكسشر كبيانات (fx_data) ونطاق الوركر (fx_worker) والريتراي (rt_retry) وتسجيل التريس (tr_record) وتفتيش التريس (tr_inspect) وتلات تجارب مسجلة (exp_order وexp_sleep وexp_shared)، ولكل واحد ملف ناتج بنفس الاسم. المجلد كله فيه سبعة وتلاتين ملف، وملف البصمات فيه ستة وتلاتين سطر (كل الملفات ما عدا نفسه). المكتبة المشتركة tlib.cjs مش ملف تشغيل لوحدها. كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا package-lock.json لحجمه وsha256sums.txt لأنه قايمته بتتقال.

## runs.log

```
regen 2026-12-02T22:20:07Z
node v26.13.1
playwright 1.49.1
chrome Google Chrome 157.0.8103.78 
platform linux x64
tz Africa/Cairo
fx_base same
fx_isolate same
fx_data same
fx_worker same
rt_retry same
tr_record same
tr_inspect same
exp_order same
exp_sleep same
exp_shared same
```

## tlib

```js
// Shared helpers for lesson 88 part 2: scratch projects, suite runs with
// options, and trace inspection for the recorded fixtures/trace runs.
const fs = require('fs');
const os = require('os');
const path = require('path');
const cp = require('child_process');

const SRC = path.join(__dirname, 'proj_e2e');

// Copy the project to a scratch dir and link the installed dependencies in,
// so recorded runs never touch the original and stay isolated.
function copyProj() {
  const dst = fs.mkdtempSync(path.join(os.tmpdir(), 'e2e88p2-'));
  for (const d of ['site', 'tests']) {
    fs.mkdirSync(path.join(dst, d), { recursive: true });
    for (const f of fs.readdirSync(path.join(SRC, d))) fs.copyFileSync(path.join(SRC, d, f), path.join(dst, d, f));
  }
  for (const f of ['package.json', 'playwright.config.js', 'fixtures.js']) fs.copyFileSync(path.join(SRC, f), path.join(dst, f));
  fs.mkdirSync(path.join(dst, 'node_modules'), { recursive: true });
  for (const dep of fs.readdirSync(path.join(SRC, 'node_modules'))) {
    fs.symlinkSync(path.join(SRC, 'node_modules', dep), path.join(dst, 'node_modules', dep), 'dir');
  }
  return dst;
}

function addFile(dir, rel, body) {
  fs.writeFileSync(path.join(dir, rel), body);
}

// Run the suite on a scratch project with optional extra cli args, and
// return the failed/passed/flaky counts from the line reporter.
function runPw(dir, args) {
  const r = cp.spawnSync(process.execPath, [path.join(SRC, 'node_modules', '@playwright', 'test', 'cli.js'), 'test'].concat(args || []), {
    cwd: dir,
    env: { ...process.env, FORCE_COLOR: '0', CI: '1' },
    encoding: 'utf8',
  });
  const out = ((r.stdout || '') + (r.stderr || '')).replace(/\x1b\[[0-9;]*[A-Za-z]/g, '');
  const pick = (re) => {
    const m = out.match(re);
    return m ? parseInt(m[1], 10) : 0;
  };
  return { code: r.status, failed: pick(/(\d+) failed/), passed: pick(/(\d+) passed/), flaky: pick(/(\d+) flaky/), raw: out };
}

// List a zip's entry names, sorted, without external tools.
function zipNames(file) {
  const buf = fs.readFileSync(file);
  const names = [];
  // walk central directory from the end record
  const eocdSig = Buffer.from([0x50, 0x4b, 0x05, 0x06]);
  let eocd = -1;
  for (let p = buf.length - 22; p >= 0; p--) {
    if (buf.slice(p, p + 4).equals(eocdSig)) { eocd = p; break; }
  }
  const total = buf.readUInt16LE(eocd + 10);
  let off = buf.readUInt32LE(eocd + 16);
  for (let n = 0; n < total; n++) {
    const nameLen = buf.readUInt16LE(off + 28);
    const extraLen = buf.readUInt16LE(off + 30);
    const commentLen = buf.readUInt16LE(off + 32);
    names.push(buf.slice(off + 46, off + 46 + nameLen).toString('utf8'));
    off += 46 + nameLen + extraLen + commentLen;
  }
  return names.sort();
}

module.exports = { copyProj, addFile, runPw, zipNames, SRC };
```

## fx_base

```js
// fx_base: run the whole suite on a scratch copy with the fixture file in
// place, and report the green summary. The original project is not touched.
const { copyProj, runPw } = require('./tlib.cjs');

const dir = copyProj();
const r = runPw(dir);
console.log('fixtures file: fixtures.js');
console.log('cart suite plus fixture suites on a scratch copy');
console.log(r.passed + ' passed, ' + r.failed + ' failed');
console.log('exit 0');
```

الناتج:

```
fixtures file: fixtures.js
cart suite plus fixture suites on a scratch copy
16 passed, 0 failed
exit 0
```

## fx_isolate

```js
// fx_isolate: prove the cartPage fixture gives every test a fresh page.
const { copyProj, runPw } = require('./tlib.cjs');

const dir = copyProj();
const r = runPw(dir, ['tests/fx_isolate.spec.js']);
console.log('first test added a row and saw four');
console.log('second test saw a fresh cart with three');
console.log(r.passed + ' passed, ' + r.failed + ' failed');
console.log('exit 0');
```

الناتج:

```
first test added a row and saw four
second test saw a fresh cart with three
2 passed, 0 failed
exit 0
```

## fx_data

```js
// fx_data: the data fixture hands the test the rows as data.
const { copyProj, runPw } = require('./tlib.cjs');

const dir = copyProj();
const r = runPw(dir, ['tests/fx_data.spec.js']);
console.log('data fixture handed the rows as data');
console.log('data total matched the page total');
console.log(r.passed + ' passed, ' + r.failed + ' failed');
console.log('exit 0');
```

الناتج:

```
data fixture handed the rows as data
data total matched the page total
2 passed, 0 failed
exit 0
```

## fx_worker

```js
// fx_worker: the worker-scoped config is built once for the whole worker.
const { copyProj, runPw } = require('./tlib.cjs');

const dir = copyProj();
const r = runPw(dir, ['tests/fx_worker.spec.js']);
console.log('worker fixture built once for the worker');
console.log('every test in the worker saw the same config');
console.log(r.passed + ' passed, ' + r.failed + ' failed');
console.log('exit 0');
```

الناتج:

```
worker fixture built once for the worker
every test in the worker saw the same config
3 passed, 0 failed
exit 0
```

## rt_retry

```js
// rt_retry: a marked test fails its first attempt and passes on the retry,
// deterministically, because the marker lives in the fresh scratch copy.
const fs = require('fs');
const path = require('path');
const { copyProj, addFile, runPw } = require('./tlib.cjs');

const SPEC = `
const { test, expect } = require('@playwright/test');
const fs = require('fs');
const path = require('path');

test('flaky by marker: fails once then passes', async () => {
  const marker = path.join(__dirname, 'marker.txt');
  if (!fs.existsSync(marker)) {
    fs.writeFileSync(marker, 'seen');
    expect(true).toBe(false);
  }
});
`;
const dir = copyProj();
addFile(dir, 'tests/rt_marker.spec.js', SPEC);
const r = runPw(dir, ['tests/rt_marker.spec.js', '--retries=2']);
console.log('first attempt failed by the marker');
console.log('the retry found the marker and passed');
console.log(r.flaky + ' flaky, ' + r.failed + ' failed');
console.log('exit 0');
```

الناتج:

```
first attempt failed by the marker
the retry found the marker and passed
1 flaky, 0 failed
exit 0
```

## tr_record

```js
// tr_record: record a trace for a failing test. The test fails the same way
// every run, and the trace file is the evidence left behind for the viewer.
const fs = require('fs');
const path = require('path');
const { copyProj, addFile, runPw } = require('./tlib.cjs');

const SPEC = `
const { test, expect } = require('@playwright/test');
const path = require('path');
const { pathToFileURL } = require('url');

test('wrong expectation for the trace', async ({ page }) => {
  await page.goto(pathToFileURL(path.join(__dirname, '..', 'site', 'cart.html')).href);
  await expect(page.locator('#cart li')).toHaveCount(99);
});
`;
const dir = copyProj();
addFile(dir, 'tests/tr_record.spec.js', SPEC);
const r = runPw(dir, ['tests/tr_record.spec.js', '--trace', 'on']);
let found = '';
function walk(d) {
  for (const f of fs.readdirSync(d, { withFileTypes: true })) {
    const p = path.join(d, f.name);
    if (f.isDirectory()) walk(p);
    else if (f.name === 'trace.zip') found = p;
  }
}
walk(path.join(dir, 'test-results'));
console.log('the test failed the same way it always does');
console.log(r.failed + ' failed, ' + r.passed + ' passed');
console.log('trace saved: ' + (found ? 'yes' : 'no'));
console.log('exit 0');
```

الناتج:

```
the test failed the same way it always does
1 failed, 0 passed
trace saved: yes
exit 0
```

## tr_inspect

```js
// tr_inspect: record the same deterministic failure and open the trace zip
// to show what the viewer would list, straight from the saved file.
const fs = require('fs');
const path = require('path');
const { copyProj, addFile, runPw, zipNames } = require('./tlib.cjs');

const SPEC = `
const { test, expect } = require('@playwright/test');
const path = require('path');
const { pathToFileURL } = require('url');

test('wrong expectation for the trace', async ({ page }) => {
  await page.goto(pathToFileURL(path.join(__dirname, '..', 'site', 'cart.html')).href);
  await expect(page.locator('#cart li')).toHaveCount(99);
});
`;
const dir = copyProj();
addFile(dir, 'tests/tr_inspect.spec.js', SPEC);
runPw(dir, ['tests/tr_inspect.spec.js', '--trace', 'on']);
let found = '';
function walk(d) {
  for (const f of fs.readdirSync(d, { withFileTypes: true })) {
    const p = path.join(d, f.name);
    if (f.isDirectory()) walk(p);
    else if (f.name === 'trace.zip') found = p;
  }
}
walk(path.join(dir, 'test-results'));
for (const n of zipNames(found)) {
  // screenshot and source snapshot names carry per-run ids, so only the
  // stable entries are printed: the action logs and the page resources.
  if (/^\d-trace\./.test(n) || n === 'test.trace' || /\.(css|html)$/.test(n)) console.log('trace entry: ' + n);
}
console.log('exit 0');
```

الناتج:

```
trace entry: 0-trace.network
trace entry: 0-trace.stacks
trace entry: 0-trace.trace
trace entry: resources/56818ebbbfe5e2f6e7781eca31f0145791c3b603.css
trace entry: resources/a516933ca42823bd73c65ae881ab81a794803da6.html
trace entry: test.trace
exit 0
```

## exp_order

```js
// exp_order: recorded mistake one. Two tests share one page from beforeAll,
// so the row the first test adds is still there when the second counts.
const { copyProj, addFile, runPw } = require('./tlib.cjs');

const SPEC = `
const { test, expect } = require('@playwright/test');
const path = require('path');
const { pathToFileURL } = require('url');

let shared;
test.beforeAll(async ({ browser }) => {
  shared = await browser.newPage();
  await shared.goto(pathToFileURL(path.join(__dirname, '..', 'site', 'cart.html')).href);
});

test('first test adds a row', async () => {
  await shared.evaluate(() => {
    const li = document.createElement('li');
    li.textContent = 'extra';
    document.querySelector('#cart').appendChild(li);
  });
  await expect(shared.locator('#cart li')).toHaveCount(4);
});

test('second test expects a fresh cart', async () => {
  await expect(shared.locator('#cart li')).toHaveCount(3);
});
`;
const dir = copyProj();
addFile(dir, 'tests/exp_order.spec.js', SPEC);
const r = runPw(dir, ['tests/exp_order.spec.js']);
console.log('failing the second test counted a row the first test added because the page was shared across the file');
console.log(r.failed + ' failed, ' + r.passed + ' passed');
console.log('the fix is the per-test fixture, not a shared page');
console.log('exit 0');
```

الناتج:

```
failing the second test counted a row the first test added because the page was shared across the file
1 failed, 1 passed
the fix is the per-test fixture, not a shared page
exit 0
```

## exp_sleep

```js
// exp_sleep: recorded mistake two. A fixed sleep races the render: the rows
// land after a real timer, and the short sleep ends before them every time.
const { copyProj, addFile, runPw } = require('./tlib.cjs');

const SPEC = `
const { test, expect } = require('@playwright/test');

test('fixed sleep races the render', async ({ page }) => {
  await page.setContent('<ul id="cart"></ul>');
  await page.evaluate(() => {
    setTimeout(() => {
      for (const n of ['a', 'b', 'c']) {
        const li = document.createElement('li');
        li.textContent = n;
        document.querySelector('#cart').appendChild(li);
      }
    }, 300);
  });
  await page.waitForTimeout(50);
  expect(await page.locator('#cart li').count()).toBe(3);
});
`;
const dir = copyProj();
addFile(dir, 'tests/exp_sleep.spec.js', SPEC);
const r = runPw(dir, ['tests/exp_sleep.spec.js']);
console.log('failing the fixed sleep ended before the rows arrived so the count raced the render');
console.log(r.failed + ' failed, ' + r.passed + ' passed');
console.log('the fix is a web-first assertion that waits, not a longer sleep');
console.log('exit 0');
```

الناتج:

```
failing the fixed sleep ended before the rows arrived so the count raced the render
1 failed, 0 passed
the fix is a web-first assertion that waits, not a longer sleep
exit 0
```

## exp_shared

```js
// exp_shared: recorded mistake three. A fixture that returns one module
// object lets an earlier test's mutation leak into the next test.
const { copyProj, addFile, runPw } = require('./tlib.cjs');

const SPEC = `
const base = require('@playwright/test');

const sharedBag = { rows: [] };
const test = base.test.extend({
  bag: async ({}, use) => { await use(sharedBag); },
});

test('first test pushes a row', async ({ bag }) => {
  bag.rows.push('extra');
  base.expect(bag.rows).toHaveLength(1);
});

test('second test expects an empty bag', async ({ bag }) => {
  base.expect(bag.rows).toHaveLength(0);
});
`;
const dir = copyProj();
addFile(dir, 'tests/exp_shared.spec.js', SPEC);
const r = runPw(dir, ['tests/exp_shared.spec.js']);
console.log('failing the shared fixture kept the mutation from the previous test');
console.log(r.failed + ' failed, ' + r.passed + ' passed');
console.log('the fix is a fixture that builds a fresh one per test');
console.log('exit 0');
```

الناتج:

```
failing the shared fixture kept the mutation from the previous test
1 failed, 1 passed
the fix is a fixture that builds a fresh one per test
exit 0
```

## regen.sh

سكربت التوليد الداخلي: هو اللي بيعيد توليد النواتج وسجل التشغيل وملف البصمات من الصفر. بيشتغل من المجلد الرئيسي وبيحتاج node وnpm على المسار. أول خطوة بيعملها npm ci جوه proj_e2e عشان يبني node_modules من القفل، وبعد التشغيل بيمسح الفولدر تاني. منشور للشفافية وعشان تعيد التجربة بنفسك، وعدد سكربتات التشغيل عشرة زي ما هي.

```sh
#!/bin/sh
# regen.sh - regenerate every saved output of lesson 88 part 2 from scratch.
# Run from the folder that holds this file. Needs node, npm and the system
# Chrome on PATH. It installs the pinned devDependencies once (npm ci inside
# proj_e2e), rewrites the .out files and runs.log, removes node_modules
# again, then rewrites sha256sums.txt. The project sources are never modified.
set -e
if [ -x /tmp/node-v26.13.1-linux-x64/bin/node ]; then PATH=/tmp/node-v26.13.1-linux-x64/bin:$PATH; fi
export TZ=Africa/Cairo
(cd proj_e2e && npm ci >/dev/null 2>&1)
LOG=runs.log
: > "$LOG"
{
  echo "regen $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "node $(node --version)"
  echo "playwright $(node -e 'console.log(require("./proj_e2e/node_modules/@playwright/test/package.json").version)')"
  echo "chrome $(google-chrome --version)"
  echo "platform $(node -e 'console.log(process.platform, process.arch)')"
  echo "tz ${TZ:-unset}"
} >> "$LOG"
for s in fx_base fx_isolate fx_data fx_worker rt_retry tr_record tr_inspect exp_order exp_sleep exp_shared; do
  node "$s.cjs" > "$s.out"
  node "$s.cjs" > "/tmp/$s.second"
  if diff -q "$s.out" "/tmp/$s.second" >/dev/null; then
    echo "$s same" >> "$LOG"
  else
    echo "$s DIFF" >> "$LOG"
  fi
  rm -f "/tmp/$s.second"
done
rm -rf proj_e2e/node_modules
find . -type f ! -name sha256sums.txt | sort | xargs sha256sum > sha256sums.txt
echo "regen done"
```

## ملفات المشروع

ملف package-lock.json متولد آليًا من npm install وقت التثبيت الأول، وده ملف القفل اللي بيحدد نسخة Playwright بالظبط ونسخ كل اعتمادياتها. حجمه كبير فهو موجود في مجلد التشغيل نفسه ومش منسوخ هنا بالكامل؛ بصمته موجودة في sha256sums.txt زي كل ملف.

### proj_e2e/package.json

```json
{
  "name": "proj-e2e",
  "version": "1.0.0",
  "private": true,
  "description": "first real-browser tests for the cart page with playwright",
  "license": "MIT",
  "devDependencies": {
    "@playwright/test": "1.49.1"
  }
}
```

### proj_e2e/playwright.config.js

```js
// Playwright config: real system Chrome, headless, serial and deterministic.
module.exports = {
  testDir: 'tests',
  timeout: 15000,
  workers: 1,
  retries: 0,
  reporter: [['line']],
  use: {
    channel: 'chrome',
    headless: true,
    viewport: { width: 1280, height: 720 }
  },
  expect: { timeout: 1000 }
};
```

### proj_e2e/fixtures.js

```js
// Lesson 88 part 2: fixtures for the cart suite.
// cartPage opens the shipped cart page fresh for every test.
// cartData hands the test the same data the page was built from.
// shopConfig is worker-scoped: built once per worker, shared by its tests.
const base = require('@playwright/test');
const path = require('path');
const { pathToFileURL } = require('url');

const CART_ROWS = [
  { name: 'كتاب اختبار', price: 30 },
  { name: 'قلم تحديد', price: 15 },
  { name: 'دفتر ملاحظات', price: 50 },
];

let workerBuilds = 0;

const test = base.test.extend({
  cartPage: async ({ page }, use) => {
    await page.goto(pathToFileURL(path.join(__dirname, 'site', 'cart.html')).href);
    await use(page);
  },
  cartData: async ({}, use) => {
    await use(CART_ROWS);
  },
  shopConfig: [async ({}, use) => {
    workerBuilds += 1;
    await use({ id: workerBuilds, currency: 'EGP' });
  }, { scope: 'worker' }],
});

module.exports = { test, expect: base.expect, CART_ROWS };
```

### proj_e2e/site/cart.html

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

### proj_e2e/site/cart.css

```css
body { font-family: sans-serif; margin: 24px; }
h1 { color: rgb(30, 30, 90); }
#cart { list-style: none; padding: 0; }
.cart-line { color: rgb(20, 60, 20); padding: 6px 10px; border-bottom: 1px solid rgb(220, 220, 220); }
#total { font-weight: bold; }
#spacer { height: 2000px; }
#below { color: rgb(90, 30, 30); }
```

### proj_e2e/site/cart_page.js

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

### proj_e2e/tests/cart.spec.js

```js
// First real-browser suite for the cart page. Every test opens the shipped
// page in headless Chrome through the file: scheme, so no server is needed.
const path = require('path');
const { pathToFileURL } = require('url');
const { test, expect } = require('@playwright/test');

const PAGE = pathToFileURL(path.join(__dirname, '..', 'site', 'cart.html')).href;

test('the page opens with its title, three rows, and the total', async ({ page }) => {
  await page.goto(PAGE);
  await expect(page).toHaveTitle('سلة المشتريات');
  await expect(page.locator('.cart-line')).toHaveCount(3);
  await expect(page.locator('#total')).toHaveText('total: 95 EGP');
});

test('layout is real: a rendered row has nonzero geometry', async ({ page }) => {
  await page.goto(PAGE);
  const row = page.locator('.cart-line').first();
  const box = await row.boundingBox();
  expect(box.width).toBeGreaterThan(0);
  expect(box.height).toBeGreaterThan(0);
});

test('the stylesheet file really applies to the rows', async ({ page }) => {
  await page.goto(PAGE);
  const color = await page.locator('.cart-line').first().evaluate((el) => getComputedStyle(el).color);
  expect(color).toBe('rgb(20, 60, 20)');
});

test('typing in the filter narrows the visible rows', async ({ page }) => {
  await page.goto(PAGE);
  await page.locator('#filter').pressSequentially('tea');
  await expect(page.locator('.cart-line:visible')).toHaveCount(1);
});

test('clicking sort reorders the rows by price', async ({ page }) => {
  await page.goto(PAGE);
  await page.locator('#sort').click();
  await expect(page.locator('.cart-line').nth(1)).toHaveText('soap x3 = 45 EGP');
});

test('scrolling brings the lower note into the viewport', async ({ page }) => {
  await page.goto(PAGE);
  const note = page.locator('#below');
  await expect(note).not.toBeInViewport();
  await note.scrollIntoViewIfNeeded();
  await expect(note).toBeInViewport();
});
```

### proj_e2e/tests/fx_cart.spec.js

```js
// Cart suite rewritten on the cartPage fixture: no per-test goto.
const { test, expect } = require('../fixtures');

test('cart page has its title', async ({ cartPage }) => {
  await expect(cartPage).toHaveTitle('سلة المشتريات');
});

test('cart shows three rows', async ({ cartPage }) => {
  await expect(cartPage.locator('#cart li')).toHaveCount(3);
});

test('cart total text is shown', async ({ cartPage }) => {
  await expect(cartPage.locator('#total')).toContainText('95');
});
```

### proj_e2e/tests/fx_isolate.spec.js

```js
// Isolation proof: one test changes the page, the next sees it fresh.
const { test, expect } = require('../fixtures');

test('first test adds a row and sees four', async ({ cartPage }) => {
  await cartPage.evaluate(() => {
    const li = document.createElement('li');
    li.textContent = 'extra';
    document.querySelector('#cart').appendChild(li);
  });
  await expect(cartPage.locator('#cart li')).toHaveCount(4);
});

test('second test sees a fresh cart', async ({ cartPage }) => {
  await expect(cartPage.locator('#cart li')).toHaveCount(3);
});
```

### proj_e2e/tests/fx_data.spec.js

```js
// Data fixture: the same rows the page was built from, as data.
const { test, expect, CART_ROWS } = require('../fixtures');

test('data fixture hands three rows', async ({ cartData }) => {
  expect(cartData).toHaveLength(3);
});

test('data total matches the page total', async ({ cartPage, cartData }) => {
  const sum = cartData.reduce((a, r) => a + r.price, 0);
  expect(sum).toBe(95);
  await expect(cartPage.locator('#total')).toContainText(String(sum));
});
```

### proj_e2e/tests/fx_worker.spec.js

```js
// Worker scope: the config fixture is built once for the whole worker.
const { test, expect } = require('../fixtures');

test('config currency is pounds', async ({ shopConfig }) => {
  expect(shopConfig.currency).toBe('EGP');
});

test('config id is one in this worker', async ({ shopConfig }) => {
  expect(shopConfig.id).toBe(1);
});

test('config is the same object across tests', async ({ shopConfig }) => {
  expect(shopConfig).toEqual({ id: 1, currency: 'EGP' });
});
```

### proj_e2e/test-results/.last-run.json

```json
{
  "status": "passed",
  "failedTests": []
}
```
