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
