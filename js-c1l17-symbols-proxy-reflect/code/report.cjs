'use strict';
const { CONFIGS, OPS } = require('./data.cjs');
const { run } = require('./check.cjs');
const { words } = require('./words.cjs');
function rows() {
  const out = [];
  for (const c of CONFIGS) {
    for (const o of OPS) {
      const r = run(c, o);
      out.push('العملية ' + o.name + ' في ' + c.name + ': قراءات ' + words(r.log.reads.length) + '، كتابات ' + words(r.log.writes.length) + '، فحص ' + words(r.log.has.length));
    }
  }
  return out;
}
function report() {
  const lines = [];
  lines.push('تقرير البروكسي والرموز');
  lines.push('عدد العمليات: ' + words(OPS.length));
  lines.push('عدد الإعدادات: ' + words(CONFIGS.length));
  lines.push('عدد سطور الجدول: ' + words(OPS.length * CONFIGS.length));
  lines.push('عدد الاختبارات: ' + words(6));
  lines.push('حدود التقرير: ' + words(4));
  return lines;
}
module.exports = { rows, report };
