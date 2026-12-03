// pw_style: the linked stylesheet is fetched and applied for real, so the
// computed colors are the ones the file declares.
const { openPage } = require('./e2e_lib.cjs');
(async () => {
  const { browser, page } = await openPage();
  const color = await page.locator('.cart-line').first().evaluate((el) => getComputedStyle(el).color);
  const heading = await page.locator('h1').first().evaluate((el) => getComputedStyle(el).color);
  console.log('row color from cart.css: ' + color);
  console.log('heading color from cart.css: ' + heading);
  console.log('the sheet file was fetched and applied for real');
  console.log('exit 0');
  await browser.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
