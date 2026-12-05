'use strict';
const { rows } = require('./report.cjs');
const { CONFIGS, OPS } = require('./data.cjs');
const { words } = require('./words.cjs');
console.log('سطر الادعاء: الجدول بيغطي كل عملية تحت كل إعداد');
for (const l of rows()) console.log(l);
console.log('عدد العمليات: ' + words(OPS.length));
console.log('عدد الإعدادات: ' + words(CONFIGS.length));
console.log('عدد سطور الجدول: ' + words(rows().length));
