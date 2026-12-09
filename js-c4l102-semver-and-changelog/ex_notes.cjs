'use strict';
const cl = require('./changelog.cjs');
const COMMITS = [
  'feat(api): add release endpoint',
  'fix(tag): keep annotated message',
  'feat(cli): print tag list',
  'fix(cli): handle empty range'
];
const r = cl.build(COMMITS);
const header = ['# v1.1.0', '', 'range=v1.0.0..v1.1.0'];
const body = header.concat(r.lines);
console.log('notes_entries=' + r.entries);
console.log('notes_sections=' + r.sections);
console.log('notes_lines=' + body.length);
console.log('notes_has_range=' + body.some(l => l.startsWith('range=')));
