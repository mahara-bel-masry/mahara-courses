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
