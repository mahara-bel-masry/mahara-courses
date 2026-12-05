'use strict';
const { report, rows } = require('./report.cjs');
const { words } = require('./words.cjs');
console.log('سطر الادعاء: التقرير بيعد سطور الجدول من نفس الدالة');
const r = report();
for (const l of r) console.log(l);
console.log('عدد سطور التقرير: ' + words(r.length));
console.log('عدد سطور الجدول اللي التقرير بيعدها: ' + words(rows().length));
