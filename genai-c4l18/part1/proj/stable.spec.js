const { test, expect } = require('../final_runs/node_modules/@playwright/test');

test('rows appear after load', async function ({ page }) {
  await page.goto('/');
  await page.getByTestId('load').click();
  await expect(page.getByTestId('row')).toHaveCount(5);
  await expect(page.getByTestId('status')).toHaveText('ready');
});
