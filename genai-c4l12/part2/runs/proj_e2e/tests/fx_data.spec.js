// Data fixture: the same rows the page was built from, as data.
const { test, expect, CART_ROWS } = require('../fixtures');

test('data fixture hands three rows', async ({ cartData }) => {
  expect(cartData).toHaveLength(3);
});

test('data total matches the page total', async ({ cartPage, cartData }) => {
  const sum = cartData.reduce((a, r) => a + r.price, 0);
  expect(sum).toBe(95);
  await expect(cartPage.locator('#total')).toContainText(String(sum));
});
