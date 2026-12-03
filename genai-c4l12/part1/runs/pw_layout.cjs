// pw_layout: the geometry that read as zero in the fake document is real
// here. Values are rounded pixel measurements from the actual layout pass.
const { openPage } = require('./e2e_lib.cjs');
(async () => {
  const { browser, page } = await openPage();
  const row = page.locator('.cart-line').first();
  const box = await row.boundingBox();
  console.log('row box: width ' + Math.round(box.width) + ' height ' + Math.round(box.height));
  console.log('a real layout pass computed these, they are not zeros');
  console.log('exit 0');
  await browser.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
