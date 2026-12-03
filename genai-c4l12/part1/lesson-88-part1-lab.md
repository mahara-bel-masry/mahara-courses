# الدرس ٨٨ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الجزء الأول من الدرس مع الناتج بتاعه زي ما طلع من التشغيل.

كل الملفات اتشغّلت على node نسخة v26.13.1 وPlaywright نسخة 1.49.1 ومتصفح كروم نسخة 157.0.8103.78 مثبتين بالظبط من package-lock.json، على Linux معمارة 64 بت، بالمنطقة الزمنية بتاعت القاهرة، والتفاصيل في runs.log تحت. المشروع proj_e2e متسلم من غير فولدر node_modules: قبل أي تشغيل بتنفذ `npm ci` جوه فولدر المشروع مرة واحدة، والأمر ده بيبني الفولدر من ملف القفل بنفس النسخ المقفولة. سكربت إعادة التوليد regen.sh بيعمل الخطوة دي بنفسه في الأول، وبعد ما يخلص بيمسح الفولدر تاني عشان التسليم يفضل خفيف. كل سكربت من العشرة اتشغّل مرتين، والناتج التاني طابق الأول حرف بحرف، والسطور العشرة same متسجلة في runs.log. المتصفح المستخدم هو كروم المثبت على النظام بقناة chrome في وضع headless من غير تنزيل متصفح جديد. أربع سكربتات بتشتغل على نسخ منفصلة من المشروع بتتبني في فولدر النظام المؤقت وبتتساب زي ما هي، والأصل متلمسش: ex_grow بيضيف صفحة إتمام الشراء وجناحها على النسخة وبيشغّل جناح Playwright عليها، والتجارب التلاتة المسجلة exp_wait وexp_selector وexp_handle بيشغّلوا تستات مقصودة الوقوع على نسخهم. الست سكربتات الباقيين، اللي أسماؤهم بتبدأ بـpw_، بيقراوا ملفات المشروع زي ما هي من غير ما يغيروا فيها حاجة.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK. ملف البصمات بيغطي المجلد كله من غير node_modules، لأن الفولدر ده بيتولد من القفل ومش جزء من التسليم.

عدد ملفات التشغيل: فتح (pw_open) ومقاسات (pw_layout) ونمط محسوب (pw_style) ومراقب تقاطع (pw_observer) وكتابة (pw_type) وكليك (pw_click) ونمو صفحة على نسخة (ex_grow) و3 تجارب مسجلة (exp_wait وexp_selector وexp_handle)، ولكل واحد ملف ناتج بنفس الاسم. المجلد كله فيه 32 ملف، وملف البصمات فيه 31 سطر (كل الملفات ما عدا نفسه). المكتبة المشتركة e2e_lib.cjs مش ملف تشغيل لوحدها. كل ملف في المجلد منسوخ هنا نصًا بايت ببايت زي المشحون، ما عدا package-lock.json لحجمه وsha256sums.txt لأنه قايمته بتتقال.

## runs.log

```
regen 2026-12-02T18:50:27Z
node v26.13.1
playwright 1.49.1
chrome Google Chrome 157.0.8103.78 
platform linux x64
tz Africa/Cairo
pw_open same
pw_layout same
pw_style same
pw_observer same
pw_type same
pw_click same
ex_grow same
exp_wait same
exp_selector same
exp_handle same
```

## e2e_lib

```js
// Shared helpers for lesson 88 part 1: open the shipped cart page in real
// headless Chrome, and scratch-project helpers for the recorded runs.
const fs = require('fs');
const os = require('os');
const path = require('path');
const cp = require('child_process');
const { pathToFileURL } = require('url');
const { chromium } = require('./proj_e2e/node_modules/@playwright/test');

const SRC = path.join(__dirname, 'proj_e2e');

function pageUrl() {
  return pathToFileURL(path.join(SRC, 'site', 'cart.html')).href;
}

async function openPage() {
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
  await page.goto(pageUrl());
  return { browser, page };
}

// Copy the project to a scratch dir and link the installed dependencies in,
// so recorded runs never touch the original and stay isolated.
function copyProj() {
  const dst = fs.mkdtempSync(path.join(os.tmpdir(), 'e2e88-'));
  for (const d of ['site', 'tests']) {
    fs.mkdirSync(path.join(dst, d), { recursive: true });
    for (const f of fs.readdirSync(path.join(SRC, d))) fs.copyFileSync(path.join(SRC, d, f), path.join(dst, d, f));
  }
  for (const f of ['package.json', 'playwright.config.js']) fs.copyFileSync(path.join(SRC, f), path.join(dst, f));
  fs.mkdirSync(path.join(dst, 'node_modules'), { recursive: true });
  for (const dep of fs.readdirSync(path.join(SRC, 'node_modules'))) {
    fs.symlinkSync(path.join(SRC, 'node_modules', dep), path.join(dst, 'node_modules', dep), 'dir');
  }
  fs.mkdirSync(path.join(dst, 'node_modules', '.bin'), { recursive: true });
  return dst;
}

function addFile(dir, rel, body) {
  fs.writeFileSync(path.join(dir, rel), body);
}

// Run the suite on a scratch project and return the failed/passed counts.
function runPw(dir) {
  const r = cp.spawnSync(process.execPath, [path.join(SRC, 'node_modules', '@playwright', 'test', 'cli.js'), 'test'], {
    cwd: dir,
    env: { ...process.env, FORCE_COLOR: '0', CI: '1' },
    encoding: 'utf8',
  });
  const out = ((r.stdout || '') + (r.stderr || '')).replace(/\x1b\[[0-9;]*[A-Za-z]/g, '');
  const pick = (re) => {
    const m = out.match(re);
    return m ? parseInt(m[1], 10) : 0;
  };
  return { code: r.status, failed: pick(/(\d+) failed/), passed: pick(/(\d+) passed/) };
}

module.exports = { pageUrl, openPage, copyProj, addFile, runPw };
```

## pw_open

```js
// pw_open: launch real headless Chrome, open the shipped cart page, and
// read what is actually rendered.
const { openPage } = require('./e2e_lib.cjs');
(async () => {
  const { browser, page } = await openPage();
  console.log('title: ' + (await page.title()));
  console.log('rows: ' + (await page.locator('.cart-line').count()));
  console.log('total: ' + (await page.locator('#total').textContent()));
  console.log('exit 0');
  await browser.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
```

الناتج:

```
title: سلة المشتريات
rows: 3
total: total: 95 EGP
exit 0
```

## pw_layout

```js
// pw_layout: the geometry that read as zero in the fake document is real
// here. Values are rounded pixel measurements from the actual layout pass.
const { openPage } = require('./e2e_lib.cjs');
(async () => {
  const { browser, page } = await openPage();
  const row = page.locator('.cart-line').first();
  const box = await row.boundingBox();
  console.log('row box: width ' + Math.round(box.width) + ' height ' + Math.round(box.height));
  console.log('a real layout pass computed these, they are not zeros');
  console.log('exit 0');
  await browser.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
```

الناتج:

```
row box: width 1232 height 31
a real layout pass computed these, they are not zeros
exit 0
```

## pw_style

```js
// pw_style: the linked stylesheet is fetched and applied for real, so the
// computed colors are the ones the file declares.
const { openPage } = require('./e2e_lib.cjs');
(async () => {
  const { browser, page } = await openPage();
  const color = await page.locator('.cart-line').first().evaluate((el) => getComputedStyle(el).color);
  const heading = await page.locator('h1').first().evaluate((el) => getComputedStyle(el).color);
  console.log('row color from cart.css: ' + color);
  console.log('heading color from cart.css: ' + heading);
  console.log('the sheet file was fetched and applied for real');
  console.log('exit 0');
  await browser.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
```

الناتج:

```
row color from cart.css: rgb(20, 60, 20)
heading color from cart.css: rgb(30, 30, 90)
the sheet file was fetched and applied for real
exit 0
```

## pw_observer

```js
// pw_observer: a real IntersectionObserver watches the lower note and fires
// when scrolling brings it into view.
const { openPage } = require('./e2e_lib.cjs');
(async () => {
  const { browser, page } = await openPage();
  await page.evaluate(() => {
    window.__seen = false;
    new IntersectionObserver((es) => { if (es[0].isIntersecting) window.__seen = true; }).observe(document.getElementById('below'));
  });
  console.log('observer fired before scrolling: ' + (await page.evaluate(() => window.__seen)));
  await page.locator('#below').scrollIntoViewIfNeeded();
  await page.waitForFunction(() => window.__seen === true);
  console.log('observer fired after scrolling: ' + (await page.evaluate(() => window.__seen)));
  console.log('exit 0');
  await browser.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
```

الناتج:

```
observer fired before scrolling: false
observer fired after scrolling: true
exit 0
```

## pw_type

```js
// pw_type: real keyboard input drives the live filter on the page.
const { openPage } = require('./e2e_lib.cjs');
(async () => {
  const { browser, page } = await openPage();
  await page.locator('#filter').pressSequentially('tea', { delay: 20 });
  console.log('visible rows after typing tea: ' + (await page.locator('.cart-line:visible').count()));
  await page.locator('#filter').fill('');
  console.log('visible rows after clearing: ' + (await page.locator('.cart-line:visible').count()));
  console.log('exit 0');
  await browser.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
```

الناتج:

```
visible rows after typing tea: 1
visible rows after clearing: 3
exit 0
```

## pw_click

```js
// pw_click: a real click on the sort button reorders the rendered rows.
const { openPage } = require('./e2e_lib.cjs');
(async () => {
  const { browser, page } = await openPage();
  console.log('second row before sorting: ' + (await page.locator('.cart-line').nth(1).textContent()));
  await page.locator('#sort').click();
  console.log('second row after sorting: ' + (await page.locator('.cart-line').nth(1).textContent()));
  console.log('exit 0');
  await browser.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
```

الناتج:

```
second row before sorting: rice x1 = 30 EGP
second row after sorting: soap x3 = 45 EGP
exit 0
```

## ex_grow

```js
// ex_grow: grow the project on a scratch copy: a checkout page with its own
// two tests, then the whole suite runs there. The original is never touched.
const { copyProj, addFile, runPw } = require('./e2e_lib.cjs');
const dir = copyProj();
addFile(dir, 'site/checkout.html', `<!doctype html>
<html lang="ar">
<head>
<meta charset="utf-8">
<title>اتمام الشراء</title>
</head>
<body>
<h1>اتمام الشراء</h1>
<button id="pay" type="button">pay now</button>
<p id="done" hidden>order placed</p>
<script>
document.getElementById('pay').addEventListener('click', function () {
  document.getElementById('done').hidden = false;
});
</script>
</body>
</html>
`);
addFile(dir, 'tests/checkout.spec.js', `const path = require('path');
const { pathToFileURL } = require('url');
const { test, expect } = require('@playwright/test');

const PAGE = pathToFileURL(path.join(__dirname, '..', 'site', 'checkout.html')).href;

test('paying reveals the confirmation note', async ({ page }) => {
  await page.goto(PAGE);
  await page.locator('#pay').click();
  await expect(page.locator('#done')).toBeVisible();
});

test('the confirmation note says the order was placed', async ({ page }) => {
  await page.goto(PAGE);
  await page.locator('#pay').click();
  await expect(page.locator('#done')).toHaveText('order placed');
});
`);
const r = runPw(dir);
console.log('checkout page added on a scratch copy');
console.log('suite says: ' + r.passed + ' passed');
console.log('a new page grew with its tests beside it');
console.log('exit 0');
```

الناتج:

```
checkout page added on a scratch copy
suite says: 8 passed
a new page grew with its tests beside it
exit 0
```

## exp_wait

```js
// exp_wait: the mistake. The test counts the rows right after the click, so
// the update that lands three hundred milliseconds later is not there yet.
const { copyProj, addFile, runPw } = require('./e2e_lib.cjs');
const dir = copyProj();
addFile(dir, 'tests/wait_bad.spec.js', `const path = require('path');
const { pathToFileURL } = require('url');
const { test, expect } = require('@playwright/test');

const PAGE = pathToFileURL(path.join(__dirname, '..', 'site', 'cart.html')).href;

test('load more adds the sugar row', async ({ page }) => {
  await page.goto(PAGE);
  await page.locator('#more').click();
  const n = await page.locator('.cart-line').count();
  expect(n).toBe(4);
});
`);
const r = runPw(dir);
console.log('failing the test counted the rows right after the click so the slow update had not landed yet');
console.log('suite says: ' + r.failed + ' failed');
console.log('suite says: ' + r.passed + ' passed');
console.log('a plain count does not wait, only the web-first assertions do');
console.log('exit 0');
```

الناتج:

```
failing the test counted the rows right after the click so the slow update had not landed yet
suite says: 1 failed
suite says: 6 passed
a plain count does not wait, only the web-first assertions do
exit 0
```

## exp_selector

```js
// exp_selector: the mistake. The selector points at a class that never
// existed, so the web-first wait expires on nothing.
const { copyProj, addFile, runPw } = require('./e2e_lib.cjs');
const dir = copyProj();
addFile(dir, 'tests/selector_bad.spec.js', `const path = require('path');
const { pathToFileURL } = require('url');
const { test, expect } = require('@playwright/test');

const PAGE = pathToFileURL(path.join(__dirname, '..', 'site', 'cart.html')).href;

test('the cart rows are visible', async ({ page }) => {
  await page.goto(PAGE);
  await expect(page.locator('.cart-lines').first()).toBeVisible();
});
`);
const r = runPw(dir);
console.log('failing the selector pointed at a class that never existed so the wait expired on nothing');
console.log('suite says: ' + r.failed + ' failed');
console.log('suite says: ' + r.passed + ' passed');
console.log('the page was fine, the address of the element was wrong');
console.log('exit 0');
```

الناتج:

```
failing the selector pointed at a class that never existed so the wait expired on nothing
suite says: 1 failed
suite says: 6 passed
the page was fine, the address of the element was wrong
exit 0
```

## exp_handle

```js
// exp_handle: the mistake. A saved element handle keeps reading the detached
// row after a re-render, so the answer comes from a list that is gone.
const { copyProj, addFile, runPw } = require('./e2e_lib.cjs');
const dir = copyProj();
addFile(dir, 'tests/handle_bad.spec.js', `const path = require('path');
const { pathToFileURL } = require('url');
const { test, expect } = require('@playwright/test');

const PAGE = pathToFileURL(path.join(__dirname, '..', 'site', 'cart.html')).href;

test('the second row stays the same after sorting', async ({ page }) => {
  await page.goto(PAGE);
  const saved = await page.locator('.cart-line').nth(1).elementHandle();
  await page.locator('#sort').click();
  const fromHandle = await saved.textContent();
  const live = await page.locator('.cart-line').nth(1).textContent();
  expect(fromHandle).toBe(live);
});
`);
const r = runPw(dir);
console.log('failing the saved handle kept reading the detached row so the answer came from a list that no longer existed');
console.log('suite says: ' + r.failed + ' failed');
console.log('suite says: ' + r.passed + ' passed');
console.log('locators re-resolve every time, handles do not');
console.log('exit 0');
```

الناتج:

```
failing the saved handle kept reading the detached row so the answer came from a list that no longer existed
suite says: 1 failed
suite says: 6 passed
locators re-resolve every time, handles do not
exit 0
```

## regen.sh

سكربت التوليد الداخلي: هو اللي بيعيد توليد النواتج وسجل التشغيل وملف البصمات من الصفر. بيشتغل من المجلد الرئيسي وبيحتاج node وnpm ومتصفح كروم على المسار. أول خطوة بيعملها npm ci جوه proj_e2e عشان يبني node_modules من القفل، وبعد التشغيل بيمسح الفولدر تاني. منشور للشفافية وعشان تعيد التجربة بنفسك، وعدد سكربتات التشغيل عشرة زي ما هي.

```sh
#!/bin/sh
# regen.sh - regenerate every saved output of lesson 88 part 1 from scratch.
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
for s in pw_open pw_layout pw_style pw_observer pw_type pw_click ex_grow exp_wait exp_selector exp_handle; do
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

### proj_e2e/test-results/.last-run.json

```json
{
  "status": "passed",
  "failedTests": []
}
```
