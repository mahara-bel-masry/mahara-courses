const v = require('./vitals.cjs');
const data = v.load();
const slow = v.inp(data);
console.log('interactions=' + data.interactions.length);
console.log('inp_element=' + slow.id);
console.log('inp_ms=' + slow.latency_ms);
console.log('inp_threshold_ms=200');
console.log('inp_verdict=' + v.verdictInp(slow.latency_ms));
