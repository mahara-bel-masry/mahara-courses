const { load, run } = require('./runner.cjs');
const r = run(load(), { lint: true, deploy: false }, null);
console.log('stages_ran=' + r.ran.length);
console.log('stages_skipped=' + r.skipped.length);
console.log('skipped_list=' + r.skipped.join(','));
