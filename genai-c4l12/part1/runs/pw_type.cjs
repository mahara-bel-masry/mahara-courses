// pw_type: real keyboard input drives the live filter on the page.
const { openPage } = require('./e2e_lib.cjs');
(async () => {
  const { browser, page } = await openPage();
  await page.locator('#filter').pressSequentially('tea', { delay: 20 });
  console.log('visible rows after typing tea: ' + (await page.locator('.cart-line:visible').count()));
  await page.locator('#filter').fill('');
  console.log('visible rows after clearing: ' + (await page.locator('.cart-line:visible').count()));
  console.log('exit 0');
  await browser.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
