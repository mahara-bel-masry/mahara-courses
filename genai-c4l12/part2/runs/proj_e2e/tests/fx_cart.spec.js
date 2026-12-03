// Cart suite rewritten on the cartPage fixture: no per-test goto.
const { test, expect } = require('../fixtures');

test('cart page has its title', async ({ cartPage }) => {
  await expect(cartPage).toHaveTitle('سلة المشتريات');
});

test('cart shows three rows', async ({ cartPage }) => {
  await expect(cartPage.locator('#cart li')).toHaveCount(3);
});

test('cart total text is shown', async ({ cartPage }) => {
  await expect(cartPage.locator('#total')).toContainText('95');
});
