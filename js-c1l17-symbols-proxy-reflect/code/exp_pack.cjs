'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const crypto = require('crypto');
const { execFileSync } = require('child_process');
const { words } = require('./words.cjs');
const HERE = __dirname;
const EXPS = ['exp_table', 'exp_tests', 'exp_choice', 'exp_symbols', 'exp_report', 'exp_cause', 'exp_guard', 'exp_paper'];
const PART1 = {
  'exp_table.out': 'd003ab47ec09113118d7492565f08808df13eb0697af1737b0a8f50a9e099419',
  'exp_tests.out': 'd39c3b40e4066ac2bceb6e02c9b29d69736e9f92382720c7ef69d1c9c2e9e0ff',
  'exp_choice.out': '711f1644ed26d923c1cc1b269f8194fb2f81c34f848e9b59327e38d336d58ee7',
  'exp_symbols.out': 'c08bbc58b78c6480ff5e62b3bdad38c84676c5553fdfdf69c3428497419f1ca4',
  'exp_report.out': '909647d49d5f63d0f59f091cf48d4d999c4a6a3493b7763b0833f7bb6d909337'
};
console.log('سطر الادعاء: العدّ والمقارنة بيتطبعوا من تشغيل حقيقي، ومفيش رقم منهم مكتوب بالإيد');
const listed = fs.readFileSync(path.join(HERE, 'file_list.txt'), 'utf8').trim().split('\n').filter(Boolean);
console.log('عدد الملفات في القايمة: ' + words(listed.length));
const sums = fs.readFileSync(path.join(HERE, 'sha256sums.txt'), 'utf8').trim().split('\n').filter(Boolean);
console.log('عدد سطور ملف البصمات: ' + words(sums.length));
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'pack-'));
for (const f of fs.readdirSync(HERE)) {
  if (f.endsWith('.out')) continue;
  fs.copyFileSync(path.join(HERE, f), path.join(tmp, f));
}
let same = 0;
let diff = 0;
for (const e of EXPS) {
  const out = execFileSync(process.execPath, [path.join(tmp, e + '.cjs')], { encoding: 'utf8' });
  if (out === fs.readFileSync(path.join(HERE, e + '.out'), 'utf8')) same += 1;
  else diff += 1;
}
fs.rmSync(tmp, { recursive: true, force: true });
console.log('عدد النواتج اللي طابقت في التشغيل التاني: ' + words(same));
console.log('عدد النواتج اللي اختلفت في التشغيل التاني: ' + words(diff));
let oldSame = 0;
let oldDiff = 0;
for (const f of Object.keys(PART1)) {
  const got = crypto.createHash('sha256').update(fs.readFileSync(path.join(HERE, f))).digest('hex');
  if (got === PART1[f]) oldSame += 1;
  else oldDiff += 1;
}
console.log('عدد النواتج القديمة اللي طابقت بصمة الجزء الأول: ' + words(oldSame));
console.log('عدد النواتج القديمة اللي اختلفت عن الجزء الأول: ' + words(oldDiff));
