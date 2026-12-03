// First real-browser suite for the cart page. Every test opens the shipped
// page in headless Chrome through the file: scheme, so no server is needed.
const path = require('path');
const { pathToFileURL } = require('url');
const { test, expect } = require('@playwright/test');

const PAGE = pathToFileURL(path.join(__dirname, '..', 'site', 'cart.html')).href;

test('the page opens with its title, three rows, and the total', async ({ page }) => {
  await page.goto(PAGE);
  await expect(page).toHaveTitle('سلة المشتريات');
  await expect(page.locator('.cart-line')).toHaveCount(3);
  await expect(page.locator('#total')).toHaveText('total: 95 EGP');
});

test('layout is real: a rendered row has nonzero geometry', async ({ page }) => {
  await page.goto(PAGE);
  const row = page.locator('.cart-line').first();
  const box = await row.boundingBox();
  expect(box.width).toBeGreaterThan(0);
  expect(box.height).toBeGreaterThan(0);
});

test('the stylesheet file really applies to the rows', async ({ page }) => {
  await page.goto(PAGE);
  const color = await page.locator('.cart-line').first().evaluate((el) => getComputedStyle(el).color);
  expect(color).toBe('rgb(20, 60, 20)');
});

test('typing in the filter narrows the visible rows', async ({ page }) => {
  await page.goto(PAGE);
  await page.locator('#filter').pressSequentially('tea');
  await expect(page.locator('.cart-line:visible')).toHaveCount(1);
});

test('clicking sort reorders the rows by price', async ({ page }) => {
  await page.goto(PAGE);
  await page.locator('#sort').click();
  await expect(page.locator('.cart-line').nth(1)).toHaveText('soap x3 = 45 EGP');
});

test('scrolling brings the lower note into the viewport', async ({ page }) => {
  await page.goto(PAGE);
  const note = page.locator('#below');
  await expect(note).not.toBeInViewport();
  await note.scrollIntoViewIfNeeded();
  await expect(note).toBeInViewport();
});
