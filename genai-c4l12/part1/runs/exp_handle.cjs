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
