// pw_open: launch real headless Chrome, open the shipped cart page, and
// read what is actually rendered.
const { openPage } = require('./e2e_lib.cjs');
(async () => {
  const { browser, page } = await openPage();
  console.log('title: ' + (await page.title()));
  console.log('rows: ' + (await page.locator('.cart-line').count()));
  console.log('total: ' + (await page.locator('#total').textContent()));
  console.log('exit 0');
  await browser.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
