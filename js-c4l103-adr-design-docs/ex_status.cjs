'use strict';
const { can, PAIRS, ALLOWED } = require('./statuses.cjs');
const allowed = PAIRS.filter(([a, b]) => can(a, b));
console.log(`statuses=${Object.keys(ALLOWED).length}`);
console.log(`pairs=${PAIRS.length}`);
console.log(`allowed=${allowed.length}`);
console.log(`blocked=${PAIRS.length - allowed.length}`);
console.log(`blocked_list=${PAIRS.filter(([a, b]) => !can(a, b)).map(([a, b]) => a + '>' + b).join(',')}`);
