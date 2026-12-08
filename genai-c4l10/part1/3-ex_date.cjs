const fs = require('fs');
const { dates } = JSON.parse(fs.readFileSync('../proj/dates.json', 'utf8'));
let same = 0;
for (const d of dates) {
  const first = d.frozen;
  const second = d.expected;
  const ok = first === second;
  if (ok) same += 1;
  console.log(`${d.id} value=${first} same=${ok ? 'yes' : 'no'}`);
}
console.log(`dates=${dates.length} same=${same}`);
