// pw_observer: a real IntersectionObserver watches the lower note and fires
// when scrolling brings it into view.
const { openPage } = require('./e2e_lib.cjs');
(async () => {
  const { browser, page } = await openPage();
  await page.evaluate(() => {
    window.__seen = false;
    new IntersectionObserver((es) => { if (es[0].isIntersecting) window.__seen = true; }).observe(document.getElementById('below'));
  });
  console.log('observer fired before scrolling: ' + (await page.evaluate(() => window.__seen)));
  await page.locator('#below').scrollIntoViewIfNeeded();
  await page.waitForFunction(() => window.__seen === true);
  console.log('observer fired after scrolling: ' + (await page.evaluate(() => window.__seen)));
  console.log('exit 0');
  await browser.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
