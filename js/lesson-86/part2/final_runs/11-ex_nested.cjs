'use strict';
const { FakeClock } = require('../proj/clock.js');
function run(stepMode) {
  const c = new FakeClock(0);
  const log = [];
  c.setTimeout(() => {
    log.push(`outer@${c.now()}`);
    c.setTimeout(() => log.push(`inner@${c.now()}`), 50);
  }, 100);
  if (stepMode === 'one') {
    const fired = c.advance(150);
    return { fired, log, pending: c.pendingCount() };
  }
  const a = c.advance(100);
  const b = c.advance(50);
  return { fired: a + b, log, pending: c.pendingCount() };
}
const one = run('one');
const two = run('two');
console.log(`one_step fired=${one.fired} (اتنين) pending=${one.pending} (صفر) log=${one.log.join(',')}`);
console.log(`two_steps fired=${two.fired} (اتنين) pending=${two.pending} (صفر) log=${two.log.join(',')}`);
console.log(`outer_ms=100 (مية مللي) inner_ms=50 (خمسين مللي) inner_at=150 (مية وخمسين) fire_at=100 (مية)`);
console.log(`same_count=${one.fired === two.fired} same_log=${one.log.join(',') === two.log.join(',')}`);
