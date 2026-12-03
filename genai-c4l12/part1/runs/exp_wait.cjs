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
