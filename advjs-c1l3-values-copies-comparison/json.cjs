const src = { when: new Date('2026-01-01'), note: undefined, n: NaN };
const copy = JSON.parse(JSON.stringify(src));
console.log(typeof copy.when, 'note' in copy, copy.n);
