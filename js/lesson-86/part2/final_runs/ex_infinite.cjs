'use strict';
const { FakeClock } = require('../proj/clock.js');
function advanceCase(ms) {
  const c = new FakeClock(0);
  let ticks = 0;
  c.setInterval(() => { ticks += 1; }, 100);
  const fired = c.advance(ms);
  return { ticks, fired, pending: c.pendingCount(), ms };
}
const a = advanceCase(1000);
const b = advanceCase(3000);
console.log(`advance_ms=${a.ms} (ألف) period_ms=100 (مية) ticks=${a.ticks} (عشرة) calc=${a.ms}/100=${a.ms / 100} pending=${a.pending} (واحد)`);
console.log(`advance_ms=${b.ms} (تلات آلاف) period_ms=100 (مية) ticks=${b.ticks} (تلاتين) calc=${b.ms}/100=${b.ms / 100} pending=${b.pending} (واحد)`);
const d = new FakeClock(0);
let t2 = 0;
d.setInterval(() => { t2 += 1; }, 100);
const ran = d.runAll(1000);
console.log(`runall_cap=1000 (ألف) ran=${ran} (ألف) ticks=${t2} (ألف) pending=${d.pendingCount()} (واحد) stopped=${ran >= 1000}`);
