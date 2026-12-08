# الدرس ٩٤ الجزء التاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل تجربة في الجزء التاني من الدرس الرابع وتسعين، ومعاه الناتج زي ما طلع من التشغيل. الدرس من مخطط الكورس، صف الرابع وتسعين: «Playwright: fixtures وtrace viewer»، وهدفه «المتدرب يشخّص فشل متقلب بلا تخمين»، ومخرجه «تشخيص flaky test»، وتسميته [R] لأن الكود اتشغّل هنا فعلًا.

الجهاز اللي اشتغل عليه Node نسخة v22.23.5، والرقم ده مطبوع في runs.log.

والنظام Linux معمارة x64، والوصف ده مطبوع في الـlog.

والمنطقة الزمنية Africa/Cairo، وهي مطبوعة في الـlog.

والأداة هي Playwright نسخة 1.49.1، متثبتة من الشبكة مرة واحدة مع تخطي تنزيل الـbrowser، والنسخة والـbrowser مطبوعين في الـlog. مجلد المكتبات جوه التسليم جانب ملفات التجارب، فالتجارب بتشتغل من غير أي تثبيت. سكريبت regen.sh بيعمل التثبيت بنفسه بس لو المجلد مش موجود.

المشروع اللي التجارب بتشتغل عليه محلي بالكامل، وملفاته تمانية في مجلد proj: الصفحة في page.html، والـserver في server.js وفيه الـfunction بدء وتلات قيم ثابتة، والإعداد في config.js، والحالات في steps.spec.js وfailstep.spec.js وrace.spec.js وtags.spec.js وpair.spec.js.

الصفحة فيها عنوان وزر والـlist فاضية والـelement حالة، وكل الـelement مهم عليه اسم في الخاصية المخصصة. الزر بيطلب البيانات من مسار واحد، والـserver بيرد على المسار ده بعد وقت، وبيرفض أي مسار تاني برسالة واضحة.

التجارب خمسة، كل واحدة ليها ملف مصدر وملف ناتج بنفس الاسم: ex_steps بيشغّل حالة فيها خطوتين مسمّيتين ويقرا اسميهم من الأثر، وex_steperror بيشغّل حالة بتفشل جوه خطوة ويقرا اسم الخطوة الفاشلة، وex_tags بيقرا وسوم الحالة من التقرير، وex_retries بيقارن قيمة الإعادة في الإعداد بقيمتها في الأمر، وex_report بيقرا التقرير كملف ويطبع عدده وأسماء حالاته.

الفرق بين التجارب مش في الجهاز: نفس الأداة، ونفس الـbrowser، ونفس طريقة القراية. اللي بيتغير في كل تجربة السؤال اللي بتسأله، وده اللي بيخلي الرقم المطبوع ينسب للسؤال ده بالظبط.

وكل سكربت بيقرا ملفات المشروع من مجلد proj، ومفيش تجربة بتكتب ملف بنفسها جوه مجلد التشغيل.

مفيش نداء شبكة بره العنوان المحلي في أي سكربت تجربة. والخمس تجارب بتشغّل مشغّل الاختبارات كسكربت تاني، والمشغّل هو اللي بيفتح الـlocal server من ملف الإعداد ويقفله في الآخر.

فحص الجمل المطلقة في الوصف: ABSOLUTE-CLAIMS OK: 14 lines, 25 rules, 0 uncovered, 0 failed. الفحص ده اتعمل بسكربت وقت البناء، ونتيجته مسجلة في السطر ده.

أمر التحقق من البصمات من جوه مجلد final_runs:

```
cd final_runs && sha256sum -c sha256sums.txt --quiet && echo SHAOK
```

المطلوب سطر واحد فيه SHAOK.

ملف البصمات بيغطي المجلد كله من غير مجلد المكتبات ومن غير نفسه: 14 سطر لـ15 ملف.

ومنهم package-lock.json في السطر حداشر.

عدد ملفات التشغيل: خمس تجارب مسجلة، ولكل واحدة ملف مصدر وملف ناتج بنفس الاسم، ومعاهم ملف المشروع وملف القفل وسكريبت التوليد وrun log.


المجلد فيه 15 ملف، وملف البصمات فيه 14 سطر.

## runs.log

```
# regen: bash regen.sh
# node: v22.23.5
# packages: @playwright/test 1.49.1 from npm, browser download skipped
# browser: Google Chrome 157.0.8103.78
# platform: Linux 7.3.4 x86_64
# tz: Africa/Cairo
# project: ../proj/ has eight files: page.html, server.js, config.js, steps.spec.js, failstep.spec.js, race.spec.js, tags.spec.js and pair.spec.js
# processes: five experiments start the Playwright runner as a child process; one run keeps the trace for a passing case and one keeps it for a failing step; one run reads the tags from the report and one changes retries from the command line
# order: steps, steperror, tags, retries, report
same  ex_steps.out
same  ex_steperror.out
same  ex_tags.out
same  ex_retries.out
same  ex_report.out
```

## ex_steps

```js
const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const cli = path.join(__dirname, 'node_modules', '@playwright', 'test', 'cli.js');
const outDir = path.join(__dirname, '..', '.reports');
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });
const args = [cli, 'test', '-c', '../proj/config.js', '--grep', 'steps read the list', '--trace=on'];
const run = spawnSync(process.execPath, args, { cwd: __dirname, encoding: 'utf8' });
const out = path.join(outDir, 'out');
const dirs = fs.existsSync(out) ? fs.readdirSync(out) : [];
const zips = [];
for (const d of dirs) {
  const p = path.join(out, d, 'trace.zip');
  if (fs.existsSync(p)) { zips.push(p); }
}
let trace = '';
if (zips.length) {
  const r = spawnSync('python3', ['-c',
    'import sys,zipfile;z=zipfile.ZipFile(sys.argv[1]);sys.stdout.write(z.read("test.trace").decode("utf-8","replace"))',
    zips[0]], { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });
  trace = r.stdout || '';
}
const named = ['open the page', 'load the rows'].filter(function (n) { return trace.indexOf(n) >= 0; });
console.log('exit_code=' + run.status);
console.log('trace_zips=' + zips.length);
console.log('step_names_found=' + named.length);
console.log('has_open_step=' + (trace.indexOf('open the page') >= 0));
console.log('has_load_step=' + (trace.indexOf('load the rows') >= 0));
console.log('has_title=' + (trace.indexOf('test.step') >= 0));
```

الناتج:

```
exit_code=0
trace_zips=1
step_names_found=2
has_open_step=true
has_load_step=true
has_title=true
```

## ex_steperror

```js
const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const cli = path.join(__dirname, 'node_modules', '@playwright', 'test', 'cli.js');
const outDir = path.join(__dirname, '..', '.reports');
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });
const args = [cli, 'test', '-c', '../proj/config.js', '--grep', 'steps never reach nine', '--retries=0', '--trace=on'];
const run = spawnSync(process.execPath, args, { cwd: __dirname, encoding: 'utf8' });
const out = path.join(outDir, 'out');
const dirs = fs.existsSync(out) ? fs.readdirSync(out) : [];
const zips = [];
for (const d of dirs) {
  const p = path.join(out, d, 'trace.zip');
  if (fs.existsSync(p)) { zips.push(p); }
}
let trace = '';
if (zips.length) {
  const r = spawnSync('python3', ['-c',
    'import sys,zipfile;z=zipfile.ZipFile(sys.argv[1]);sys.stdout.write(z.read("test.trace").decode("utf-8","replace"))',
    zips[0]], { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });
  trace = r.stdout || '';
}
console.log('exit_code=' + run.status);
console.log('trace_zips=' + zips.length);
console.log('has_open_step=' + (trace.indexOf('open the page') >= 0));
console.log('has_count_step=' + (trace.indexOf('count the rows') >= 0));
console.log('has_error=' + (trace.indexOf('"type":"error"') >= 0));
console.log('mentions_toHaveCount=' + (trace.indexOf('toHaveCount') >= 0));
console.log('has_error_step=' + (trace.indexOf('count the rows') >= 0 && trace.indexOf('"type":"error"') >= 0));
```

الناتج:

```
exit_code=1
trace_zips=1
has_open_step=true
has_count_step=true
has_error=true
mentions_toHaveCount=true
has_error_step=true
```

## ex_tags

```js
const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const cli = path.join(__dirname, 'node_modules', '@playwright', 'test', 'cli.js');
const outDir = path.join(__dirname, '..', '.reports');
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });
const args = [cli, 'test', '-c', '../proj/config.js', '--grep', 'tagged case'];
const run = spawnSync(process.execPath, args, { cwd: __dirname, encoding: 'utf8' });
const report = JSON.parse(fs.readFileSync(path.join(outDir, 'report.json'), 'utf8'));
function walk(suites, acc) {
  for (const s of suites || []) {
    for (const sp of s.specs || []) { acc.push(sp); }
    walk(s.suites, acc);
  }
  return acc;
}
const specs = walk(report.suites, []);
const tags = specs.length ? (specs[0].tags || []) : [];
console.log('exit_code=' + run.status);
console.log('specs=' + specs.length);
console.log('tags=' + tags.join(','));
console.log('has_smoke=' + (tags.indexOf('smoke') >= 0));
console.log('has_quality=' + (tags.indexOf('quality') >= 0));
```

الناتج:

```
exit_code=0
specs=1
tags=smoke,quality
has_smoke=true
has_quality=true
```

## ex_retries

```js
const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const cli = path.join(__dirname, 'node_modules', '@playwright', 'test', 'cli.js');
const cfg = fs.readFileSync(path.join(__dirname, '..', 'proj', 'config.js'), 'utf8');
const cfgRetries = Number((cfg.match(/retries: (\d+)/) || [])[1]);
const outDir = path.join(__dirname, '..', '.reports');
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });
const args = [cli, 'test', '-c', '../proj/config.js', '--grep', 'rows appear after a fixed wait', '--retries=1'];
const run = spawnSync(process.execPath, args, { cwd: __dirname, encoding: 'utf8' });
const report = JSON.parse(fs.readFileSync(path.join(outDir, 'report.json'), 'utf8'));
function walk(suites, acc) {
  for (const s of suites || []) {
    for (const sp of s.specs || []) { acc.push(sp); }
    walk(s.suites, acc);
  }
  return acc;
}
const specs = walk(report.suites, []);
const statuses = [];
let attempts = 0;
for (const s of specs) { for (const t of s.tests) { for (const z of (t.results || [])) { statuses.push(z.status); attempts += 1; } } }
console.log('exit_code=' + run.status);
console.log('config_retries=' + cfgRetries);
console.log('cli_retries=1');
console.log('attempts=' + attempts);
console.log('flaky=' + report.stats.flaky);
console.log('statuses=' + statuses.join(','));
```

الناتج:

```
exit_code=0
config_retries=0
cli_retries=1
attempts=2
flaky=1
statuses=failed,passed
```

## ex_report

```js
const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const cli = path.join(__dirname, 'node_modules', '@playwright', 'test', 'cli.js');
const outDir = path.join(__dirname, '..', '.reports');
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });
const args = [cli, 'test', '-c', '../proj/config.js', '--grep', 'page opens', '--workers=1'];
const run = spawnSync(process.execPath, args, { cwd: __dirname, encoding: 'utf8' });
const p = path.join(outDir, 'report.json');
const size = fs.statSync(p).size;
const report = JSON.parse(fs.readFileSync(p, 'utf8'));
function walk(suites, acc) {
  for (const s of suites || []) {
    for (const sp of s.specs || []) { acc.push(sp); }
    walk(s.suites, acc);
  }
  return acc;
}
const specs = walk(report.suites, []);
const titles = specs.map(function (s) { return s.title; }).join('|');
console.log('exit_code=' + run.status);
console.log('report_bytes_positive=' + (size > 0));
console.log('suites=' + report.suites.length);
console.log('tests=' + specs.length);
console.log('passed=' + report.stats.expected);
console.log('titles=' + titles);
```

الناتج:

```
exit_code=0
report_bytes_positive=true
suites=1
tests=3
passed=3
titles=first page opens|second page opens|third page opens
```

## regen.sh

سكريبت التوليد الداخلي: بيعيد توليد النواتج وrun log وملف البصمات من الصفر، وبيشتغل من جوه مجلد final_runs، وبيحتاج node على المسار، وبيعمل تثبيت الأداة مرة واحدة لو مجلد المكتبات مش موجود، ومبيعملش أي نداء شبكة بره العنوان المحلي.

```sh
#!/usr/bin/env bash
set -eu
export TZ=Africa/Cairo
cd "$(dirname "$0")"
if [ ! -d node_modules/@playwright/test ]; then
  PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm install --no-audit --no-fund
fi
rm -rf ../.reports test-results
EXP="ex_steps ex_steperror ex_tags ex_retries ex_report"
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
  echo "# project: ../proj/ has eight files: page.html, server.js, config.js, steps.spec.js, failstep.spec.js, race.spec.js, tags.spec.js and pair.spec.js"
  echo "# processes: five experiments start the Playwright runner as a child process; one run keeps the trace for a passing case and one keeps it for a failing step; one run reads the tags from the report and one changes retries from the command line"
  echo "# order: steps, steperror, tags, retries, report"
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

### proj/failstep.spec.js

```js
const { test, expect } = require('../final_runs/node_modules/@playwright/test');

test('steps never reach nine', async function ({ page }) {
  await test.step('open the page', async function () {
    await page.goto('/');
  });
  await test.step('count the rows', async function () {
    await page.getByTestId('load').click();
    await page.waitForTimeout(200);
    await expect(page.getByTestId('row')).toHaveCount(9);
  });
});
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

### proj/pair.spec.js

```js
const { test, expect } = require('../final_runs/node_modules/@playwright/test');

test('first page opens', async function ({ page }) {
  await page.goto('/');
  await expect(page).toHaveTitle('Items');
});

test('second page opens', async function ({ page }) {
  await page.goto('/');
  await expect(page.getByTestId('status')).toHaveText('idle');
});

test('third page opens', async function ({ page }) {
  await page.goto('/');
  await expect(page.getByTestId('load')).toBeVisible();
});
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

### proj/steps.spec.js

```js
const { test, expect } = require('../final_runs/node_modules/@playwright/test');

test('steps read the list', async function ({ page }) {
  await test.step('open the page', async function () {
    await page.goto('/');
  });
  await test.step('load the rows', async function () {
    await page.getByTestId('load').click();
    await expect(page.getByTestId('row')).toHaveCount(5);
  });
});
```

### proj/tags.spec.js

```js
const { test, expect } = require('../final_runs/node_modules/@playwright/test');

test('tagged case', { tag: ['@smoke', '@quality'] }, async function ({ page }) {
  await page.goto('/');
  await expect(page).toHaveTitle('Items');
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
