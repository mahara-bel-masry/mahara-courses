const fs = require('fs');
const { timers } = JSON.parse(fs.readFileSync('../proj/timers.json', 'utf8'));
const { advances } = JSON.parse(fs.readFileSync('../proj/advances.json', 'utf8'));
const timeouts = timers.filter((t) => t.kind === 'timeout');
let total = 0;
for (const c of advances) {
  let fired = 0;
  for (const t of timeouts) if (t.delay <= c.advance) fired += 1;
  const pending = timeouts.length - fired;
  total += fired;
  console.log(`${c.id} advance=${c.advance} fired=${fired} pending=${pending}`);
}
console.log(`advances=${advances.length} fired=${total}`);
