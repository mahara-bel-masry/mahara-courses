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
