'use strict';
const { score, ITEMS } = require('./score.cjs');
const { order } = require('./priority.cjs');
const sorted = order(ITEMS.map((i) => ({ ...i, score: score(i) })));
const lines = sorted.map((i, n) => `${n + 1}. ${i.id} ${i.title} score ${i.score}`);
console.log(`lines=${lines.length}`);
console.log(`has_reason=${lines.every((l) => l.includes('score'))}`);
console.log(`first_line=${lines[0]}`);
console.log(`last_line=${lines[lines.length - 1]}`);
