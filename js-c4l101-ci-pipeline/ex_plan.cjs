const { load, plan } = require('./runner.cjs');
const p = plan(load());
console.log('stages=' + p.stages);
console.log('roots=' + p.roots);
console.log('needs_edges=' + p.edges);
console.log('conditional_stages=' + p.conds);
