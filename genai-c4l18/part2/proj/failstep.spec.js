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
