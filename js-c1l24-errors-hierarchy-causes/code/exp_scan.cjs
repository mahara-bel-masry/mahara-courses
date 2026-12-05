'use strict';
const D = require('./data.cjs');
console.log('iserror=' + (typeof Error.isError));
for (const c of D.CASES) { const e = c.make(); console.log(c.id + ' iserror=' + D.isErr(e) + ' name=' + (D.isErr(e) ? e.name : 'NA')); }
console.log('root=' + D.ROOT + ' app-is-error=' + (D.CASES[3].make() instanceof Error));
console.log('chain=' + D.CASES[5].make().message + ' <- ' + D.CASES[5].make().cause.name);
