const fs = require('fs');
const { timers } = JSON.parse(fs.readFileSync('../proj/timers.json', 'utf8'));
const { span } = JSON.parse(fs.readFileSync('../proj/intervals.json', 'utf8'));
const intervals = timers.filter((t) => t.kind === 'interval');
let total = 0;
for (const t of intervals) {
  const ticks = Math.floor(span / t.period);
  total += ticks;
  console.log(`${t.id} ticks=${ticks}`);
}
console.log(`intervals=${intervals.length} ticks=${total}`);
