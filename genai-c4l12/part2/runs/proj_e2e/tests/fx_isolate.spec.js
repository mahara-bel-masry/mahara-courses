// Isolation proof: one test changes the page, the next sees it fresh.
const { test, expect } = require('../fixtures');

test('first test adds a row and sees four', async ({ cartPage }) => {
  await cartPage.evaluate(() => {
    const li = document.createElement('li');
    li.textContent = 'extra';
    document.querySelector('#cart').appendChild(li);
  });
  await expect(cartPage.locator('#cart li')).toHaveCount(4);
});

test('second test sees a fresh cart', async ({ cartPage }) => {
  await expect(cartPage.locator('#cart li')).toHaveCount(3);
});
