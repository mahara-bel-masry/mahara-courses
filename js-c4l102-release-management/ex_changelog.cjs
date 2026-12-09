'use strict';
const cl = require('./changelog.cjs');
const COMMITS = [
  'feat(api): add release endpoint',
  'feat(cli): print tag list',
  'fix(tag): keep annotated message',
  'fix(cli): handle empty range',
  'feat(docs): add release guide',
  'chore(ci): drop old step'
];
const r = cl.build(COMMITS);
console.log('entries=' + r.entries);
console.log('sections=' + r.sections);
console.log('breaking=' + r.breaking);
for (const [t, n] of Object.entries(r.counts)) console.log('count_' + t + '=' + n);
