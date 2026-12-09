const fs = require('fs');
const tests = require('./tests.cjs');
const gen = require('./ai_module.cjs');
const fix = require('./ai_module_fixed.cjs');
function run(m) { let p = 0, f = 0; for (const [, t] of tests) { try { if (t(m)) p++; else f++; } catch (e) { f++; } } return [p, f]; }
const [genP, genF] = run(gen);
const [fixP, fixF] = run(fix);
const cl = fs.readFileSync('checklist.md', 'utf8').split('\n').filter(l => l.startsWith('| ') && !l.includes('---') && !l.includes('البند'));
const rv = fs.readFileSync('review.md', 'utf8').split('\n').filter(l => l.startsWith('| ') && !l.includes('---') && !l.includes('العيب'));
console.log('checklist_items=' + cl.length);
console.log('review_notes=' + rv.length);
console.log('tests=' + tests.length);
console.log('failed_before=' + genF);
console.log('passed_before=' + genP);
console.log('passed_after=' + fixP);
console.log('failed_after=' + fixF);
