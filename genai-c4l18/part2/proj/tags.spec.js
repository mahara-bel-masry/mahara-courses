const { test, expect } = require('../final_runs/node_modules/@playwright/test');

test('tagged case', { tag: ['@smoke', '@quality'] }, async function ({ page }) {
  await page.goto('/');
  await expect(page).toHaveTitle('Items');
});
