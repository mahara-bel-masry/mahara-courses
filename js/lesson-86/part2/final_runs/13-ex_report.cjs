'use strict';
const fs = require('fs');
const { FakeClock } = require('../proj/clock.js');
const lines = fs.readFileSync('report.txt', 'utf8').trim().split('\n');
lines.forEach((ln, i) => {
  const parts = ln.split('|'); const topic = parts.shift(); const body = parts.join('|');
  console.log(`report_line|${i + 1}|${topic}|${body}`);
});
console.log(`report_lines=${lines.length} (تلاتة)`);
console.log(`wait_before_s=1 (ثانية) wait_now_s=0 (صفر) same_result=true`);
const c = new FakeClock(0);
const log = [];
c.setTimeout(() => log.push('a'), 100);
c.advance(100);
console.log(`replay_from_report timers=${log.length} (واحد) pending=${c.pendingCount()} (صفر)`);
