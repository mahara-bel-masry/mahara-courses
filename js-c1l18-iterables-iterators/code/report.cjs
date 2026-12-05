'use strict';
const { CONFIGS, OPS } = require('./data.cjs');
const { run, TESTS } = require('./check.cjs');
const { words } = require('./words.cjs');
function rows() {
  const out = [];
  for (const c of CONFIGS) {
    for (const o of OPS) {
      const r = run(c, o);
      if (r.threw) out.push('العملية ' + o.name + ' في ' + c.name + ': مابيشتغلش');
      else out.push('العملية ' + o.name + ' في ' + c.name + ': نداءات المكرر ' + words(r.calls) + '، العناصر ' + words(r.items.length));
    }
  }
  return out;
}
function report() {
  const lines = [];
  lines.push('تقرير المكررات');
  lines.push('عدد العمليات: ' + words(OPS.length));
  lines.push('عدد الإعدادات: ' + words(CONFIGS.length));
  lines.push('عدد سطور الجدول: ' + words(OPS.length * CONFIGS.length));
  lines.push('عدد الاختبارات: ' + words(TESTS.length));
  lines.push('حدود التقرير: ' + words(4));
  return lines;
}
module.exports = { rows, report };
