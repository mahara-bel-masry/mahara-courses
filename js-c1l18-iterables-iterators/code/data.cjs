'use strict';
const ITEMS = ['أ', 'ب', 'ج'];
const CONFIGS = [
  { name: 'مصفوفة عادية', kind: 'array' },
  { name: 'كائن بدالة مخصصة', kind: 'custom' },
  { name: 'كائن بياخد نفسه مكرر', kind: 'self' },
  { name: 'كائن من غير بروتوكول', kind: 'plain' },
];
const OPS = [
  { name: 'لفة كاملة', kind: 'loop' },
  { name: 'سبريد', kind: 'spread' },
  { name: 'تفكيك', kind: 'destructure' },
  { name: 'تحويل لمصفوفة', kind: 'from' },
  { name: 'خطوات يدوية', kind: 'manual' },
];
module.exports = { ITEMS, CONFIGS, OPS };
