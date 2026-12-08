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
