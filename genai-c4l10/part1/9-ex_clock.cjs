const fs = require('fs');
const { timers } = JSON.parse(fs.readFileSync('../proj/timers.json', 'utf8'));
const count = { timeout: 0, interval: 0, date: 0 };
let fakeable = 0;
for (const t of timers) {
  count[t.kind] += 1;
  if (t.kind !== 'date') fakeable += 1;
  console.log(`${t.id} ${t.kind}`);
}
console.log(`timers=${timers.length} timeout=${count.timeout} interval=${count.interval} date=${count.date}`);
console.log(`fakeable=${fakeable}`);
