'use strict';
const { FakeClock } = require('../proj/clock.js');
function caseDirty(c) { c.setTimeout(() => {}, 500); c.advance(100); return c.pendingCount(); }
function caseClean(c) { const id = c.setTimeout(() => {}, 500); c.clear(id); c.advance(100); return c.pendingCount(); }
const c1 = new FakeClock(0);
const dirty = caseDirty(c1);
console.log(`case=dirty timer_ms=500 (خمسمية) advance_ms=100 (مية) pending_after=${dirty} (واحد) leak=${dirty > 0}`);
const c2 = new FakeClock(0);
const clean = caseClean(c2);
console.log(`case=clean timer_ms=500 (خمسمية) advance_ms=100 (مية) pending_after=${clean} (صفر) leak=${clean > 0}`);
console.log(`cases=2 (اتنين) leaking=1 (واحد) clean=1 (واحد)`);
