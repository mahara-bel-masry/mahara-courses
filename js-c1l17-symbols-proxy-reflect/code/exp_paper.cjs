'use strict';
const { PAPER, MEMORY } = require('./paper.cjs');
const { CONFIGS, OPS } = require('./data.cjs');
const { TESTS, passCount, build } = require('./check.cjs');
const { rows, report } = require('./report.cjs');
const { words } = require('./words.cjs');
const counts = CONFIGS.map((c) => passCount(c));
const top = Math.max.apply(null, counts);
const REAL = {
  ops: OPS.length, configs: CONFIGS.length, rows: rows().length, tests: TESTS.length,
  top: top, topCount: counts.filter((n) => n === top).length, report: report().length,
  keys: Object.keys(build(CONFIGS[0]).target).length,
  symbols: Object.getOwnPropertySymbols(build(CONFIGS[0]).target).length,
};
const NAMES = { ops: 'عدد العمليات', configs: 'عدد الإعدادات', rows: 'عدد سطور الجدول', tests: 'عدد الاختبارات', top: 'أعلى عدد اختبارات', topCount: 'عدد الإعدادات اللي وصلت للأعلى', report: 'عدد سطور التقرير', keys: 'عدد المفاتيح العادية', symbols: 'عدد الرموز' };
function check(paper) {
  let ok = 0;
  const bad = [];
  for (const k of Object.keys(REAL)) { if (paper[k] === REAL[k]) ok++; else bad.push(k); }
  return { ok: ok, bad: bad };
}
console.log('سطر الادعاء: الورقة اللي بتتقارن بالحزمة بتكشف الفرق، والورقة اللي من الذاكرة بتسيب رقم غلط');
const a = check(PAPER);
const b = check(MEMORY);
console.log('عدد أرقام الورقة: ' + words(Object.keys(REAL).length));
console.log('أرقام الورقة اللي طابقت الحزمة: ' + words(a.ok));
console.log('أرقام ورقة الذاكرة اللي طابقت الحزمة: ' + words(b.ok));
console.log('الرقم اللي اختلف في ورقة الذاكرة: ' + NAMES[b.bad[0]]);
console.log('عدد الاختبارات في الحزمة: ' + words(REAL.tests));
console.log('عدد الاختبارات في ورقة الذاكرة: ' + words(MEMORY.tests));
