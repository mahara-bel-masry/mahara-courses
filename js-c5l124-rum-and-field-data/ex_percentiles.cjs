const { percentile } = require('./rum.cjs');
console.log('p50=' + percentile(50));
console.log('p75=' + percentile(75));
console.log('p95=' + percentile(95));
