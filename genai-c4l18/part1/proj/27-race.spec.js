const { test, expect } = require('../final_runs/node_modules/@playwright/test');

test('rows appear after a fixed wait', async function ({ page }) {
  await page.goto('/');
  await page.getByTestId('load').click();
  await page.waitForTimeout(200);
  const count = await page.getByTestId('row').count();
  expect(count).toBe(5);
});
