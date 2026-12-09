'use strict';
const { parse, validate, FIXTURES, REQUIRED } = require('./adr.cjs');
const rows = FIXTURES.map((t) => validate(parse(t)));
console.log(`required=${REQUIRED.length}`);
console.log(`checked=${rows.length}`);
console.log(`valid=${rows.filter((r) => r.ok).length}`);
console.log(`invalid=${rows.filter((r) => !r.ok).length}`);
console.log(`missing_total=${rows.reduce((s, r) => s + r.missing.length, 0)}`);
console.log(`decision_lines_total=${rows.reduce((s, r) => s + r.decisionLines, 0)}`);
