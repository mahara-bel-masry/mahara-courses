'use strict';
const { scan, FILES } = require('./debt.cjs');
const r = scan(FILES);
console.log(`files=${r.perFile.length}`);
console.log(`markers=${r.markers}`);
console.log(`todo=${r.todo}`);
console.log(`fixme=${r.fixme}`);
console.log(`long_lines=${r.long}`);
console.log(`files_with_markers=${r.perFile.filter((f) => f.markers > 0).length}`);
