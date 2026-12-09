'use strict';
const { parse, lint, DOCS } = require('./designdoc.cjs');
const rows = DOCS.map((d) => lint(parse(d)));
console.log(`docs=${DOCS.length}`);
console.log(`clean=${rows.filter((r) => r.length === 0).length}`);
console.log(`problems=${rows.reduce((s, r) => s + r.length, 0)}`);
console.log(`problem_list=${rows.map((r) => r.join('+')).join('|')}`);
