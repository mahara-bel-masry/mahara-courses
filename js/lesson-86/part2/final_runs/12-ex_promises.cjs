'use strict';
const { FakeClock } = require('../proj/clock.js');
async function noFlush() {
  const c = new FakeClock(0);
  const order = [];
  c.setTimeout(() => order.push('timer'), 0);
  Promise.resolve().then(() => order.push('microtask'));
  c.advance(0);
  order.push('after-advance');
  return order.join('>');
}
async function withFlush() {
  const c = new FakeClock(0);
  const order = [];
  c.setTimeout(() => order.push('timer'), 0);
  Promise.resolve().then(() => order.push('microtask'));
  await Promise.resolve();
  c.advance(0);
  order.push('after-advance');
  return order.join('>');
}
(async () => {
  console.log(`no_flush ${await noFlush()}`);
  console.log(`with_flush ${await withFlush()}`);
  console.log(`timer_ms=0 (صفر) promises=1 (واحد) advance_ms=0 (صفر)`);
})();
