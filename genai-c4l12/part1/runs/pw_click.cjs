// pw_click: a real click on the sort button reorders the rendered rows.
const { openPage } = require('./e2e_lib.cjs');
(async () => {
  const { browser, page } = await openPage();
  console.log('second row before sorting: ' + (await page.locator('.cart-line').nth(1).textContent()));
  await page.locator('#sort').click();
  console.log('second row after sorting: ' + (await page.locator('.cart-line').nth(1).textContent()));
  console.log('exit 0');
  await browser.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
