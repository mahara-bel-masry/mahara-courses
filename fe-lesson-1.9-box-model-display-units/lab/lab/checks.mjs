// Real Chrome: predict each box size by hand, then measure. PASS means prediction == measurement.
import { chromium } from '/downloads/fe-c1l1/node_modules/@playwright/test/index.mjs';
import path from 'node:path';
const b = await chromium.launch({ channel: 'chrome' });
console.log('Chrome', b.version());
const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
await p.goto('file://' + path.resolve('pages', 'boxes.html'));

const m = (id) => p.evaluate(i => {
  const el = document.getElementById(i);
  const r = el.getBoundingClientRect();
  const cs = getComputedStyle(el);
  return { w: r.width, h: r.height, cw: cs.width, fs: cs.fontSize, pl: cs.paddingLeft, display: cs.display };
}, id);
const check = (name, got, want) => console.log(`${JSON.stringify(got) === JSON.stringify(want) ? 'PASS' : 'FAIL'} ${name}: predicted ${JSON.stringify(want)} measured ${JSON.stringify(got)}`);

// Case 1: standard box model, 350 + 25 + 25 + 5 + 5 = 410 wide, 150 + 25 + 25 + 5 + 5 = 210 high
let r = await m('case1');
check('case1 standard box total size', { w: r.w, h: r.h }, { w: 410, h: 210 });

// Case 2: border-box, visible box stays 350 x 150
r = await m('case2');
check('case2 border-box total size', { w: r.w, h: r.h }, { w: 350, h: 150 });

// Case 3: margins collapse to the largest one: 50, not 50 + 30 = 80
const gap = await p.evaluate(() => {
  const a = document.getElementById('case3a').getBoundingClientRect();
  const c = document.getElementById('case3b').getBoundingClientRect();
  return c.top - a.bottom;
});
check('case3 collapsed margin gap', gap, 50);

// Case 4: inline span ignores width and height: its used size equals an identical plain span
r = await m('case4');
const r2 = await m('case4b');
check('case4 inline used width equals plain span', r.w, r2.w);
check('case4 inline used height equals plain span', r.h, r2.h);
console.log('case4 note: width 300px and height 100px were set but the used size is', r.w, 'x', r.h);

// Case 5: font-size 2em of 20px = 40px; padding-left 1em of its own 40px = 40px
r = await m('case5');
check('case5 em font size', r.fs, '40px');
check('case5 em padding-left', r.pl, '40px');

// Case 6: 1.5rem with root 20px = 30px
r = await m('case6');
check('case6 rem font size', r.fs, '30px');

// Case 7: 50% of a 400px wrapper = 200px content width
r = await m('case7');
check('case7 percentage width', r.w, 200);

// Case 8: 25vw of a 1280px viewport = 320px
r = await m('case8');
check('case8 vw width', r.w, 320);
// Exercise answers: measured here so the narration numbers come from this log
r = await m('exA');
check('exercise A standard box width', r.w, 260);
r = await m('exB');
check('exercise B border-box width', r.w, 200);
const gap2 = await p.evaluate(() => {
  const a = document.getElementById('exMa').getBoundingClientRect();
  const c = document.getElementById('exMb').getBoundingClientRect();
  return c.top - a.bottom;
});
check('exercise collapsed margin gap', gap2, 40);
await b.close();
