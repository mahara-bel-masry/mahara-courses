'use strict';
const { CONFIGS } = require('./data.cjs');
const { TESTS, passCount } = require('./check.cjs');
const { words } = require('./words.cjs');
console.log('سطر الادعاء: الاختبارات السبعة بتتحسب على الإعداد اللي وقع عليه القرار');
for (const t of TESTS) console.log('الاختبار ' + t.name + ': ' + (t.fn(CONFIGS[1]) ? 'عدى' : 'فشل'));
for (const c of CONFIGS) console.log('عدد الاختبارات اللي عدت في ' + c.name + ': ' + words(passCount(c)));
console.log('عدد الاختبارات: ' + words(TESTS.length));
