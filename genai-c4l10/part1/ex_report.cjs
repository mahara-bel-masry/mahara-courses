const fs = require('fs');
const { report } = JSON.parse(fs.readFileSync('../proj/report.json', 'utf8'));
console.log(`timers=${report.timers} fakeable=${report.fakeable}`);
console.log(`advances=${report.advances} fired=${report.fired}`);
console.log(`intervals=${report.intervals} ticks=${report.ticks} dates=${report.dates}`);
