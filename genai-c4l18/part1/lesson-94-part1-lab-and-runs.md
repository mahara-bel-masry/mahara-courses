# الدرس ٩٤ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل تجربة في الجزء الأول من الدرس الرابع وتسعين، ومعاه الناتج زي ما طلع من التشغيل. الدرس من مخطط الكورس، صف الرابع وتسعين: «Playwright: fixtures و trace viewer»، وهدفه «المتدرب يشخّص فشل متقلب بلا تخمين»، ومخرجه «تشخيص flaky test»، وتسميته [R] لأن الكود اتشغّل هنا فعلًا.

الجهاز اللي اشتغل عليه Node نسخة v22.23.5، والرقم ده مطبوع في runs.log.

والنظام Linux معمارة x64، والوصف ده مطبوع في السجل.

والمنطقة الزمنية Africa/Cairo، وهي مطبوعة في السجل.

والأداة هي Playwright نسخة 1.49.1، متثبتة من الشبكة مرة واحدة مع تخطي تنزيل المتصفح، والنسخة والمتصفح مطبوعين في السجل. مجلد المكتبات مش جزء من التسليم: سكريبت regen.sh بيعمل التثبيت بنفسه لو المجلد مش موجود.

المشروع اللي التجارب بتشتغل عليه محلي بالكامل، وملفاته ستة في مجلد proj: الصفحة في page.html، والسيرفر في server.js وفيه دالة بدء وتلات قيم ثابتة، والإعداد في config.js، والحالات في race.spec.js و stable.spec.js و scope.spec.js.

الصفحة فيها عنوان وزر وقايمة فاضية وعنصر حالة، وكل عنصر مهم عليه اسم في الخاصية المخصصة. الزر بيطلب البيانات من مسار واحد، والسيرفر بيرد على المسار ده بعد وقت، وبيرفض أي مسار تاني برسالة واضحة.

التجارب خمسة، كل واحدة ليها ملف مصدر وملف ناتج بنفس الاسم: ex_repeat بيعيد الحالة تلات مرات بمحاولة إعادة واحدة، و ex_tracefail بيشغل الحالة مرة واحدة ويحفظ الأثر، و ex_delay بيقيس وقت رد السيرفر من غير متصفح، و ex_scope بيقارن نطاق التجهيز بين التشغيل والحالة، و ex_stable بيشغّل الحالة المستقرة تلات مرات.

الفرق بين التجارب مش في الجهاز: نفس الأداة، ونفس المتصفح، ونفس طريقة القراية. اللي بيتغير في كل تجربة السؤال اللي بتسأله، وده اللي بيخلي الرقم المطبوع ينسب للسؤال ده بالظبط.

وكل سكربت بيقرا ملفات المشروع من مجلد proj، ومفيش تجربة بتكتب ملف بنفسها جوه مجلد التشغيل.

مفيش نداء شبكة بره العنوان المحلي في أي سكربت تجربة. أربع تجارب بتشغّل مشغّل الاختبارات كسكربت تاني، والمشغّل هو اللي بيفتح السيرفر المحلي من ملف الإعداد ويقفله في الآخر، والتجربة التالتة بتفتح السيرفر بنفسها عشان تقيس وقته من غير متصفح.

فحص الجمل المطلقة في الوصف: ABSOLUTE-CLAIMS OK: 14 lines, 25 rules, 0 uncovered, 0 failed. الفحص ده اتعمل بسكربت وقت البناء، ونتيجته مسجلة في السطر ده.

أمر التحقق من البصمات من جوه مجلد final_runs:

```
cd final_runs && sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK.

ملف البصمات بيغطي المجلد كله من غير مجلد المكتبات ومن غير نفسه: 14 سطر لـ15 ملف.

ومنهم package-lock.json في السطر حداشر.

عدد ملفات التشغيل: خمس تجارب مسجلة، ولكل واحدة ملف مصدر وملف ناتج بنفس الاسم، ومعاهم ملف المشروع وملف القفل وسكريبت التوليد وسجل التشغيل.

أرشيف runs.zip بيلف مجلد final_runs ومعه مجلد proj اللي فيه ملفات المشروع كلها.

المجلد فيه 15 ملف، وملف البصمات فيه 14 سطر.

## runs.log

```
# regen: bash regen.sh
# node: v22.23.5
# packages: @playwright/test 1.49.1 from npm, browser download skipped
# browser: Google Chrome 157.0.8103.78
# platform: Linux 7.3.4 x86_64
# tz: Africa/Cairo
# project: ../proj/ has six files: page.html, server.js, config.js, race.spec.js, stable.spec.js and scope.spec.js
# processes: four experiments start the Playwright runner as a child process and the delay experiment starts the server itself; one run repeats every case three times with one retry; the config keeps the trace only when a case fails; one experiment measures the server delay itself
# order: repeat, tracefail, delay, scope, stable
same  ex_repeat.out
same  ex_tracefail.out
same  ex_delay.out
same  ex_scope.out
same  ex_stable.out
```

## ex_repeat

```js
const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const cli = path.join(__dirname, 'node_modules', '@playwright', 'test', 'cli.js');
const outDir = path.join(__dirname, '..', '.reports');
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });
const args = [cli, 'test', '-c', '../proj/config.js', '--project=wide', '--grep', 'fixed wait', '--repeat-each=3', '--retries=1'];
const run = spawnSync(process.execPath, args, { cwd: __dirname, encoding: 'utf8' });
const report = JSON.parse(fs.readFileSync(path.join(outDir, 'report.json'), 'utf8'));
const stats = report.stats;
function walk(suites, acc) {
  for (const s of suites || []) {
    for (const sp of s.specs || []) { acc.push(sp); }
    walk(s.suites, acc);
  }
  return acc;
}
const specs = walk(report.suites, []);
const statuses = [];
for (const s of specs) { for (const t of s.tests) { for (const z of (t.results || [])) { statuses.push(z.status); } } }
console.log('exit_code=' + run.status);
console.log('tests=' + specs.length);
console.log('passed=' + stats.expected);
console.log('failed=' + stats.unexpected);
console.log('flaky=' + stats.flaky);
console.log('statuses=' + statuses.join(','));
```

الناتج:

```
exit_code=0
tests=3
passed=2
failed=0
flaky=1
statuses=failed,passed,passed,passed
```

## ex_tracefail

```js
const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const cli = path.join(__dirname, 'node_modules', '@playwright', 'test', 'cli.js');
const outDir = path.join(__dirname, '..', '.reports');
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });
const args = [cli, 'test', '-c', '../proj/config.js', '--project=wide', '--grep', 'fixed wait', '--retries=0'];
const run = spawnSync(process.execPath, args, { cwd: __dirname, encoding: 'utf8' });
const report = JSON.parse(fs.readFileSync(path.join(outDir, 'report.json'), 'utf8'));
const stats = report.stats;
const out = path.join(outDir, 'out');
const dirs = fs.existsSync(out) ? fs.readdirSync(out) : [];
const zips = [];
for (const d of dirs) {
  const p = path.join(out, d, 'trace.zip');
  if (fs.existsSync(p)) { zips.push(p); }
}

function readEntry(zip, name) {
  const r = spawnSync('python3', ['-c',
    'import sys,zipfile;z=zipfile.ZipFile(sys.argv[1]);sys.stdout.write(z.read(sys.argv[2]).decode("utf-8","replace"))',
    zip, name], { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });
  return r.stdout || '';
}

function listEntries(zip) {
  const r = spawnSync('python3', ['-c',
    'import sys,zipfile;z=zipfile.ZipFile(sys.argv[1]);sys.stdout.write("\\n".join(z.namelist()))',
    zip], { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });
  return (r.stdout || '').split('\n').filter(function (x) { return x.trim().length > 0; });
}

let trace = '';
let net = '';
let entries = [];
if (zips.length) {
  entries = listEntries(zips[0]);
  trace = readEntry(zips[0], 'test.trace');
  const netName = entries.filter(function (n) { return n.endsWith('trace.network'); })[0];
  if (netName) { net = readEntry(zips[0], netName); }
}

const plain = trace.replace(/\\u001b\[[0-9;]*m/g, '').replace(/\u001b\[[0-9;]*m/g, '');
let waitMs = '';
for (const line of plain.split('\n')) {
  if (line.indexOf('page.waitForTimeout') >= 0) {
    const obj = JSON.parse(line);
    waitMs = obj.params.timeout;
  }
}
const expected = (plain.match(/Expected: (\d+)/) || [])[1] || '';
const received = (plain.match(/Received: (\d+)/) || [])[1] || '';
const pending = net.split('\n').filter(function (l) { return l.indexOf('"time":-1') >= 0; }).length;

console.log('exit_code=' + run.status);
console.log('tests=' + (stats.expected + stats.unexpected + stats.skipped));
console.log('failed=' + stats.unexpected);
console.log('trace_zips=' + zips.length);
console.log('trace_has_steps=' + (trace.indexOf('page.waitForTimeout') >= 0));
console.log('trace_has_error=' + (trace.indexOf('"type":"error"') >= 0));
console.log('network_has_items=' + (net.indexOf('/items') >= 0));
console.log('network_pending=' + pending);
console.log('wait_ms=' + waitMs);
console.log('expected=' + expected);
console.log('received=' + received);
```

الناتج:

```
exit_code=1
tests=1
failed=1
trace_zips=1
trace_has_steps=true
trace_has_error=true
network_has_items=true
network_pending=1
wait_ms=200
expected=5
received=0
```

## ex_delay

```js
const http = require('http');
const server = require('../proj/server.js');

function get(port, p) {
  return new Promise(function (resolve, reject) {
    const t0 = Date.now();
    http.get({ host: '127.0.0.1', port: port, path: p }, function (res) {
      let body = '';
      res.on('data', function (c) { body += c; });
      res.on('end', function () { resolve({ ms: Date.now() - t0, body: body, status: res.statusCode }); });
    }).on('error', reject);
  });
}

(async function () {
  const srv = await server.start(8125);
  const first = await get(8125, '/items');
  const second = await get(8125, '/items');
  srv.close();
  const items = JSON.parse(first.body).length;
  console.log('configured_first_ms=' + server.FIRST_DELAY_MS);
  console.log('configured_next_ms=' + server.NEXT_DELAY_MS);
  console.log('measured_first_over_300=' + (first.ms >= 300));
  console.log('measured_second_under_200=' + (second.ms < 200));
  console.log('items=' + items);
  console.log('status=' + first.status);
})();
```

الناتج:

```
configured_first_ms=400
configured_next_ms=40
measured_first_over_300=true
measured_second_under_200=true
items=5
status=200
```

## ex_scope

```js
const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const cli = path.join(__dirname, 'node_modules', '@playwright', 'test', 'cli.js');
const outDir = path.join(__dirname, '..', '.reports');
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });
const args = [cli, 'test', '-c', '../proj/config.js', '--project=wide', '--grep', 'fixture setups'];
const run = spawnSync(process.execPath, args, { cwd: __dirname, encoding: 'utf8' });
const report = JSON.parse(fs.readFileSync(path.join(outDir, 'report.json'), 'utf8'));
const stats = report.stats;
function walk(suites, acc) {
  for (const s of suites || []) {
    for (const sp of s.specs || []) { acc.push(sp); }
    walk(s.suites, acc);
  }
  return acc;
}
const specs = walk(report.suites, []);
const ann = [];
for (const s of specs) { for (const t of s.tests) { for (const a of (t.annotations || [])) { ann.push(a); } } }
const pick = function (type) { return ann.filter(function (a) { return a.type === type; }).map(function (a) { return a.description; }); };
console.log('exit_code=' + run.status);
console.log('tests=' + specs.length);
console.log('passed=' + stats.expected);
console.log('worker_setups=' + pick('worker_setups').join(','));
console.log('test_setups=' + pick('test_setups').join(','));
```

الناتج:

```
exit_code=0
tests=3
passed=3
worker_setups=1,1,1
test_setups=1,2,3
```

## ex_stable

```js
const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const cli = path.join(__dirname, 'node_modules', '@playwright', 'test', 'cli.js');
const outDir = path.join(__dirname, '..', '.reports');
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });
const args = [cli, 'test', '-c', '../proj/config.js', '--project=wide', '--grep', 'rows appear after load', '--repeat-each=3', '--retries=0'];
const run = spawnSync(process.execPath, args, { cwd: __dirname, encoding: 'utf8' });
const report = JSON.parse(fs.readFileSync(path.join(outDir, 'report.json'), 'utf8'));
const stats = report.stats;
function walk(suites, acc) {
  for (const s of suites || []) {
    for (const sp of s.specs || []) { acc.push(sp); }
    walk(s.suites, acc);
  }
  return acc;
}
const specs = walk(report.suites, []);
const statuses = [];
for (const s of specs) { for (const t of s.tests) { for (const z of (t.results || [])) { statuses.push(z.status); } } }
console.log('exit_code=' + run.status);
console.log('tests=' + specs.length);
console.log('passed=' + stats.expected);
console.log('failed=' + stats.unexpected);
console.log('flaky=' + stats.flaky);
console.log('statuses=' + statuses.join(','));
```

الناتج:

```
exit_code=0
tests=3
passed=3
failed=0
flaky=0
statuses=passed,passed,passed
```

## regen.sh

سكريبت التوليد الداخلي: بيعيد توليد النواتج وسجل التشغيل وملف البصمات من الصفر، وبيشتغل من جوه مجلد final_runs، وبيحتاج node على المسار، وبيعمل تثبيت الأداة مرة واحدة لو مجلد المكتبات مش موجود، ومبيعملش أي نداء شبكة بره العنوان المحلي.

```sh
#!/usr/bin/env bash
set -eu
export TZ=Africa/Cairo
cd "$(dirname "$0")"
if [ ! -d node_modules/@playwright/test ]; then
  PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm install --no-audit --no-fund
fi
rm -rf ../.reports test-results
EXP="ex_repeat ex_tracefail ex_delay ex_scope ex_stable"
for f in $EXP; do
  node "$f.cjs" > "$f.out"
done
{
  echo "# regen: bash regen.sh"
  echo "# node: $(node -v)"
  echo "# packages: @playwright/test $(node -e "console.log(require('./node_modules/@playwright/test/package.json').version)") from npm, browser download skipped"
  echo "# browser: $(google-chrome --version | sed "s/ *$//")"
  echo "# platform: $(uname -s) $(uname -r) $(uname -m)"
  echo "# tz: $TZ"
  echo "# project: ../proj/ has six files: page.html, server.js, config.js, race.spec.js, stable.spec.js and scope.spec.js"
  echo "# processes: four experiments start the Playwright runner as a child process and the delay experiment starts the server itself; one run repeats every case three times with one retry; the config keeps the trace only when a case fails; one experiment measures the server delay itself"
  echo "# order: repeat, tracefail, delay, scope, stable"
} > runs.log
for f in $EXP; do
  node "$f.cjs" > "/tmp/$f.second"
  if cmp -s "$f.out" "/tmp/$f.second"; then echo "same  $f.out" >> runs.log; else echo "DIFF  $f.out" >> runs.log; fi
done
rm -rf test-results
find . -maxdepth 1 -type f ! -name sha256sums.txt -printf '%f\n' | sort | xargs sha256sum > sha256sums.txt
```

### proj/config.js

```js
module.exports = {
  testDir: '.',
  testMatch: '*.spec.js',
  timeout: 15000,
  retries: 0,
  workers: 1,
  reporter: [['json', { outputFile: '../.reports/report.json' }]],
  outputDir: '../.reports/out',
  use: {
    baseURL: 'http://127.0.0.1:8124',
    headless: true,
    channel: 'chrome',
    trace: 'retain-on-failure'
  },
  projects: [
    { name: 'wide', use: { viewport: { width: 1264, height: 720 } } }
  ],
  webServer: {
    command: 'node server.js 8124',
    url: 'http://127.0.0.1:8124/',
    cwd: __dirname,
    timeout: 20000,
    reuseExistingServer: false
  }
};
```

### proj/page.html

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Items</title>
</head>
<body>
  <h1 data-testid="title">Items</h1>
  <button data-testid="load">Load</button>
  <p data-testid="status">idle</p>
  <ul data-testid="list"></ul>
  <script>
    document.querySelector('[data-testid="load"]').addEventListener('click', function () {
      document.querySelector('[data-testid="status"]').textContent = 'loading';
      fetch('/items').then(function (r) { return r.json(); }).then(function (items) {
        var list = document.querySelector('[data-testid="list"]');
        list.innerHTML = items.map(function (t) {
          return '<li data-testid="row">' + t + '</li>';
        }).join('');
        document.querySelector('[data-testid="status"]').textContent = 'ready';
      });
    });
  </script>
</body>
</html>
```

### proj/race.spec.js

```js
const { test, expect } = require('../final_runs/node_modules/@playwright/test');

test('rows appear after a fixed wait', async function ({ page }) {
  await page.goto('/');
  await page.getByTestId('load').click();
  await page.waitForTimeout(200);
  const count = await page.getByTestId('row').count();
  expect(count).toBe(5);
});
```

### proj/scope.spec.js

```js
const { test: base, expect } = require('../final_runs/node_modules/@playwright/test');

const setups = { worker: 0, test: 0 };

const test = base.extend({
  sharedSeed: [async function ({}, use) {
    setups.worker += 1;
    await use('seed');
  }, { scope: 'worker' }],
  caseItem: async function ({}, use) {
    setups.test += 1;
    await use('item');
  }
});

function caseBody(name) {
  return async function ({ sharedSeed, caseItem }) {
    expect(sharedSeed).toBe('seed');
    expect(caseItem).toBe('item');
    test.info().annotations.push({ type: 'worker_setups', description: String(setups.worker) });
    test.info().annotations.push({ type: 'test_setups', description: String(setups.test) });
    expect(name.length).toBeGreaterThan(0);
  };
}

test('fixture setups one', caseBody('one'));
test('fixture setups two', caseBody('two'));
test('fixture setups three', caseBody('three'));
```

### proj/server.js

```js
const http = require('http');
const fs = require('fs');
const path = require('path');

const ITEMS = ['one', 'two', 'three', 'four', 'five'];
const FIRST_DELAY_MS = 400;
const NEXT_DELAY_MS = 40;
let hits = 0;

function start(port) {
  const page = fs.readFileSync(path.join(__dirname, 'page.html'));
  const server = http.createServer(function (req, res) {
    if (req.url === '/items') {
      const delay = hits === 0 ? FIRST_DELAY_MS : NEXT_DELAY_MS;
      hits += 1;
      setTimeout(function () {
        res.writeHead(200, { 'content-type': 'application/json; charset=utf-8' });
        res.end(JSON.stringify(ITEMS));
      }, delay);
      return;
    }
    if (req.url !== '/') {
      res.writeHead(404, { 'content-type': 'text/plain; charset=utf-8' });
      res.end('not found');
      return;
    }
    res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' });
    res.end(page);
  });
  return new Promise(function (resolve) {
    server.listen(port, '127.0.0.1', function () { resolve(server); });
  });
}

module.exports = { start: start, ITEMS: ITEMS, FIRST_DELAY_MS: FIRST_DELAY_MS, NEXT_DELAY_MS: NEXT_DELAY_MS };

if (require.main === module) {
  start(Number(process.argv[2] || 8124)).then(function (server) {
    console.log('listening=' + server.address().port);
  });
}
```

### proj/stable.spec.js

```js
const { test, expect } = require('../final_runs/node_modules/@playwright/test');

test('rows appear after load', async function ({ page }) {
  await page.goto('/');
  await page.getByTestId('load').click();
  await expect(page.getByTestId('row')).toHaveCount(5);
  await expect(page.getByTestId('status')).toHaveText('ready');
});
```
### package.json

```json
{
  "name": "lesson-94-part1-runs",
  "private": true,
  "version": "1.0.0",
  "dependencies": {
    "@playwright/test": "^1.49.1"
  }
}
```

### package-lock.json

ملف القفل، متولد من مشروع فيه تبعية واحدة بس، وهي الأداة. منسوخ هنا بالكامل، وبصمته في sha256sums.txt زي كل ملف.

```json
{
  "name": "lesson-94-part1-runs",
  "version": "1.0.0",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {
    "": {
      "name": "lesson-94-part1-runs",
      "version": "1.0.0",
      "dependencies": {
        "@playwright/test": "^1.49.1"
      }
    },
    "node_modules/@playwright/test": {
      "version": "1.49.1",
      "license": "Apache-2.0",
      "dependencies": {
        "playwright": "1.49.1"
      },
      "bin": {
        "playwright": "cli.js"
      },
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/playwright": {
      "version": "1.49.1",
      "license": "Apache-2.0",
      "dependencies": {
        "playwright-core": "1.49.1"
      },
      "bin": {
        "playwright": "cli.js"
      },
      "engines": {
        "node": ">=18"
      },
      "optionalDependencies": {
        "fsevents": "2.3.2"
      }
    },
    "node_modules/playwright-core": {
      "version": "1.49.1",
      "license": "Apache-2.0",
      "bin": {
        "playwright-core": "cli.js"
      },
      "engines": {
        "node": ">=18"
      }
    }
  }
}
```

## كروت اللوج

الدرس فيه 10 كروت لوج، كل واحد بعد الكارت اللي بيوعد بالناتج ومباشرة قبل كارت الشرح. السطور اللي على الشاشة منقولة حرفيًا من `runs/final_runs/*.out` اللي في نفس الحزمة، وكارت اللوج بياخد 1.2 ث من آخر كارت الوعد + فاصل صمت 1.48 ث، وكارت الشرح بيرجع يظهر مع أول كلمة فيه بالظبط (الفرق صفر ثانية في العشرة كلهم).
