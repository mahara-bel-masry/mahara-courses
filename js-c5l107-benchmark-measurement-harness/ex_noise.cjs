'use strict';
const { measure, stats } = require('./harness.cjs');
function empty() { return 1; }
const m = measure(empty, { warmup: 3, repeats: 15, inner: 20 });
const s = stats(m.samples);
console.log('repeats=' + m.repeats);
console.log('inner=' + m.inner);
console.log('empty_min_us=' + s.min.toFixed(1));
console.log('empty_median_us=' + s.median.toFixed(1));
console.log('empty_max_us=' + s.max.toFixed(1));
const real = measure(require('./work.cjs').dedupeIncludes, { warmup: 3, repeats: 15, inner: 20 });
const rs = stats(real.samples);
console.log('real_median_above_empty_max=' + (rs.median > s.max));
