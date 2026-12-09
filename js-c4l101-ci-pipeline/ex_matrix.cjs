const { load, run } = require('./runner.cjs');
const wf = load();
const versions = ['twenty', 'twenty_two', 'twenty_four'];
let jobs = 0, passed = 0;
for (const v of versions) {
  const r = run(wf, { lint: false, deploy: false }, null);
  jobs += r.ran.length;
  if (!r.failed) passed += r.ran.length;
}
console.log('matrix_versions=' + versions.length);
console.log('matrix_jobs=' + jobs);
console.log('matrix_passed=' + passed);
