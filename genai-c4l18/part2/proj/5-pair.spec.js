const { test, expect } = require('../final_runs/node_modules/@playwright/test');

test('first page opens', async function ({ page }) {
  await page.goto('/');
  await expect(page).toHaveTitle('Items');
});

test('second page opens', async function ({ page }) {
  await page.goto('/');
  await expect(page.getByTestId('status')).toHaveText('idle');
});

test('third page opens', async function ({ page }) {
  await page.goto('/');
  await expect(page.getByTestId('load')).toBeVisible();
});
