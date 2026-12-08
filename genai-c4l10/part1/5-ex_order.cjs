const fs = require('fs');
const { queue } = JSON.parse(fs.readFileSync('../proj/queue.json', 'utf8'));
const sorted = [...queue].sort((a, b) => (a.delay - b.delay) || (a.order - b.order));
let ok = true;
for (let i = 0; i < sorted.length; i += 1) {
  if (sorted[i].order !== i + 1) ok = false;
  console.log(`${sorted[i].id} delay=${sorted[i].delay} order=${i + 1}`);
}
console.log(`queue=${queue.length} ordered=${ok ? 'yes' : 'no'}`);
