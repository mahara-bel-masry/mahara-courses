// Part 2 experiments for 1.9: border-box on a real card, and 100vw vs calc() overflow.
import { chromium } from '/downloads/fe-c1l1/node_modules/@playwright/test/index.mjs';
import path from 'node:path';

let pass=0, fail=0;
const check=(name,ok,detail)=>{ ok?pass++:fail++; console.log(`${ok?'PASS':'FAIL'}  ${name}${detail?' :: '+detail:''}`); };

const browser = await chromium.launch({ channel: 'chrome' });
const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });

console.log('== 1. the same card in the two box models, at one width ==');
await page.goto('file://' + path.resolve('pages/cards.html'));
const box = async id => page.evaluate(sel => {
  const el = document.querySelector(sel); const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
  return { outer: Math.round(r.width), content: Math.round(el.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight)) };
}, id);
const cb = await box('#cb'), bb = await box('#bb');
console.log(`content-box: outer ${cb.outer}, content ${cb.content}`);
console.log(`border-box: outer ${bb.outer}, content ${bb.content}`);
check('content-box outer is content plus padding plus border', cb.outer === 300 + 40 + 10, `${cb.outer}`);
check('border-box outer stays at the declared width', bb.outer === 300, `${bb.outer}`);
check('border-box content is narrower by padding and border', bb.content === 300 - 40 - 10, `${bb.content}`);

console.log('== 2. 100vw versus calc() inside a 600px box, with a scrollbar ==');
await page.goto('file://' + path.resolve('pages/overflow.html'));
const metrics = async () => page.evaluate(() => ({
  client: document.documentElement.clientWidth,
  scroll: document.documentElement.scrollWidth,
  vw: Math.round(document.querySelector('#vw').getBoundingClientRect().width),
  calc: Math.round(document.querySelector('#calc').getBoundingClientRect().width),
  inner: window.innerWidth,
  wrapClient: document.querySelector('#wrap').clientWidth,
  wrapScroll: document.querySelector('#wrap').scrollWidth
}));
const m1280 = await metrics();
console.log(`viewport 1280: innerWidth ${m1280.inner}, clientWidth ${m1280.client}, scrollWidth ${m1280.scroll}, vw ${m1280.vw}, calc ${m1280.calc}`);
check('100vw is the full viewport, scrollbar included', m1280.vw === m1280.inner, `${m1280.vw} vs ${m1280.inner}`);
check('100vw inside a 600px box overflows its parent', m1280.wrapScroll > m1280.wrapClient && m1280.wrapClient === 600, `wrap ${m1280.wrapScroll} vs ${m1280.wrapClient}`);
console.log(`document scrollWidth ${m1280.scroll}, clientWidth ${m1280.client} (headless Chrome uses overlay scrollbars, so they are equal)`);
check('calc(100% - 40px) stays inside its parent', m1280.calc === 560, `${m1280.calc}`);
await page.setViewportSize({ width: 1000, height: 800 });
const m1000 = await metrics();
console.log(`viewport 1000: innerWidth ${m1000.inner}, clientWidth ${m1000.client}, scrollWidth ${m1000.scroll}, vw ${m1000.vw}, calc ${m1000.calc}`);
check('100vw follows the viewport when it changes', m1000.vw === m1000.inner && m1000.vw !== m1280.vw, `${m1000.vw}`);
check('calc() does not depend on the viewport', m1000.calc === m1280.calc, `${m1000.calc}`);

console.log('== 3. two cards at fifty percent inside a 600px wrapper ==');
await page.setViewportSize({ width: 1280, height: 800 });
await page.goto('file://' + path.resolve('pages/grid.html'));
const grid = await page.evaluate(() => {
  const w = document.querySelector('#wrap');
  const c = document.querySelector('#cb').getBoundingClientRect();
  const b = document.querySelector('#bb').getBoundingClientRect();
  const row = document.querySelector('.row').getBoundingClientRect();
  return { wrap: w.clientWidth, wrapScroll: w.scrollWidth, cb: Math.round(c.width), bb: Math.round(b.width), row: Math.round(row.width) };
});
console.log(`wrapper ${grid.wrap}, content-box card ${grid.cb}, border-box card ${grid.bb}, row ${grid.row}`);
check('content-box card at fifty percent is wider than half the wrapper', grid.cb === 300 + 40 + 10, `${grid.cb}`);
check('border-box card at fifty percent stays at half the wrapper', grid.bb === 300, `${grid.bb}`);
check('the two cards together are wider than the wrapper', grid.cb + grid.bb > grid.wrap, `cards ${grid.cb + grid.bb} vs wrap ${grid.wrap}`);
check('the wrapper itself scrolls horizontally', grid.wrapScroll > grid.wrap, `scrollWidth ${grid.wrapScroll} vs clientWidth ${grid.wrap}`);

await browser.close();
console.log(`RESULT ${pass}/${pass+fail}`);
process.exit(fail?1:0);
