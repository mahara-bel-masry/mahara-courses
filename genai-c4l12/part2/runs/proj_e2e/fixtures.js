// Lesson 88 part 2: fixtures for the cart suite.
// cartPage opens the shipped cart page fresh for every test.
// cartData hands the test the same data the page was built from.
// shopConfig is worker-scoped: built once per worker, shared by its tests.
const base = require('@playwright/test');
const path = require('path');
const { pathToFileURL } = require('url');

const CART_ROWS = [
  { name: 'كتاب اختبار', price: 30 },
  { name: 'قلم تحديد', price: 15 },
  { name: 'دفتر ملاحظات', price: 50 },
];

let workerBuilds = 0;

const test = base.test.extend({
  cartPage: async ({ page }, use) => {
    await page.goto(pathToFileURL(path.join(__dirname, 'site', 'cart.html')).href);
    await use(page);
  },
  cartData: async ({}, use) => {
    await use(CART_ROWS);
  },
  shopConfig: [async ({}, use) => {
    workerBuilds += 1;
    await use({ id: workerBuilds, currency: 'EGP' });
  }, { scope: 'worker' }],
});

module.exports = { test, expect: base.expect, CART_ROWS };
