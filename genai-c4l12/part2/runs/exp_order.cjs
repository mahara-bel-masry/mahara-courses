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
