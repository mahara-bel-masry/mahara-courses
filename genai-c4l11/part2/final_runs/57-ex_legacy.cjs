const { legacyRun } = require('../proj/legacy.js');
const r = legacyRun();
console.log(`steps=${r.steps} advanced=${r.advanced}`);
console.log(`calls=${r.calls} ok=${r.ok}`);
console.log(`rows=${r.rows} saved=${r.saved}`);
console.log(`injected=${0} touches=${r.touches}`);
